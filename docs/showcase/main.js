// Darzi Khata conceptual 3D showcase: thread spool + clay buttons + tech chips.
const stage = document.getElementById('stage');
const fallback = document.getElementById('fallback');
try {
  const THREE = await import('three');
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  stage.appendChild(renderer.domElement);
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 100);
  camera.position.set(0, 2.2, 11);
  scene.add(new THREE.AmbientLight(0xffffff, 0.75));
  const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(4, 6, 6); scene.add(key);
  const rim = new THREE.PointLight(0x58cc02, 30); rim.position.set(-5, 2, -3); scene.add(rim);
  const mat = (c, r = 0.45) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: 0.05 });
  const world = new THREE.Group(); scene.add(world);

  // Thread spool: wooden caps + wound thread cylinder + loose thread curve
  const spool = new THREE.Group();
  const capGeo = new THREE.CylinderGeometry(1.15, 1.15, 0.32, 40);
  const top = new THREE.Mesh(capGeo, mat(0xd9a05b, 0.7)); top.position.y = 1.35;
  const bot = top.clone(); bot.position.y = -1.35;
  const thread = new THREE.Mesh(new THREE.CylinderGeometry(0.92, 0.92, 2.45, 40), mat(0x58cc02, 0.55));
  spool.add(top, bot, thread);
  for (let i = 0; i < 9; i++) {
    const ring = new THREE.Mesh(new THREE.TorusGeometry(0.93, 0.035, 10, 48), mat(0x46a302, 0.5));
    ring.rotation.x = Math.PI / 2; ring.position.y = -1 + i * 0.25; spool.add(ring);
  }
  const curve = new THREE.CatmullRomCurve3([
    new THREE.Vector3(0.9, -0.4, 0), new THREE.Vector3(2.0, -0.9, 0.4),
    new THREE.Vector3(2.7, -1.9, -0.3), new THREE.Vector3(2.1, -2.8, 0.5)]);
  spool.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 48, 0.045, 8), mat(0x7cfc5a, 0.4)));
  world.add(spool);

  // Clay buttons orbiting (4-hole look via dark dots)
  const buttons = [];
  const colors = [0x1cb0f6, 0xffc800, 0xff4b4b, 0xce82ff, 0x14d4c4, 0xff8fab];
  colors.forEach((c, i) => {
    const b = new THREE.Group();
    const disc = new THREE.Mesh(new THREE.CylinderGeometry(0.52, 0.52, 0.18, 36), mat(c, 0.35));
    disc.rotation.x = Math.PI / 2; b.add(disc);
    [[-0.16,-0.16],[0.16,-0.16],[-0.16,0.16],[0.16,0.16]].forEach(([x,y]) => {
      const hole = new THREE.Mesh(new THREE.CylinderGeometry(0.07,0.07,0.22,16), mat(0x17332c,0.8));
      hole.rotation.x = Math.PI/2; hole.position.set(x,y,0); b.add(hole);
    });
    b.userData = { a: i / colors.length * Math.PI * 2, r: 3.4 + (i % 2) * 0.7, s: 0.35 + i * 0.04 };
    world.add(b); buttons.push(b);
  });

  // Sparkle particles
  const N = 260, pos = new Float32Array(N * 3);
  for (let i = 0; i < N; i++) { pos.set([(Math.random()-0.5)*14,(Math.random()-0.5)*8,(Math.random()-0.5)*6-1], i*3); }
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  scene.add(new THREE.Points(pg, new THREE.PointsMaterial({ color: 0xffc800, size: 0.07, transparent: true, opacity: 0.85 })));

  // Drag orbit + wheel zoom (no extra dependency)
  let rx = 0.25, ry = 0.4, dist = 11, drag = false, px = 0, py = 0;
  stage.addEventListener('pointerdown', e => { drag = true; px = e.clientX; py = e.clientY; });
  addEventListener('pointerup', () => drag = false);
  addEventListener('pointermove', e => { if (!drag) return; ry += (e.clientX-px)*0.008; rx += (e.clientY-py)*0.006; rx = Math.max(-0.7, Math.min(0.9, rx)); px = e.clientX; py = e.clientY; });
  stage.addEventListener('wheel', e => { e.preventDefault(); dist = Math.max(7, Math.min(16, dist + e.deltaY*0.01)); }, { passive: false });

  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function resize() {
    const w = stage.clientWidth, h = stage.clientHeight;
    renderer.setSize(w, h); camera.aspect = w / h; camera.updateProjectionMatrix();
  }
  addEventListener('resize', resize); resize();
  const clock = new THREE.Clock();
  (function loop() {
    requestAnimationFrame(loop);
    const t = clock.getElapsedTime();
    if (!reduced) {
      spool.rotation.y = t * 0.7; spool.position.y = Math.sin(t * 1.4) * 0.18;
      buttons.forEach(b => { const u = b.userData, a = u.a + t * u.s;
        b.position.set(Math.cos(a)*u.r, Math.sin(t*1.2+u.a)*0.9, Math.sin(a)*u.r*0.55);
        b.rotation.z = t * 0.6 + u.a; });
    }
    world.rotation.set(rx, ry, 0);
    camera.position.z = dist; camera.lookAt(0, 0, 0);
    renderer.render(scene, camera);
  })();
} catch (e) {
  fallback.hidden = false;
}
