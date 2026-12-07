#!/usr/bin/env python3
"""Extract article narration and generate cached audio with edge-tts."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time
from html.parser import HTMLParser


SCRIPT_VER = "v2"
DEFAULT_CACHE_DIR = "/www/kayakpedia_tts_cache"
DEFAULT_VOICE = "zh-CN-XiaoxiaoNeural"

SECTION_BLACKLIST = {
    "延伸阅读",
    "权利注记",
    "来源",
    "来源与延伸阅读",
    "参考文献",
    "参考来源",
    "修订记录",
    "校勘记",
    "译注",
}

VOID_ELEMENTS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}
BLOCK_ELEMENTS = {
    "p", "li", "blockquote", "div", "section", "ul", "ol",
    "h4", "h5", "h6", "pre",
}
EXCLUDED_ELEMENTS = {"table", "figcaption", "script", "style", "pre"}
HEADINGS = {"h1", "h2", "h3"}


def normalize_whitespace(text):
    return re.sub(r"\s+", " ", text)


class ArticleTextParser(HTMLParser):
    """Collect article events using an explicit, exclusion-aware stack."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.events = []
        self.heading = None

    def _boundary(self):
        if self.heading is not None:
            self.heading["parts"].append(" ")
        else:
            self.events.append(("break", None))

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        classes = (attributes.get("class") or "").split()
        parent = self.stack[-1] if self.stack else None
        in_article = tag == "article" or bool(
            parent and parent["in_article"]
        )
        excluded = bool(parent and parent["excluded"]) or (
            tag in EXCLUDED_ELEMENTS
            or "headerlink" in classes
            or any("footnote" in name for name in classes)
        )
        frame = {
            "tag": tag,
            "in_article": in_article,
            "excluded": excluded,
            "heading": None,
            "article_root": (
                tag == "article"
                and not (parent and parent["in_article"])
            ),
        }

        if in_article and not excluded:
            if frame["article_root"]:
                self.events.append(("article_start", None))
            elif tag in HEADINGS:
                self.heading = {
                    "level": int(tag[1]),
                    "parts": [],
                }
                frame["heading"] = self.heading
            elif tag == "hr":
                self.events.append(("hr", None))
            elif tag == "br" or tag in BLOCK_ELEMENTS:
                self._boundary()

        if tag not in VOID_ELEMENTS:
            self.stack.append(frame)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID_ELEMENTS:
            self.handle_endtag(tag)

    def _close_frame(self, frame):
        if not frame["in_article"] or frame["excluded"]:
            return

        if frame["heading"] is not None:
            heading = frame["heading"]
            text = normalize_whitespace(
                "".join(heading["parts"])
            ).strip()
            self.events.append(("heading", (heading["level"], text)))
            self.heading = None
        elif frame["article_root"]:
            self.events.append(("article_end", None))
        elif frame["tag"] in BLOCK_ELEMENTS:
            self._boundary()

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index]["tag"] == tag:
                frames = self.stack[index:]
                del self.stack[index:]
                for frame in reversed(frames):
                    self._close_frame(frame)
                return

    def handle_data(self, data):
        if not self.stack:
            return
        frame = self.stack[-1]
        if not frame["in_article"] or frame["excluded"]:
            return

        text = normalize_whitespace(data)
        if self.heading is not None:
            self.heading["parts"].append(text)
        else:
            self.events.append(("text", text))

    def finish(self):
        self.close()
        while self.stack:
            self._close_frame(self.stack.pop())

    def narration(self):
        paragraphs = []
        pending = []
        skipped_level = None
        after_hr = False

        def flush():
            text = normalize_whitespace("".join(pending)).strip()
            pending.clear()
            if text:
                paragraphs.append(text)

        for kind, value in self.events:
            if kind in {"article_start", "article_end"}:
                flush()
                skipped_level = None
                after_hr = False
            elif kind == "heading":
                flush()
                level, text = value
                after_hr = False
                if skipped_level is not None and level <= skipped_level:
                    skipped_level = None
                if text in SECTION_BLACKLIST:
                    if skipped_level is None:
                        skipped_level = level
                    continue
                if skipped_level is None and text:
                    paragraphs.append(text)
            elif kind == "hr":
                flush()
                after_hr = True
            elif kind == "break":
                flush()
            elif skipped_level is None and not after_hr:
                pending.append(value)

        flush()
        return "\n\n".join(paragraphs).strip()


def extract_text(page):
    parser = ArticleTextParser()
    parser.feed(page.read_text(encoding="utf-8"))
    parser.finish()
    text = parser.narration()
    if len(text) < 50:
        raise ValueError(
            "提取正文不足 50 字符（实际 {} 字符）".format(len(text))
        )
    return text


def find_edge_tts():
    executable = shutil.which("edge-tts")
    if executable:
        return executable

    fallback = Path.home() / ".local" / "bin" / "edge-tts"
    if fallback.is_file() and os.access(fallback, os.X_OK):
        return str(fallback)
    return None


def ensure_cache_dir(cache_dir):
    if not cache_dir.exists():
        cache_dir.mkdir(mode=0o755, parents=True, exist_ok=True)
        cache_dir.chmod(0o755)
    if not cache_dir.is_dir():
        raise ValueError("缓存路径不是目录: {}".format(cache_dir))


