#!/usr/bin/env python3
"""gen_bow_comparison_1202b.py — 船头对比图重生成v2(按施主第二张实物参考照修:
上唇短小圆钝短喙状、凹槽=窄U形朝前开口位于前缘中上部、下唇更厚更宽、甲板线近水平微上拱、船头轻微上翘)
输出: /tmp/bow_new2.png ; exit 1 = API失败(不静默)"""
import json, sys, time, base64, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key'} <= cfg.keys(), f'gpt.md缺字段: {cfg.keys()}'

PROMPT = """Hand-drawn ethnographic watercolor diagram, side profile view, white background, clean minimal style with dark brown seam lines and light blue waterline beneath each hull. Two traditional skin-on-frame kayaks stacked vertically on one landscape canvas for bow-shape comparison, no text, no labels, no captions.

TOP HULL - Greenland qajaq: extremely long, low, slender willow-leaf hull; the bow at the LEFT ends in a single sharp point that sweeps forward and slightly upward (one thin tip, NO notch, NO fork); low deck with a gentle upward camber; small oval cockpit amidships; thin deck lines.

BOTTOM HULL - Aleut baidarka: deeper, fuller hull; the bow at the LEFT is a BIFID BOW built like this: near the middle-upper part of the bow's front edge there is a NARROW U-SHAPED GROOVE, its opening facing FORWARD (horizontal, not vertical), cutting the bow edge into two parts. The UPPER part above the groove is short, stubby and rounded - a blunt little beak that protrudes only slightly forward, angled only very mildly upward; it must NOT be a long, thin, sharply upturned beak. The LOWER part below the groove is noticeably thicker and fuller than the upper part, with a blunt rounded front, flowing smoothly back and down into the hull bottom. The deck line runs from the groove backward near horizontal with a gentle upward camber. The bow rises only subtly above the run of the hull. The forward-opening U groove between the two parts must be clearly visible as a small dark notch at the tip. Stern at the right slightly upturned. Small oval cockpit amidships, thin deck lines.

Same warm beige/cream hull colors for both, same drawing style, generous white spacing between the two hulls."""

req = urllib.request.Request(
    cfg['base'].rstrip('/') + '/v1/images/generations',
    data=json.dumps({'model': 'gpt-image-2.6-flare', 'prompt': PROMPT, 'n': 1, 'size': '1536x1024'}).encode(),
    headers={'Authorization': f'Bearer {cfg["key"]}', 'Content-Type': 'application/json'})
t0 = time.time()
try:
    r = urllib.request.urlopen(req, timeout=600)
    d = json.loads(r.read())
except Exception as e:
    print('[FAIL] API:', e)
    sys.exit(1)

item = d['data'][0]
if item.get('b64_json'):
    open('/tmp/bow_new2.png', 'wb').write(base64.b64decode(item['b64_json']))
elif item.get('url'):
    urllib.request.urlretrieve(item['url'], '/tmp/bow_new2.png')
else:
    print('[FAIL] 无图像数据:', list(item.keys()))
    sys.exit(1)
print(f'[OK] 生成完成 -> /tmp/bow_new2.png ({time.time()-t0:.0f}s)')
