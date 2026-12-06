#!/usr/bin/env python3
"""二遍精化: 切换检测+严过滤+逐秒剖面 → 可信逐式数值(动作卡校准口径)
用法: /root/workspace/poseenv/bin/python pipeline/pose_refine_strokes.py
"""
import json, math, os, statistics as st

OUT = "pipeline/pose_1206"
rows = [json.loads(l) for l in open(f"{OUT}/angles.jsonl")]

# ---- 逐秒检出剖面(找死区/换镜) ----
per_sec = {}
for r in rows:
    per_sec.setdefault(int(r["t"]), 0)
    per_sec[int(r["t"])] += 1
print("逐秒检出帧数(0=镜头切换/未检出):")
line = " ".join(f"{s}:{per_sec.get(s,0)}" for s in sorted(per_sec))
print(line)

# ---- 全局尺度哨兵: 肩宽中位 ----
sho_ws = [r["ang"]["sho_w"] for r in rows if r.get("ang", {}).get("sho_w")]
sho_med = st.median(sho_ws)
print(f"\n肩宽中位={sho_med:.0f}px (n={len(sho_ws)})")

def circular_med(deg):
    """角度环中位(向量均值法)"""
    rad = [math.radians(d) for d in deg]
    x = st.median([math.cos(a) for a in rad]); y = st.median([math.sin(a) for a in rad])
    if abs(x) < 1e-9 and abs(y) < 1e-9:
        return None
    return round(math.degrees(math.atan2(y, x)))

def pctl(x, p):
    x = sorted(x); k = max(0, min(len(x)-1, int(round((len(x)-1)*p/100))))
    return round(x[k])

WINDOWS = {
    "sideslip":      (6.0, 11.0),
    "hangdraw":      (11.0, 15.5),
    "lowbraceturn":  (15.5, 21.0),
    "highbraceturn": (21.0, 28.0),
    "backlowbrace":  (28.0, 32.5),
    "draw":          (32.5, 40.5),
    "sculling":      (40.5, 46.8),
}

print(f"\n严过滤后逐式数值(vis≥0.6, 肩宽0.4~2.5×中位, 肘角20~170):")
print(f"{'式':<15}{'帧':>5} {'L肘P10/50/90':>14} {'R肘P10/50/90':>14} {'肩线cMed':>9} {'杆角cMed':>9} {'杆角IQR':>12}")
summary = {}
for name, (t0, t1) in WINDOWS.items():
    sel = []
    for r in rows:
        if not (t0 <= r["t"] < t1) or not r.get("ang"):
            continue
        v = r.get("vis", {})
        a = r["ang"]
        sw = a.get("sho_w")
        if not sw or not (0.4*sho_med <= sw <= 2.5*sho_med):
            continue
        if any(v.get(k, 0) < 0.6 for k in ("L_sho", "R_sho")):
            continue
        sel.append(a)
    le = [a["L_elbow"] for a in sel if a.get("L_elbow") and 20 <= a["L_elbow"] <= 170]
    re = [a["R_elbow"] for a in sel if a.get("R_elbow") and 20 <= a["R_elbow"] <= 170]
    sl = [a["sho_line"] for a in sel if a.get("sho_line") is not None]
    sa = [a["shaft"] for a in sel if a.get("shaft") is not None]
    cm_sl = circular_med(sl) if sl else None
    cm_sa = circular_med(sa) if sa else None
    sa_iqr = ""
    if sa:
        # 杆角相对环中位的偏移分布
        offs = [((d - cm_sa + 180) % 360) - 180 for d in sa]
        sa_iqr = f"P10 {pctl(offs,10):+.0f} P90 {pctl(offs,90):+.0f}"
    def trip(x): return f"{pctl(x,10)}/{pctl(x,50)}/{pctl(x,90)}" if x else "-"
    print(f"{name:<15}{len(sel):>5} {trip(le):>14} {trip(re):>14} {str(cm_sl):>9} {str(cm_sa):>9} {sa_iqr:>12}")
    summary[name] = {"n": len(sel), "L_elbow": trip(le), "R_elbow": trip(re),
                     "sho_line": cm_sl, "shaft_cmed": cm_sa, "shaft_iqr": sa_iqr}
json.dump(summary, open(f"{OUT}/refined_summary.json", "w"), ensure_ascii=False, indent=1)
print(f"\n→ {OUT}/refined_summary.json")