def usable_audio(path):
    return path.is_file() and path.stat().st_size > 0


def error_message(error):
    return " ".join(str(error).split()) or type(error).__name__


def synthesize(executable, voice, text, cache_file):
    started = time.monotonic()
    # 原子发布: 先写 .part 再 os.replace, 防中断/并发留半截文件被 usable_audio 误判(审查055须修④)
    media_target = cache_file.with_name(cache_file.name + ".part")
    with tempfile.TemporaryDirectory(prefix="kayakpedia-tts-") as temporary:
        text_file = Path(temporary) / "narration.txt"
        text_file.write_text(text, encoding="utf-8")

        try:
            result = subprocess.run(
                [
                    executable,
                    "--voice", voice,
                    "-f", str(text_file),
                    "--write-media", str(media_target),
                ],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=300,
                check=False,
            )
            if result.returncode != 0:
                detail = error_message(
                    RuntimeError(result.stderr or result.stdout)
                )
                raise RuntimeError(
                    "edge-tts exit {}: {}".format(
                        result.returncode, detail[-1000:]
                    )
                )
            if not usable_audio(media_target):
                raise RuntimeError("edge-tts 未生成非空 MP3")
            os.replace(media_target, cache_file)
        except Exception:
            media_target.unlink(missing_ok=True)
            raise

    return time.monotonic() - started


def copy_audio(cache_file, destination):
    """Publish only a complete copy, without leaving a partial tts.mp3."""
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=".tts-", suffix=".mp3", dir=str(destination.parent)
    )
    os.close(descriptor)
    temporary = Path(temporary_name)
    try:
        shutil.copyfile(cache_file, temporary)
        temporary.chmod(0o644)
        os.replace(temporary, destination)
    finally:
        temporary.unlink(missing_ok=True)


def report_failure(page, relative_path, reason):
    """Remove stale page audio when this build cannot produce valid audio.

    仅限构建树(auto_deploy 的 worktree 全新产物)调用: 那里天然无旧文件, 本函数为 no-op。
    勿对线上 webroot 手动重跑本脚本——瞬时失败会删掉正在服务的音频。
    """
    try:
        (page.parent / "tts.mp3").unlink(missing_ok=True)
    except OSError as error:
        reason += "; 无法删除旧音频: " + error_message(error)
    print("WARN {}: {}".format(relative_path, reason), flush=True)


def summary(pages, synthesized, cached, failed):
    print(
        "SUMMARY pages={} synthesized={} cached={} failed={}".format(
            pages, synthesized, cached, failed
        ),
        flush=True,
    )


def parse_arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site-dir", required=True, type=Path)
    parser.add_argument(
        "--cache-dir", default=Path(DEFAULT_CACHE_DIR), type=Path
    )
    parser.add_argument("--voice", default=DEFAULT_VOICE)
    parser.add_argument("--prefix", default="people")
    return parser.parse_args()


def main():
    args = parse_arguments()
    site_dir = args.site_dir
    prefix = Path(args.prefix)

    try:
        if not site_dir.is_dir():
            raise ValueError("构建产物目录不存在: {}".format(site_dir))
        if (
            prefix.is_absolute()
            or ".." in prefix.parts
            or not prefix.parts
        ):
            raise ValueError("--prefix 必须是站点内的非空相对目录")
        pages = sorted((site_dir / prefix).rglob("*.html"))
    except Exception as error:
        print("WARN {}: {}".format(site_dir, error_message(error)), flush=True)
        summary(0, 0, 0, 1)
        return 0

    if not pages:
        summary(0, 0, 0, 0)
        return 0

    try:
        executable = find_edge_tts()
        if executable is None:
            raise RuntimeError(
                "未找到 edge-tts（PATH 和 ~/.local/bin/edge-tts）"
            )
        ensure_cache_dir(args.cache_dir)
    except Exception as error:
        for page in pages:
            report_failure(
                page, page.relative_to(site_dir).as_posix(),
                error_message(error),
            )
        summary(len(pages), 0, 0, len(pages))
        return 0

    synthesized = 0
    cached = 0
    failed = 0

    for page in pages:
        relative_path = page.relative_to(site_dir).as_posix()
        try:
            text = extract_text(page)
            cache_key = hashlib.sha256(
                (SCRIPT_VER + "\n" + args.voice + "\n" + text).encode(
                    "utf-8"
                )
            ).hexdigest()
            cache_file = args.cache_dir / (cache_key + ".mp3")
            destination = page.parent / "tts.mp3"

            if usable_audio(cache_file):
                copy_audio(cache_file, destination)
                cached += 1
                print("OK {} (cached)".format(relative_path), flush=True)
            else:
                elapsed = synthesize(
                    executable, args.voice, text, cache_file
                )
                synthesized += 1
                copy_audio(cache_file, destination)
                print(
                    "OK {} ({:.1f}s, 新合成)".format(relative_path, elapsed),
                    flush=True,
                )
        except Exception as error:
            failed += 1
            report_failure(page, relative_path, error_message(error))

    summary(len(pages), synthesized, cached, failed)
    return 0  # fail-open: 部署管线调用, 失败只体现在 WARN/SUMMARY


if __name__ == "__main__":
    raise SystemExit(main())
