// גוף תלת־ממדי: גרירה מסובבת, לחיצה על נקודה מקרבת אליה
const BodyView = (() => {
  const DIR = { LI4: [1, .25, .45], PC6: [-.6, -.25, -.95], HT7: [-.6, -.25, -.95], ST36: [.35, .1, 1], SP6: [-.75, .15, .6], BL57: [.15, .05, -1], LR3: [.1, .8, .8], KI1: [.15, -1, .35], YT: [0, .05, 1], TY: [.85, .1, .75], LI20: [.2, 0, 1], GB20: [.15, .05, -1], GB21: [.25, .75, -.9] };
  const ZOOM = { ST36: 5, BL57: 6, GB21: 6, SP6: 4.6 };
  let data = null;
  const need = () => data ??= new Promise((ok, no) => { if (typeof BODY3D !== 'undefined') return ok(); const s = document.createElement('script'); s.src = 'body3d.js'; s.onload = () => ok(); s.onerror = no; document.head.append(s); });
  const mount = async (host, onPick) => {
    const T = window.THREE; if (!T) throw 0; await need(); if (!host.isConnected) return null;
    const still = matchMedia('(prefers-reduced-motion:reduce)').matches;
    const r = new T.WebGLRenderer({ alpha: true, antialias: true }); r.setPixelRatio(Math.min(devicePixelRatio, 2)); r.outputEncoding = T.sRGBEncoding; host.prepend(r.domElement);
    const sc = new T.Scene(), cam = new T.PerspectiveCamera(28, 1, .3, 120);
    sc.add(new T.HemisphereLight(0xfff4e4, 0x6f7f72, .52)); const k = new T.DirectionalLight(0xffe6cc, .72), f = new T.DirectionalLight(0xbfe0d6, .16), m = new T.DirectionalLight(0xfff0dc, .42); cam.add(k, f); k.position.set(-6, 7, 6); f.position.set(8, 0, 4); m.position.set(3, 6, -9); sc.add(cam, m);
    cam.add(k.target, f.target); k.target.position.set(0, 0, -20); f.target.position.set(0, 0, -20);
    const dec = (s, A) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new A(u.buffer); };
    const mk = (d, mat, col) => { const g = new T.BufferGeometry(), q = dec(d.p, Int16Array), a = new Float32Array(q.length); for (let i = 0; i < q.length; i++) a[i] = q[i] / BODY3D.q; g.setAttribute('position', new T.BufferAttribute(a, 3)); g.setIndex(new T.BufferAttribute(dec(d.i, Uint16Array), 1)); if (col) g.setAttribute('color', new T.BufferAttribute(col, 3)); g.computeVertexNormals(); const o = new T.Mesh(g, mat); sc.add(o); return o; };
    const red = dec(BODY3D.body.r, Uint8Array), col = new Float32Array(red.length * 3), A = new T.Color('#c48f70').convertSRGBToLinear(), B = new T.Color('#ad5f4c').convertSRGBToLinear(), c = new T.Color();
    for (let i = 0; i < red.length; i++) { c.copy(A).lerp(B, Math.min(1, red[i] / 255 * 1.1)); col.set([c.r, c.g, c.b], i * 3); }
    const body = mk(BODY3D.body, new T.MeshStandardMaterial({ vertexColors: true, roughness: .58 }), col);
    mk(BODY3D.short, new T.MeshStandardMaterial({ color: new T.Color('#28614f').convertSRGBToLinear(), roughness: .9, side: T.DoubleSide })); mk(BODY3D.hair, new T.MeshStandardMaterial({ color: new T.Color('#2a1d16').convertSRGBToLinear(), roughness: .85, side: T.DoubleSide }));
    const RED = new T.Color('#c42a1c').convertSRGBToLinear(), pins = [], P = BODY3D.pts, one = new Set(['YT']);
    const add = (id, p, s) => { const g = new T.Group(), x = new T.Mesh(new T.SphereGeometry(.085, 16, 12), new T.MeshBasicMaterial({ color: 0xffffff, depthTest: true })), h = new T.Mesh(new T.SphereGeometry(.15, 16, 12), new T.MeshBasicMaterial({ color: RED, transparent: true, opacity: .75, depthWrite: false })), hit = new T.Mesh(new T.SphereGeometry(.34, 8, 6), new T.MeshBasicMaterial({ visible: false })); x.renderOrder = 2; const y = new T.Mesh(new T.SphereGeometry(.14, 20, 14), new T.MeshBasicMaterial({ color: RED })); y.scale.setScalar(.95); x.scale.setScalar(.6); g.add(h, y, x, hit); x.renderOrder = 3; x.material.depthTest = false; x.visible = false; g.position.set(p[0] * s, p[1], p[2]); sc.add(g); pins.push({ id, g, h, x, y, hit, s: Math.sign(g.position.x) || 1 }); };
    for (const [n, p] of Object.entries(P)) { const id = n.replace(/^(TY|LI20|GB20|GB21)2$/, '$1'), pair = P[id + '2']; for (const s of (one.has(id) || pair) ? [1] : [1, -1]) add(id, p, s); }
    for (const [id, o] of Object.entries(PTS3)) for (const p of o.p) for (const s of o.o ? [1] : [1, -1]) add(id, p, s);
    let v = { yaw: .35, pit: .03, d: 40, t: new T.Vector3(0, .5, 0) }, go = null, sel = null, cur = null, seen = true, raf = 0, drag = null, idle = 0;
    const place = () => { const cp = Math.cos(v.pit); cam.position.set(v.t.x + Math.sin(v.yaw) * cp * v.d, v.t.y + Math.sin(v.pit) * v.d, v.t.z + Math.cos(v.yaw) * cp * v.d); cam.lookAt(v.t); };
    const fly = (to) => { let dy = (to.yaw - v.yaw) % (2 * Math.PI); if (dy > Math.PI) dy -= 2 * Math.PI; if (dy < -Math.PI) dy += 2 * Math.PI; go = { a: { ...v, t: v.t.clone() }, b: { ...to, yaw: v.yaw + dy }, s: performance.now(), n: still ? 1 : 1100 }; wake(); };
    const select = (id, side = 1) => { sel = id; if (!id) { fly({ yaw: .35, pit: .03, d: fit(), t: new T.Vector3(0, .5, 0) }); return; } const p = cur = pins.find(q => q.id === id && q.s === side) || pins.find(q => q.id === id), d = DIR[id] || PTS3[id].d, sx = p.s; fly({ yaw: Math.atan2(d[0] * sx, d[2]), pit: Math.asin(d[1] / Math.hypot(...d)), d: (ZOOM[id] || 4) * 1.9, t: p.g.position.clone() }); };
    const fit = () => 38 * Math.max(1, .74 / cam.aspect);
    const size = () => { const w = host.clientWidth, h = host.clientHeight; if (!w) return; r.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); if (!sel && !go) v.d = fit(); wake(); };
    const loop = n => { raf = 0; if (!host.isConnected) { r.dispose(); ro.disconnect(); io.disconnect(); return; } if (!seen || document.hidden) return;
      if (go) { const x = Math.min(1, (n - go.s) / go.n), e = x < .5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2; v.yaw = go.a.yaw + (go.b.yaw - go.a.yaw) * e; v.pit = go.a.pit + (go.b.pit - go.a.pit) * e; v.d = go.a.d + (go.b.d - go.a.d) * e; v.t.lerpVectors(go.a.t, go.b.t, e); if (x >= 1) go = null; }
      else if (!sel && !drag && !still && n - idle > 4000) v.yaw += .0022;
      place(); const w = still ? 0 : (n % 1600) / 1600;
      for (const p of pins) { const on = p.id === sel, b = (sel ? (on ? .95 : .42) : .78) * Math.min(1.25, v.d / 26 + .28); p.y.scale.setScalar(b); p.x.visible = on && p === cur && !go; p.x.scale.setScalar(b * .62); p.h.scale.setScalar(b * (1 + w * (on ? 1.7 : 1))); p.h.material.opacity = .6 * (1 - w); }
      r.render(sc, cam); if (!still || go || drag) raf = requestAnimationFrame(loop); };
    const wake = () => { if (!raf) raf = requestAnimationFrame(loop); };
    const E = r.domElement; E.style.touchAction = 'pan-y';
    E.onpointerdown = e => { drag = { x: e.clientX, y: e.clientY, m: 0 }; go = null; E.setPointerCapture(e.pointerId); wake(); };
    E.onpointermove = e => { if (!drag) return; const dx = e.clientX - drag.x, dy = e.clientY - drag.y; drag.m += Math.abs(dx) + Math.abs(dy); drag.x = e.clientX; drag.y = e.clientY; v.yaw -= dx * .009; if (e.pointerType === 'mouse') v.pit = Math.max(-1.3, Math.min(1.3, v.pit + dy * .006)); idle = performance.now(); wake(); };
    E.onpointercancel = () => { drag = null; };
    E.onpointerup = e => { const t = drag && drag.m < 8; drag = null; if (!t) return; const b = E.getBoundingClientRect(), ray = new T.Raycaster(); ray.setFromCamera({ x: (e.clientX - b.left) / b.width * 2 - 1, y: 1 - (e.clientY - b.top) / b.height * 2 }, cam); const wall = ray.intersectObject(body)[0]?.distance ?? 1e9, h = pins.map(p => [p, ray.intersectObject(p.hit)[0]?.distance]).filter(q => q[1] && q[1] < wall + .4).sort((a, b) => a[1] - b[1])[0]; if (h) { select(h[0].id, h[0].s); onPick(h[0].id); } };
    const ro = new ResizeObserver(size), io = new IntersectionObserver(e => { seen = e[0].isIntersecting; wake(); }); ro.observe(host); io.observe(host); document.addEventListener('visibilitychange', wake);
    size(); v.d = fit(); place(); wake();
    return { select, zoom: q => { go = null; v.d = Math.max(4, Math.min(60, v.d * q)); wake(); }, turn: a => fly({ ...v, yaw: v.yaw + a, t: v.t.clone() }) };
  };
  return { mount };
})();
