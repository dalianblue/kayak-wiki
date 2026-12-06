/* kayak-stroke-demo.js — 海洋舟前划动作三维示意动画(本站自建, 零外部模型资产)
 * 模式: 单页交互JS(transcript-player先例)——无容器即静默退出, 供应商库按需懒加载
 * 术语锚: 抓水(catch)/拉桨(drive)/出水(release)/复位(recovery) = 《海洋舟大全》第3章口径
 */
(function () {
  'use strict';
  var CONTAINER_ID = 'kayak-stroke-demo';
  var VENDOR = '/assets/vendor/';
  var loading = false;

  function loadScript(src, cb) {
    var s = document.createElement('script');
    s.src = src;
    s.onload = cb;
    s.onerror = function () { host().textContent = '演示脚本资源加载失败: ' + src; };
    document.head.appendChild(s);
  }
  function host() { return document.getElementById(CONTAINER_ID); }

  function boot() {
    var el = host();
    if (!el || el.dataset.booted) return;
    el.dataset.booted = '1';
    el.textContent = '正在加载三维演示…';
    loadScript(VENDOR + 'three.min.js', function () {
      loadScript(VENDOR + 'OrbitControls.js', function () { try { init(el); } catch (e) { el.textContent = '演示初始化失败: ' + e.message; } });
    });
  }

  function limb(mat, L1, L2) { /* 两节肢体: 单位圆柱, 按两点摆放时缩放 */
    var g = new THREE.CylinderGeometry(0.045, 0.04, 1, 8);
    var up = new THREE.Mesh(g, mat); var lo = new THREE.Mesh(g, mat);
    return { up: up, lo: lo, L1: L1, L2: L2 };
  }
  function placeLimb(limb, S, E, T) {
    function put(mesh, A, B) {
      var dir = new THREE.Vector3().subVectors(B, A);
      var len = Math.max(dir.length(), 0.001);
      mesh.scale.set(1, len, 1);
      mesh.position.copy(A).add(B).multiplyScalar(0.5);
      mesh.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir.normalize());
    }
    put(limb.up, S, E); put(limb.lo, E, T);
  }
  function ik2(S, T, L1, L2, bend) { /* 平面两骨IK, bend=肘弯提示方向 */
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
  function smooth(t) { return t * t * (3 - 2 * t); }

  function init(el) {
    var W = el.clientWidth || 640, H = el.clientHeight || 420;
    var scene = new THREE.Scene();
    scene.background = new THREE.Color(0xdfeef5);
    var camera = new THREE.PerspectiveCamera(42, W / H, 0.1, 100);
    camera.position.set(3.2, 1.9, 3.4);
    var renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(W, H);
    el.textContent = '';
    el.appendChild(renderer.domElement);
    el.style.touchAction = 'none';

    var controls = new THREE.OrbitControls(camera, renderer.domElement);
    controls.target.set(0, 0.35, 0);
    controls.enableDamping = true; controls.dampingFactor = 0.08;
    controls.minDistance = 1.6; controls.maxDistance = 9;
    controls.maxPolarAngle = Math.PI * 0.52;

    scene.add(new THREE.HemisphereLight(0xffffff, 0x88aabb, 0.95));
    var sun = new THREE.DirectionalLight(0xffffff, 0.85); sun.position.set(3, 6, 2); scene.add(sun);

    /* 水面 */
    var water = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), new THREE.MeshLambertMaterial({ color: 0x3f7fa6, transparent: true, opacity: 0.82 }));
    water.rotation.x = -Math.PI / 2; water.position.y = -0.16; scene.add(water);

    /* 艇: 程序化低模(椭球壳+座舱圈), 本站自建几何 */
    var boat = new THREE.Group();
    var hull = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 16), new THREE.MeshStandardMaterial({ color: 0x8c2f2f, roughness: 0.55 }));
    hull.scale.set(2.3, 0.42, 0.42); hull.position.y = 0.12; boat.add(hull);
    var coaming = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.035, 10, 24), new THREE.MeshStandardMaterial({ color: 0x222222, roughness: 0.7 }));
    coaming.rotation.x = Math.PI / 2; coaming.position.set(-0.05, 0.5, 0); boat.add(coaming);
    scene.add(boat);

    /* 人(程式化): 臀部定位于座舱, 上身组可绕Y转(躯干旋转) */
    var skin = new THREE.MeshStandardMaterial({ color: 0xd9a066, roughness: 0.6 });
    var cloth = new THREE.MeshStandardMaterial({ color: 0x2e5f8a, roughness: 0.7 });
    var dark = new THREE.MeshStandardMaterial({ color: 0x333333, roughness: 0.8 });
    var person = new THREE.Group(); scene.add(person);
    person.position.set(-0.05, 0.42, 0);
    var hips = new THREE.Mesh(new THREE.SphereGeometry(0.13, 12, 10), cloth); hips.position.y = 0.16; person.add(hips);
    /* 静态腿: 大腿+小腿双侧 */
    [-1, 1].forEach(function (side) {
      var thigh = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.05, 0.34, 8), cloth);
      thigh.position.set(side * 0.09, 0.06, 0.16); thigh.rotation.x = -1.15; person.add(thigh);
      var shin = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.045, 0.34, 8), dark);
      shin.position.set(side * 0.09, 0.05, 0.44); shin.rotation.x = -0.25; person.add(shin);
    });
    var upper = new THREE.Group(); /* 上身组: 躯干旋转作用于此 */
    person.add(upper);
    var torso = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.1, 0.42, 10), cloth);
    torso.position.y = 0.42; upper.add(torso);
    var head = new THREE.Mesh(new THREE.SphereGeometry(0.105, 14, 12), skin);
    head.position.y = 0.72; upper.add(head);
    var helmet = new THREE.Mesh(new THREE.SphereGeometry(0.115, 14, 10, 0, Math.PI * 2, 0, Math.PI * 0.55), new THREE.MeshStandardMaterial({ color: 0xee6622, roughness: 0.5 }));
    helmet.position.y = 0.73; upper.add(helmet);
    var SH_L = new THREE.Vector3(-0.17, 0.58, 0), SH_R = new THREE.Vector3(0.17, 0.58, 0); /* 肩局部坐标 */

    /* 桨: 杆+双叶(斜置) */
    var paddle = new THREE.Group();
    var shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 2.1, 10), dark);
    shaft.rotation.z = Math.PI / 2; paddle.add(shaft);
    var bladeGeo = new THREE.BoxGeometry(0.46, 0.16, 0.018);
    var bladeMat = new THREE.MeshStandardMaterial({ color: 0x2277cc, roughness: 0.45, side: THREE.DoubleSide });
    var bladeR = new THREE.Mesh(bladeGeo, bladeMat); bladeR.position.x = 1.2; paddle.add(bladeR);
    var bladeL = new THREE.Mesh(bladeGeo, bladeMat); bladeL.position.x = -1.2; paddle.add(bladeL);
    scene.add(paddle);

    /* 手臂: 两骨IK */
    var armR = limb(cloth, 0.26, 0.24), armL = limb(cloth, 0.26, 0.24);
    scene.add(armR.up); scene.add(armR.lo); scene.add(armL.up); scene.add(armL.lo); /* 手臂用世界坐标摆放, 必须挂场景根 */

    /* 关键帧: t∈[0,1) 一个完整前划周期(右侧拉桨→换侧→左侧拉桨→回位)
     * cx=前后(+船头), cy=高度, cz=横向(+右舷), yaw=杆水平朝向, roll=杆轴滚转(立刃) */
    var KF = [
      { t: 0.00, cx: 0.55, cy: 0.10, cz: 0.38, yaw: -0.15, roll: 0.10 },   /* 右抓水 */
      { t: 0.18, cx: 0.20, cy: 0.04, cz: 0.42, yaw: -0.05, roll: 0.10 },   /* 右拉桨中段 */
      { t: 0.34, cx: -0.45, cy: 0.10, cz: 0.40, yaw: 0.15, roll: 0.12 },   /* 右出水 */
      { t: 0.50, cx: 0.10, cy: 0.34, cz: 0.05, yaw: 0.35, roll: 0.55 },    /* 换侧(杆过顶前送) */
      { t: 0.62, cx: 0.55, cy: 0.10, cz: -0.38, yaw: 0.15, roll: 0.70 },   /* 左抓水 */
      { t: 0.80, cx: -0.45, cy: 0.10, cz: -0.40, yaw: -0.15, roll: 0.68 }, /* 左拉桨末+左出水 */
      { t: 0.92, cx: 0.10, cy: 0.30, cz: 0.02, yaw: -0.30, roll: 0.30 },   /* 回位 */
      { t: 1.00, cx: 0.55, cy: 0.10, cz: 0.38, yaw: -0.15, roll: 0.10 }
    ];
    function poseAt(t) {
      var i = 0;
      while (i < KF.length - 2 && KF[i + 1].t < t) i++;
      var a = KF[i], b = KF[i + 1];
      var k = smooth(THREE.MathUtils.clamp((t - a.t) / (b.t - a.t), 0, 1));
      function lerp(p, q) { return p + (q - p) * k; }
      return { cx: lerp(a.cx, b.cx), cy: lerp(a.cy, b.cy), cz: lerp(a.cz, b.cz), yaw: lerp(a.yaw, b.yaw), roll: lerp(a.roll, b.roll) };
    }
    var PHASES = [
      [0.00, 0.34, '右侧: 抓水 → 拉桨 → 出水'],
      [0.34, 0.62, '换侧复位 → 左侧: 抓水 → 拉桨'],
      [0.62, 0.92, '左侧: 出水 → 回位'],
      [0.92, 1.00, '回位 → 下一周期右侧抓水']
    ];

    /* UI 覆层 */
    var ui = document.createElement('div');
    ui.style.cssText = 'position:relative;margin-top:8px;font-size:0.82em;line-height:1.5';
    ui.innerHTML =
      '<button id="ksd-play" style="padding:4px 14px">暂停</button> ' +
      '<label style="margin-left:10px">速度 <input id="ksd-speed" type="range" min="0.2" max="2.5" step="0.1" value="1" style="vertical-align:middle;width:120px"></label> ' +
      '<span id="ksd-phase" style="margin-left:10px;font-weight:600"></span> ' +
      '<span style="margin-left:10px;color:#666">拖动旋转 · 双指/滚轮缩放</span>';
    el.parentNode.insertBefore(ui, el.nextSibling);
    var playing = true, speed = 1;
    document.getElementById('ksd-play').addEventListener('click', function () {
      playing = !playing;
      this.textContent = playing ? '暂停' : '播放';
    });
    document.getElementById('ksd-speed').addEventListener('input', function () { speed = parseFloat(this.value); });
    var phaseEl = document.getElementById('ksd-phase');

    var clock = new THREE.Clock();
    var t01 = 0, elapsed = 0;

    function frame() {
      var dt = Math.min(clock.getDelta(), 0.05);
      if (playing) { elapsed += dt * speed; t01 = elapsed % 1; }
      var p = poseAt(t01);

      /* 躯干旋转: 右拉桨时躯干向右转 */
      var torsoYaw = 0.34 * Math.sin(Math.PI * 2 * (t01 + 0.625)); /* t=0.125(右拉中)最大右转 */
      upper.rotation.y = torsoYaw;

      /* 桨位置与姿态 */
      paddle.position.set(p.cx, 0.62 + p.cy, p.cz);
      paddle.rotation.y = p.yaw;
      paddle.rotation.x = 0.12;
      shaft.rotation.x = p.roll; /* 立刃滚转 */

      /* 手臂IK: 手=杆上±0.52m处(随滚转微升沉) */
      var shaftDir = new THREE.Vector3(1, 0, 0).applyEuler(paddle.rotation);
      var HR = paddle.position.clone().add(shaftDir.clone().multiplyScalar(0.52));
      var HL = paddle.position.clone().sub(shaftDir.clone().multiplyScalar(0.52));
      [SH_L, SH_R].forEach(function (shLocal, idx) {
        var S = shLocal.clone().applyAxisAngle(new THREE.Vector3(0, 1, 0), torsoYaw).add(person.position).add(new THREE.Vector3(0, 0, 0));
        var T = (idx === 0) ? HL : HR;
        var bend = new THREE.Vector3(-0.2, -1, idx === 0 ? -0.4 : 0.4);
        var E = ik2(S, T, armR.L1, armR.L2, bend);
        placeLimb(idx === 0 ? armL : armR, S, E, T);
      });

      /* 艇随桨微倾微沉(示意) */
      boat.rotation.z = -0.05 * Math.sin(Math.PI * 2 * t01);
      boat.position.y = 0.015 * Math.sin(elapsed * 2.2);

      phaseEl.textContent = (playing ? '▶ ' : '⏸ ') + (function () {
        for (var i = 0; i < PHASES.length; i++) if (t01 >= PHASES[i][0] && t01 < PHASES[i][1]) return PHASES[i][2];
        return PHASES[0][2];
      })() + '（周期 ' + (t01 * 100 | 0) + '%）';

      controls.update();
      renderer.render(scene, camera);
      requestAnimationFrame(frame);
    }
    window.__ksd = { scene: scene, camera: camera, renderer: renderer };
    frame();

    window.addEventListener('resize', function () {
      var w = el.clientWidth || 640;
      camera.aspect = w / (el.clientHeight || 420);
      camera.updateProjectionMatrix();
      renderer.setSize(w, el.clientHeight || 420);
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
