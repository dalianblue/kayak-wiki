/* kayak-stroke-demo.js — 海洋舟桨法三维示意动画(本站自建, 零外部模型资产)
 * v6: 多动作架构——每个动作=一张"动作卡"(关键帧通道表: 桨位/立刃/艇倾/航向/横移), 选择器切换
 * 术语锚: 《海洋舟大全》第3/4章 + 桨云教学视频七式识别(1206, 仅识别参考, 未引用画面)
 * 示意级简化: 桨随艇移动(未模拟桨叶固水), 人偶程式化, 无水动力
 */
(function () {
  'use strict';
  var CONTAINER_ID = 'kayak-stroke-demo';
  var VENDOR = '/assets/vendor/';

  function loadScript(src, cb) {
    var s = document.createElement('script');
    s.src = src; s.onload = cb;
    s.onerror = function () { var el = document.getElementById(CONTAINER_ID); if (el) el.textContent = '资源加载失败: ' + src; };
    document.head.appendChild(s);
  }

  /* ============ 动作卡(数据层) ============ */
  /* 通道: t 相位(0-1), cx 桨前后(+船头), cy 桨高(水面基准增量), cz 桨横向(+右舷),
     yaw 杆水平朝向, roll 杆轴滚转(立刃), lean 艇横倾(+右倾), hyaw 艇航向(度), drift 艇横移(±右) */
  function row(t, cx, cy, cz, yaw, roll, lean, hyaw, drift) {
    return { t: t, cx: cx, cy: cy, cz: cz, yaw: yaw, roll: roll, lean: lean, hyaw: hyaw, drift: drift };
  }
  function scullRows(base, n, amp) { /* 摇橹: 高频前后摆 */
    var rows = [];
    for (var i = 0; i <= n; i++) {
      var t = i / n;
      rows.push(row(t, base.cx + amp * Math.sin(Math.PI * i), base.cy, base.cz,
                    base.yaw + (i % 2 === 0 ? 0.5 : -0.5), base.roll, base.lean, base.hyaw, base.drift));
    }
    return rows;
  }

  var STROKES = {
    forward: {
      label: '前划(四阶段)', en: 'Forward Stroke',
      phases: [[0, .34, '右侧: 抓水→拉桨→出水'], [.34, .62, '换侧→左侧抓水/拉桨'], [.62, .92, '左侧出水→回位'], [.92, 1, '回位→下周期']],
      kf: [
        row(0.00, 0.00, 0.10, 0.38, -0.15, 0.10, 0.00, 0, 0),
        row(0.18, -0.35, 0.04, 0.42, -0.05, 0.10, -0.03, 0, 0),
        row(0.34, -1.00, 0.10, 0.40, 0.15, 0.12, 0.00, 0, 0),
        row(0.50, -0.45, 0.34, 0.05, 0.35, 0.55, 0.02, 0, 0),
        row(0.62, 0.00, 0.10, -0.38, 0.15, 0.70, 0.03, 0, 0),
        row(0.80, -1.00, 0.10, -0.40, -0.15, 0.68, 0.00, 0, 0),
        row(0.92, -0.45, 0.30, 0.02, -0.30, 0.30, 0.00, 0, 0),
        row(1.00, 0.00, 0.10, 0.38, -0.15, 0.10, 0.00, 0, 0)
      ]
    },
    sideslip: {
      label: '侧滑', en: 'Side Slip',
      phases: [[0, .45, '伸桨→外侧挂水'], [.45, 1, '艇向对侧横移(桨相对水固持, 示意)→回位']],
      kf: [
        row(0.00, -0.50, 0.05, 0.52, 0.05, 0.15, 0.00, 0, 0.00),
        row(0.25, -0.50, 0.02, 0.85, 0.05, 0.15, -0.04, 0, -0.33),
        row(0.50, -0.50, 0.02, 1.18, 0.05, 0.15, -0.06, 0, -0.66),
        row(0.75, -0.50, 0.04, 0.85, 0.05, 0.15, -0.04, 0, -0.33),
        row(1.00, -0.50, 0.05, 0.52, 0.05, 0.15, 0.00, 0, 0.00)
      ]
    },
    hangdraw: {
      label: '后悬挂拉桨', en: 'Back Hanging Draw',
      phases: [[0, .4, '桨伸右后方, 叶面迎水悬挂'], [.4, 1, '艇向桨侧横移靠拢→回位']],
      kf: [
        row(0.00, -0.80, 0.10, 0.60, 0.55, 0.85, 0.00, 0, 0.00),
        row(0.30, -0.85, 0.06, 0.72, 0.60, 0.90, -0.03, 0, 0.28),
        row(0.60, -0.87, 0.05, 0.85, 0.62, 0.92, -0.05, 0, 0.55),
        row(0.80, -0.83, 0.08, 0.72, 0.58, 0.88, -0.03, 0, 0.28),
        row(1.00, -0.80, 0.10, 0.60, 0.55, 0.85, 0.00, 0, 0.00)
      ]
    },
    lowbraceturn: {
      label: '低位支撑转向', en: 'Low Brace Turn',
      phases: [[0, .5, '低姿平叶贴水前扫, 艇倾入弯'], [.5, 1, '扫至船尾, 航向完成转向→回位']],
      kf: [
        row(0.00, 0.05, 0.06, 0.45, -0.30, 0.90, 0.30, 0, 0.00),
        row(0.25, -0.30, 0.04, 0.55, -0.10, 0.90, 0.32, 14, 0.00),
        row(0.50, -0.75, 0.05, 0.50, 0.15, 0.90, 0.30, 28, 0.00),
        row(0.75, -1.10, 0.08, 0.35, 0.40, 0.90, 0.24, 40, 0.00),
        row(0.88, -0.85, 0.12, 0.20, 0.30, 0.80, 0.10, 44, 0.00),
        row(1.00, 0.05, 0.06, 0.45, -0.30, 0.90, 0.30, 0, 0.00)
      ]
    },
    highbraceturn: {
      label: '高位支撑转向', en: 'High Brace Turn',
      phases: [[0, .5, '高位支撑叶锁水, 身压艇倾急转'], [.5, 1, '转向完成, 收桨接前划→回位']],
      kf: [
        row(0.00, -0.10, 0.30, 0.50, -0.35, 0.95, 0.34, 0, 0.00),
        row(0.30, -0.50, 0.26, 0.60, -0.05, 0.95, 0.36, 22, 0.00),
        row(0.60, -0.90, 0.28, 0.50, 0.30, 0.95, 0.34, 42, 0.00),
        row(0.82, -1.05, 0.32, 0.30, 0.50, 0.90, 0.20, 50, 0.00),
        row(1.00, -0.10, 0.30, 0.50, -0.35, 0.95, 0.34, 0, 0.00)
      ]
    },
    backlowbrace: {
      label: '后低位支撑', en: 'Back Low Brace',
      phases: [[0, .6, '桨叶置船尾侧后方贴水支撑'], [.6, 1, '小幅摇橹维持支撑→回位']],
      kf: scullRows({ t: 0, cx: -0.55, cy: 0.05, cz: 0.42, yaw: 0.75, roll: 0.95, lean: -0.05, hyaw: 0, drift: 0 }, 8, 0.10)
    },
    draw: {
      label: '侧拉桨(推拉横移)', en: 'Draw Stroke',
      phases: [[0, .5, '桨伸右舷外→向艇身拉水, 艇右移'], [.5, 1, '再外推→再拉(推拉两拍)→回位']],
      kf: [
        row(0.00, -0.45, 0.08, 0.30, 0.10, 0.20, 0.00, 0, 0.00),
        row(0.20, -0.45, 0.05, 0.62, 0.10, 0.25, -0.02, 0, 0.16),
        row(0.40, -0.45, 0.05, 0.28, 0.10, 0.20, 0.00, 0, 0.30),
        row(0.60, -0.45, 0.05, 0.62, 0.10, 0.25, -0.02, 0, 0.44),
        row(0.80, -0.45, 0.05, 0.28, 0.10, 0.20, 0.00, 0, 0.56),
        row(1.00, -0.45, 0.08, 0.30, 0.10, 0.20, 0.00, 0, 0.56)
      ]
    },
    sculling: {
      label: '摇橹支撑', en: 'Sculling Brace',
      phases: [[0, 1, '桨叶贴水连续前后摇橹, 动态支撑(艇微右倾)']],
      kf: scullRows({ t: 0, cx: 0.15, cy: 0.04, cz: 0.48, yaw: 0.20, roll: 0.92, lean: 0.14, hyaw: 0, drift: 0 }, 16, 0.14)
    }
  };
  var STROKE_KEYS = ['forward', 'sideslip', 'hangdraw', 'lowbraceturn', 'highbraceturn', 'backlowbrace', 'draw', 'sculling'];

  function smooth(x) { return x * x * (3 - 2 * x); }
  function poseAt(kf, t) {
    var i = 0;
    while (i < kf.length - 2 && kf[i + 1].t < t) i++;
    var a = kf[i], b = kf[i + 1];
    var k = smooth(THREE.MathUtils.clamp((t - a.t) / ((b.t - a.t) || 1), 0, 1));
    var out = {};
    ['cx', 'cy', 'cz', 'yaw', 'roll', 'lean', 'hyaw', 'drift'].forEach(function (ch) {
      out[ch] = a[ch] + (b[ch] - a[ch]) * k;
    });
    return out;
  }

  /* ============ 场景层 ============ */
  function init(el) {
    var W = el.clientWidth || 640, H = el.clientHeight || 440;
    var scene = new THREE.Scene();
    scene.background = new THREE.Color(0xdfeef5);
    var camera = new THREE.PerspectiveCamera(38, W / H, 0.1, 100);
    camera.position.set(4.4, 1.45, 3.9);
    var renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(W, H);
    el.textContent = '';
    el.appendChild(renderer.domElement);
    el.style.touchAction = 'none';
    var controls = new THREE.OrbitControls(camera, renderer.domElement);
    controls.target.set(0, 0.22, 0);
    controls.enableDamping = true; controls.dampingFactor = 0.08;
    controls.minDistance = 2.2; controls.maxDistance = 14;
    controls.maxPolarAngle = Math.PI * 0.52;
    scene.add(new THREE.HemisphereLight(0xffffff, 0x88aabb, 0.95));
    var sun = new THREE.DirectionalLight(0xffffff, 0.85); sun.position.set(3, 6, 2); scene.add(sun);

    var water = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), new THREE.MeshLambertMaterial({ color: 0x3f7fa6, transparent: true, opacity: 0.96 }));
    water.rotation.x = -Math.PI / 2; water.position.y = 0; scene.add(water);

    /* rig组=艇+人(横倾/航向/横移作用于组) */
    var rig = new THREE.Group(); scene.add(rig);
    var waterline = new THREE.Mesh(new THREE.CircleGeometry(0.44, 24), new THREE.MeshBasicMaterial({ color: 0x123a4f, transparent: true, opacity: 0.78 }));
    waterline.rotation.x = -Math.PI / 2; waterline.scale.set(6.0, 1.0, 1); waterline.position.y = 0.005; rig.add(waterline);;
    var hull = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 16), new THREE.MeshStandardMaterial({ color: 0x8c2f2f, roughness: 0.55 }));
    hull.scale.set(2.6, 0.15, 0.25); hull.position.y = -0.07; rig.add(hull);
    var coaming = new THREE.Mesh(new THREE.TorusGeometry(0.21, 0.034, 10, 24), new THREE.MeshStandardMaterial({ color: 0x222222, roughness: 0.7 }));
    coaming.rotation.x = Math.PI / 2; coaming.scale.z = 0.82; coaming.position.set(-0.6, 0.10, 0); rig.add(coaming);

    var skin = new THREE.MeshStandardMaterial({ color: 0xd9a066, roughness: 0.6 });
    var cloth = new THREE.MeshStandardMaterial({ color: 0x2e5f8a, roughness: 0.7 });
    var dark = new THREE.MeshStandardMaterial({ color: 0x333333, roughness: 0.8 });
    var person = new THREE.Group(); rig.add(person);
    person.position.set(-0.6, -0.03, 0);
    var hips = new THREE.Mesh(new THREE.SphereGeometry(0.13, 12, 10), cloth); hips.position.y = 0.09; person.add(hips);
    [-1, 1].forEach(function (side) {
      var thigh = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.05, 0.40, 8), cloth);
      thigh.position.set(0.28, 0.03, side * 0.07); thigh.rotation.z = -Math.PI / 2; person.add(thigh);
      var shin = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.045, 0.40, 8), dark);
      shin.position.set(0.68, 0.02, side * 0.07); shin.rotation.z = -Math.PI / 2; person.add(shin);
    });
    var upper = new THREE.Group(); upper.rotation.x = 0.13; person.add(upper);
    var torso = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.1, 0.42, 10), cloth);
    torso.position.y = 0.30; upper.add(torso);
    var head = new THREE.Mesh(new THREE.SphereGeometry(0.105, 14, 12), skin);
    head.position.y = 0.87; upper.add(head);
    var helmet = new THREE.Mesh(new THREE.SphereGeometry(0.115, 14, 10, 0, Math.PI * 2, 0, Math.PI * 0.55), new THREE.MeshStandardMaterial({ color: 0xee6622, roughness: 0.5 }));
    helmet.position.y = 0.88; upper.add(helmet);
    var SH_L = new THREE.Vector3(-0.17, 0.68, 0), SH_R = new THREE.Vector3(0.17, 0.68, 0);

    var paddle = new THREE.Group(); scene.add(paddle);
    var shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, 2.4, 10), dark);
    shaft.rotation.z = Math.PI / 2; paddle.add(shaft);
    var bladeGeo = new THREE.BoxGeometry(0.42, 0.09, 0.016);
    var bladeMat = new THREE.MeshStandardMaterial({ color: 0x9a6a3f, roughness: 0.5, side: THREE.DoubleSide });
    var bladeR = new THREE.Mesh(bladeGeo, bladeMat); bladeR.position.x = 1.35; paddle.add(bladeR);
    var bladeL = new THREE.Mesh(bladeGeo, bladeMat); bladeL.position.x = -1.35; paddle.add(bladeL);

    function limbMesh() { return new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.04, 1, 8), cloth); }
    var armR = { up: limbMesh(), lo: limbMesh(), L1: 0.26, L2: 0.24 };
    var armL = { up: limbMesh(), lo: limbMesh(), L1: 0.26, L2: 0.24 };
    scene.add(armR.up); scene.add(armR.lo); scene.add(armL.up); scene.add(armL.lo); /* 手臂用世界坐标摆放, 必须挂场景根 */

    function put(mesh, A, B) {
      var dir = new THREE.Vector3().subVectors(B, A);
      var len = Math.max(dir.length(), 0.001);
      mesh.scale.set(1, len, 1);
      mesh.position.copy(A).add(B).multiplyScalar(0.5);
      mesh.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir.normalize());
    }
    function ik2(S, T, L1, L2, bend) {
      var ST = new THREE.Vector3().subVectors(T, S);
      var d = THREE.MathUtils.clamp(ST.length(), Math.abs(L1 - L2) + 0.02, L1 + L2 - 0.02);
      var dir = ST.clone().normalize();
      var a = (L1 * L1 - L2 * L2 + d * d) / (2 * d);
      var h = Math.sqrt(Math.max(L1 * L1 - a * a, 0.0001));
      var perp = bend.clone().sub(dir.clone().multiplyScalar(bend.dot(dir)));
      if (perp.lengthSq() < 1e-6) perp.set(0, 0, 1).cross(dir);
      perp.normalize();
      return S.clone().add(dir.multiplyScalar(a)).add(perp.multiplyScalar(h));
    }

    /* UI */
    var ui = document.createElement('div');
    ui.style.cssText = 'position:relative;margin-top:8px;font-size:0.82em;line-height:1.6';
    var btns = STROKE_KEYS.map(function (k) {
      return '<button data-k="' + k + '" style="padding:3px 9px;margin:2px 3px 2px 0">' + STROKES[k].label + '</button>';
    }).join('');
    ui.innerHTML =
      '<div>' + btns + '</div>' +
      '<div style="margin-top:6px"><button id="ksd-play" style="padding:4px 14px">暂停</button> ' +
      '<label style="margin-left:10px">速度 <input id="ksd-speed" type="range" min="0.2" max="2.5" step="0.1" value="1" style="vertical-align:middle;width:110px"></label> ' +
      '<span id="ksd-en" style="margin-left:10px;color:#666"></span></div>' +
      '<div id="ksd-phase" style="margin-top:4px;font-weight:600"></div>' +
      '<div style="color:#666">拖动旋转 · 双指/滚轮缩放 · 转向类动作每循环演示一次转向后回位</div>';
    el.parentNode.insertBefore(ui, el.nextSibling);

    var current = 'forward', playing = true, speed = 1;
    var playBtn = document.getElementById('ksd-play');
    playBtn.addEventListener('click', function () { playing = !playing; this.textContent = playing ? '暂停' : '播放'; });
    document.getElementById('ksd-speed').addEventListener('input', function () { speed = parseFloat(this.value); });
    var phaseEl = document.getElementById('ksd-phase'), enEl = document.getElementById('ksd-en');
    function setStroke(k) {
      current = k; t01 = 0;
      enEl.textContent = 'EN: ' + STROKES[k].en;
      Array.prototype.forEach.call(ui.querySelectorAll('button[data-k]'), function (b) {
        b.style.background = b.dataset.k === k ? '#2e5f8a' : '';
        b.style.color = b.dataset.k === k ? '#fff' : '';
      });
    }
    Array.prototype.forEach.call(ui.querySelectorAll('button[data-k]'), function (b) {
      b.addEventListener('click', function () { setStroke(b.dataset.k); });
    });

    var clock = new THREE.Clock();
    var t01 = 0, elapsed = 0;

    function frame() {
      var dt = Math.min(clock.getDelta(), 0.05);
      if (playing) { elapsed += dt * speed; t01 = elapsed % 1; }
      var st = STROKES[current];
      var p = poseAt(st.kf, t01);

      /* 躯干旋转: 拉桨发力 + 转向动作带倾向 */
      upper.rotation.y = 0.34 * Math.sin(Math.PI * 2 * (t01 + 0.625)) + (p.cz > 0.3 ? 0.12 : 0);

      /* rig变换: 横倾/航向/横移 */
      rig.rotation.z = p.lean; waterline.rotation.z = -p.lean; /* 吃水暗环保持水平 */
      rig.rotation.y = -p.hyaw * Math.PI / 180;
      rig.position.z = p.drift;
      rig.updateMatrixWorld(true);

      /* 桨: 动作卡局部坐标 → rig世界系 */
      paddle.position.set(p.cx, 0.62 + p.cy, p.cz).applyMatrix4(rig.matrixWorld);
      paddle.rotation.set(0.12, -p.hyaw * Math.PI / 180 + p.yaw, 0, 'YXZ');
      shaft.rotation.x = p.roll;
      paddle.updateMatrixWorld(true);

      /* 手臂IK(世界系): 手=杆上±0.52m */
      var shaftDir = new THREE.Vector3(1, 0, 0).applyEuler(paddle.rotation);
      var HR = paddle.position.clone().add(shaftDir.clone().multiplyScalar(0.52));
      var HL = paddle.position.clone().sub(shaftDir.clone().multiplyScalar(0.52));
      [SH_L, SH_R].forEach(function (shLocal, idx) {
        var Sw = shLocal.clone();
        Sw.applyAxisAngle(new THREE.Vector3(0, 1, 0), upper.rotation.y);
        Sw.add(person.position);
        Sw.applyMatrix4(rig.matrixWorld);
        var Tw = (idx === 0) ? HL : HR;
        var bend = new THREE.Vector3(-0.2, -1, idx === 0 ? -0.4 : 0.4);
        var E = ik2(Sw, Tw, armR.L1, armR.L2, bend);
        var L = (idx === 0) ? armL : armR;
        put(L.up, Sw, E); put(L.lo, E, Tw);
      });

      phaseEl.textContent = (playing ? '▶ ' : '⏸ ') + st.label + ' | ' + (function () {
        for (var i = 0; i < st.phases.length; i++) if (t01 >= st.phases[i][0] && t01 < st.phases[i][1]) return st.phases[i][2];
        return st.phases[0][2];
      })() + '（' + (t01 * 100 | 0) + '%）';

      controls.update();
      renderer.render(scene, camera);
      requestAnimationFrame(frame);
    }

    setStroke('forward');
    frame();
    window.__ksd = { scene: scene, camera: camera, renderer: renderer, setStroke: setStroke };
    window.addEventListener('resize', function () {
      var w = el.clientWidth || 640;
      camera.aspect = w / (el.clientHeight || 420);
      camera.updateProjectionMatrix();
      renderer.setSize(w, el.clientHeight || 420);
    });
  }

  function boot() {
    var el = document.getElementById(CONTAINER_ID);
    if (!el || el.dataset.booted) return;
    el.dataset.booted = '1';
    el.textContent = '正在加载三维演示…';
    loadScript(VENDOR + 'three.min.js', function () {
      loadScript(VENDOR + 'OrbitControls.js', function () {
        try { init(el); } catch (e) { el.textContent = '初始化失败: ' + e.message; if (window.console) console.error(e); }
      });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
