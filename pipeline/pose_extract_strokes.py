#!/usr/bin/env python3
"""桨云教学视频逐帧姿态提取 → 关节角时间序列(动作卡校准用)
用法: poseenv/bin/python pipeline/pose_extract_strokes.py
输出: pipeline/pose_1206/landmarks.jsonl (原始关键点, gitignore不入git)
      pipeline/pose_1206/angles.jsonl     (逐帧关节角)
      stdout: 逐式窗口摘要
口径: 上肢8点+双髋; 角度均在图像平面2D投影(透视误差存在, 置信度=中)
"""
import cv2, json, os, math
import mediapipe as mp

VID = "source_docs/jiangyun-strokes-video/桨云桨法教学_小红书大嘴150zbbqq4z3_47s720p.mp4"
OUT = "pipeline/pose_1206"
os.makedirs(OUT, exist_ok=True)

# 七式时间窗(秒, 依字幕帧核对; 端点宽松, 角度序列里再看相位)
WINDOWS = {
    "sideslip":      (6.0, 11.0),
    "hangdraw":      (11.0, 15.5),
    "lowbraceturn":  (15.5, 21.0),
    "highbraceturn": (21.0, 28.0),
    "backlowbrace":  (28.0, 32.5),
    "draw":          (32.5, 40.5),
    "sculling":      (40.5, 46.8),
}
PTS = {  # mediapipe索引→名
    11: "L_sho", 12: "R_sho", 13: "L_elb", 14: "R_elb",
    15: "L_wri", 16: "R_wri", 23: "L_hip", 24: "R_hip",
}

def ang(a, b, c):
    """角abc(以b为顶点, 度)"""
    v1 = (a[0]-b[0], a[1]-b[1]); v2 = (c[0]-b[0], c[1]-b[1])
    n1 = math.hypot(*v1); n2 = math.hypot(*v2)
    if n1 < 1e-4 or n2 < 1e-4:
        return None
    cosv = max(-1, min(1, (v1[0]*v2[0]+v1[1]*v2[1])/(n1*n2)))
    return round(math.degrees(math.acos(cosv)), 1)

lm_f = open(f"{OUT}/landmarks.jsonl", "w")
ag_f = open(f"{OUT}/angles.jsonl", "w")
mp_pose = mp.solutions.pose
cap = cv2.VideoCapture(VID)
fps = cap.get(cv2.CAP_PROP_FPS)
n_frames = 0, 0
i = 0
ok = 0
with mp_pose.Pose(static_image_mode=False, model_complexity=1) as pose:
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        t = i / fps
        res = pose.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        row = {"t": round(t, 3), "pts": {}}
        if res.pose_landmarks:
            lm = res.pose_landmarks.landmark
            H, W = frame.shape[:2]
            pts = {}
            vis = {}
            for idx, name in PTS.items():
                pts[name] = [round(lm[idx].x * W, 1), round(lm[idx].y * H, 1)]
                vis[name] = round(lm[idx].visibility, 2)
            row["pts"] = pts
            row["vis"] = vis
            ok += 1
            # 关节角(仅在相关点可见度≥0.5时计算)
            a = {}
            P = pts
            def v(n): return vis.get(n, 0)
            if v("L_sho") > .5 and v("L_elb") > .5 and v("L_wri") > .5:
                a["L_elbow"] = ang(P["L_sho"], P["L_elb"], P["L_wri"])
            if v("R_sho") > .5 and v("R_elb") > .5 and v("R_wri") > .5:
                a["R_elbow"] = ang(P["R_sho"], P["R_elb"], P["R_wri"])
            if v("L_sho") > .5 and v("R_sho") > .5:
                # 肩线倾角(躯干旋转/侧倾代理, 相对水平线)
                dx = P["R_sho"][0]-P["L_sho"][0]; dy = P["R_sho"][1]-P["L_sho"][1]
                a["sho_line"] = round(math.degrees(math.atan2(dy, dx)), 1)
                # 肩宽(像素, 比例稳定性哨兵)
                a["sho_w"] = round(math.hypot(dx, dy), 1)
            for key in (("L_sho","L_hip","L_elb"), ("R_sho","R_hip","R_elb")):
                if v(key[0]) > .5 and v(key[1]) > .5 and v(key[2]) > .5:
                    a[key[0][0]+"_sho_flex"] = ang(P[key[1]], P[key[0]], P[key[2]])
            if v("L_wri") > .5 and v("R_wri") > .5:
                dx = P["R_wri"][0]-P["L_wri"][0]; dy = P["R_wri"][1]-P["L_wri"][1]
                # 桨杆倾角(0=水平, 正=右手端高; 背拍视角下=前后倾为主)
                a["shaft"] = round(math.degrees(math.atan2(-dy, dx)), 1)
                a["shaft_len"] = round(math.hypot(dx, dy), 1)
            row["ang"] = a
            ag_f.write(json.dumps(row, ensure_ascii=False) + "\n")
        lm_f.write(json.dumps(row, ensure_ascii=False) + "\n")
        i += 1
cap.release(); lm_f.close(); ag_f.close()
print(f"总帧{i} 姿态检出{ok} ({100*ok/max(i,1):.0f}%) → {OUT}/")

# 逐式摘要
import statistics as st
def summarize():
    rows = [json.loads(l) for l in open(f"{OUT}/angles.jsonl")]
    print(f"\n{'式':<15}{'帧':>5} {'L肘中位':>8} {'R肘中位':>8} {'肘幅(min-max)':>14} {'肩线中位':>8} {'杆角中位':>8} {'杆角范围':>12}")
    for name, (t0, t1) in WINDOWS.items():
        sel = [r for r in rows if t0 <= r["t"] < t1 and r.get("ang")]
        if len(sel) < 10:
            print(f"{name:<15}{len(sel):>5}  (样本不足)")
            continue
        le = [r["ang"]["L_elbow"] for r in sel if r["ang"].get("L_elbow")]
        re = [r["ang"]["R_elbow"] for r in sel if r["ang"].get("R_elbow")]
        sl = [r["ang"]["sho_line"] for r in sel if r["ang"].get("sho_line") is not None]
        sa = [r["ang"]["shaft"] for r in sel if r["ang"].get("shaft") is not None]
        def med(x): return round(st.median(x)) if x else "-"
        def rng(x): return f"{min(x):.0f}~{max(x):.0f}" if x else "-"
        print(f"{name:<15}{len(sel):>5} {med(le):>8} {med(re):>8} {rng(le+re):>14} {med(sl):>8} {med(sa):>8} {rng(sa):>12}")

summarize()
