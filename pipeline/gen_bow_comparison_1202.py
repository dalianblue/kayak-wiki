#!/usr/bin/env python3
"""gen_bow_comparison_1202.py — 重生成船头对比示意图(施主1202令: 阿留申艏应=前开水平凹槽分叉艏)
旧图错误: 凹槽朝上开口的燕尾双叉。参考: 施主提供实物照(喙状上唇前伸+下唇圆顺)
输出: /tmp/bow_new.png ; exit 1 = API失败(不静默)"""
import json, sys, time, base64, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key'} <= cfg.keys(), f'gpt.md缺字段: {cfg.keys()}'

PROMPT = """Hand-drawn ethnographic watercolor diagram, side profile view, white background, clean minimal style with dark brown seam lines and light blue waterline beneath each hull. Two traditional skin-on-frame kayaks stacked vertically on one landscape canvas for bow-shape comparison, no text, no labels, no captions.

TOP HULL - Greenland qajaq: extremely long, low, slender willow-leaf hull; the bow at the LEFT ends in a single sharp point that sweeps forward and slightly upward (one thin tip, NO notch, NO fork); low flat deck; small oval cockpit amidships; thin deck lines.

BOTTOM HULL - Aleut baidarka: deeper and slightly heavier hull; the bow at the LEFT is a BIFID BOW: at the very front tip there is a narrow horizontal SLOT that opens FORWARD, splitting the bow into two lips - the upper lip extends forward like a short beak curving slightly upward, the lower lip is rounded and full, flowing smoothly down into the forefoot. The forward-opening slot between the two lips must be clearly visible as a dark horizontal gap at the tip. The stern at the right is slightly upturned. Small oval cockpit amidships, thin deck lines.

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
    open('/tmp/bow_new.png', 'wb').write(base64.b64decode(item['b64_json']))
elif item.get('url'):
    urllib.request.urlretrieve(item['url'], '/tmp/bow_new.png')
else:
    print('[FAIL] 无图像数据:', list(item.keys()))
    sys.exit(1)
print(f'[OK] 生成完成 -> /tmp/bow_new.png ({time.time()-t0:.0f}s)')
