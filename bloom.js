// פרח תלת־ממדי שנושם: עלי כותרת בזווית הזהב, 4 שניות פתיחה ו־6 סגירה
{
  const host = document.getElementById('bloom');
  const T = window.THREE, still = matchMedia('(prefers-reduced-motion:reduce)').matches;
  let r = null;
  try { if (T && host) r = new T.WebGLRenderer({ alpha: true, antialias: true }); } catch {}
  if (r) {
    host.classList.add('live');
    r.setPixelRatio(Math.min(devicePixelRatio, 2)); r.outputEncoding = T.sRGBEncoding; r.toneMapping = T.ACESFilmicToneMapping; r.toneMappingExposure = 1.12;
    r.shadowMap.enabled = true; r.shadowMap.type = T.PCFSoftShadowMap;
    host.append(r.domElement);
    const sc = new T.Scene(), cam = new T.PerspectiveCamera(30, 1, .1, 60), g = new T.Group(); cam.position.set(0, 0, 9.4); sc.add(g);
    sc.add(new T.HemisphereLight(0xfff6e2, 0x3c5a4c, .75));
    const sun = new T.DirectionalLight(0xffefd2, 1.75); sun.position.set(-4, 5, 6); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024);
    Object.assign(sun.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4, near: 1, far: 18 }); sun.shadow.bias = -.002; sun.shadow.normalBias = .03; sc.add(sun);
    const rim = new T.DirectionalLight(0x9fd6c0, .6); rim.position.set(5, -1, -3); sc.add(rim);
    // עלה: משטח מעוקל שצר בבסיס ובקצה
    const U = 10, V = 16, geo = new T.PlaneGeometry(1, 1, U, V), p = geo.attributes.position, col = [];
    for (let i = 0; i < p.count; i++) {
      const u = p.getX(i) * 2, v = p.getY(i) + .5, w = .36 * Math.pow(Math.sin(Math.PI * Math.pow(v * .95 + .03, .72)), .8);
      p.setXYZ(i, u * w, v * 1.5, .34 * v * v - .16 * v + u * u * w * .55 - .05 * Math.cos(u * 1.6));
      const c = .42 + .62 * Math.pow(v, .7) - .1 * (1 - Math.min(1, Math.abs(u) * 3)); col.push(c, c, c);
    }
    geo.setAttribute('color', new T.Float32BufferAttribute(col, 3)); geo.computeVertexNormals();
    const N = 150, mesh = new T.InstancedMesh(geo, new T.MeshStandardMaterial({ side: T.DoubleSide, vertexColors: true, roughness: .62, metalness: .02 }), N);
    mesh.castShadow = mesh.receiveShadow = true; mesh.frustumCulled = false;
    const stops = ['#f0d6a4', '#d9ad70', '#c9d6b8', '#8fbda3', '#3f8a70', '#1d5a48'].map(h => new T.Color(h).convertSRGBToLinear());
    const c = new T.Color();
    for (let i = 0; i < N; i++) { const t = Math.pow(i / (N - 1), .85) * (stops.length - 1), k = Math.min(stops.length - 2, t | 0); mesh.setColorAt(i, c.copy(stops[k]).lerp(stops[k + 1], t - k)); }
    g.add(mesh);
    const o = new T.Object3D(); o.rotation.order = 'ZXY';
    const pose = open => {
      for (let i = 0; i < N; i++) {
        const t = i / (N - 1), a = i * 2.399963, rad = .1 + .62 * Math.sqrt(t);
        const tilt = 1.42 - (1.62 * Math.pow(t, .8)) * open;
        o.position.set(-Math.sin(a) * rad * .55, Math.cos(a) * rad * .55, .75 * (1 - t) * .9);
        o.rotation.set(tilt, 0, a); o.scale.setScalar((.42 + 1.02 * Math.pow(t, .7)) * (1 + .04 * Math.sin(i * 7.3)));
        o.updateMatrix(); mesh.setMatrixAt(i, o.matrix);
      }
      mesh.instanceMatrix.needsUpdate = true;
    };
    let mx = 0, my = 0, seen = true, raf = 0; const t0 = performance.now();
    addEventListener('pointermove', e => { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; }, { passive: true });
    // הקנבס מכסה את כל הכניסה, והפרח מונח לפי הטקסט: עלי הכותרת עוברים רק מעל הקצה הריק של שורת החיפוש
    const floor = new T.Mesh(new T.PlaneGeometry(60, 60), new T.ShadowMaterial({ opacity: .12 })); floor.position.z = -1.1; floor.receiveShadow = true; sc.add(floor); sc.add(sun.target);
    const hero = host.parentElement, ask = hero.querySelector('.ask'), row = hero.querySelector('.row');
    const place = (w, h) => {
      const H = hero.getBoundingClientRect(), a = ask.getBoundingClientRect(), ltr = document.documentElement.dir === 'ltr', m = q => ltr ? q : w - q; // m: מרחק מצד ההתחלה
      let R, x, y;
      if (w > 760) { R = Math.min(w * .29, h * .47, 430); x = (ltr ? a.right - H.left : w - (a.left - H.left)) - 64 + R; y = Math.min(h - R * .98, Math.max(R * .92, a.top - H.top - R * .1)); }
      else { const l = row.lastElementChild?.getBoundingClientRect(), rb = row.getBoundingClientRect(), far = l ? (ltr ? l.right - H.left : w - (l.left - H.left)) : w; R = Math.min(w * .47, 240); x = w * (far < w * .62 ? .68 : .5); const q = R * 1.12, dx = Math.max(0, x - far); y = rb.bottom - H.top + 6 + Math.max(R * .5, dx < q ? Math.sqrt(q * q - dx * dx) : 0); }
      const u = h / (2 * 9.4 * Math.tan(Math.PI / 12)), px = (m(x) - w / 2) / u, py = -(y - h / 2) / u;
      g.scale.setScalar(R / u / 2.05); g.position.set(px, py, 0); sun.position.set(px + (ltr ? 4 : -4), py + 5, 6); sun.target.position.set(px, py, 0);
    };
    const size = () => { const w = host.clientWidth, h = host.clientHeight; if (!w || !h) return; r.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); place(w, h); if (still) draw(performance.now()); };
    const ease = x => x < .5 ? 4 * x ** 3 : 1 - Math.pow(-2 * x + 2, 3) / 2;
    const draw = now => {
      const s = (now - t0) / 1000, intro = still ? 1 : ease(Math.min(1, s / 3)), b = (s % 10) < 4 ? ease((s % 10) / 4) : 1 - ease(((s % 10) - 4) / 6);
      pose(.12 + intro * (still ? .88 : .78 + .14 * b));
      g.rotation.z = still ? 0 : s * .045; g.rotation.x += ((-.42 + my * .35) - g.rotation.x) * .05; g.rotation.y += ((.32 + mx * .5) - g.rotation.y) * .05;
      if (still) g.rotation.set(-.42, .32, 0);
      r.render(sc, cam);
    };
    const loop = n => { raf = 0; if (!seen || document.hidden || !host.clientWidth) return; draw(n); raf = requestAnimationFrame(loop); };
    const wake = () => { if (!still && !raf) raf = requestAnimationFrame(loop); };
    g.rotation.set(-.42, .32, 0);
    const ro = new ResizeObserver(() => { size(); wake(); }); ro.observe(host); ro.observe(hero.querySelector('.w')); ro.observe(row);
    new MutationObserver(() => requestAnimationFrame(size)).observe(document.documentElement, { attributes: true, attributeFilter: ['dir'] });
    const io = new IntersectionObserver(e => { seen = e[0].isIntersecting; wake(); }); io.observe(host);
    document.addEventListener('visibilitychange', wake);
  }
}
