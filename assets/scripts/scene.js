// Scène de l'accueil : un nuage de points en WebGL, sans bibliothèque.
// Le portrait se transforme en une forme par projet, au fil du défilement.
// Purement décoratif : sans JavaScript ou sans WebGL, la page garde la photo et tout son texte.
(() => {
  const monde = document.querySelector('.monde');
  const etapes = monde ? [...monde.querySelectorAll('[data-forme]')] : [];
  if (!etapes.length) return;
  const racine = document.documentElement;
  const doux = matchMedia('(prefers-reduced-motion:reduce)');
  const etroit = matchMedia('(max-width:900px)');
  const N = etroit.matches ? 12000 : 26000;
  const PI2 = Math.PI * 2;

  // --- Hasard reproductible : la même scène à chaque visite
  let graine = 7;
  const h = () => { graine = (graine * 16807) % 2147483647; return graine / 2147483647; };
  const e = (a) => (h() - 0.5) * a;

  // --- Fabrique de formes. Un point = [x, y, z, teinte] ; teinte 0 blanc, 1 orange, 2 blanc traversé d'impulsions
  const boite = (x, y, z, l, ht, p, c = 0, aretes = 0.5) => () => {
    const q = [e(1), e(1), e(1)];
    const f = Math.floor(h() * 3);
    q[f] = h() < 0.5 ? -0.5 : 0.5;
    if (h() < aretes) { const g = (f + 1 + Math.floor(h() * 2)) % 3; q[g] = h() < 0.5 ? -0.5 : 0.5; }
    return [x + q[0] * l, y + q[1] * ht, z + q[2] * p, c];
  };
  // Cylindre couché sur l'axe x
  const disque = (x, r, ep, c = 0, bord = 0.65) => () => {
    const a = h() * PI2, b = h() < bord;
    const d = b ? r : r * Math.sqrt(0.12 + h() * 0.88);
    return [x + (b ? e(ep) : (h() < 0.5 ? -ep / 2 : ep / 2)), Math.cos(a) * d, Math.sin(a) * d, c];
  };
  const trait = (a, b, c = 2, g = 0.02) => () => { const t = h(); return [0, 1, 2].map((i) => a[i] + (b[i] - a[i]) * t + e(g)).concat(c); };
  const sphere = (x, y, z, r, c = 0) => () => { const u = h() * 2 - 1, a = h() * PI2, s = Math.sqrt(1 - u * u) * r; return [x + s * Math.cos(a), y + u * r, z + s * Math.sin(a), c]; };
  const composer = (parts) => {
    const total = parts.reduce((s, p) => s + p[0], 0), T = new Float32Array(N * 4);
    let i = 0;
    parts.forEach(([poids, tirer], k) => {
      const fin = k === parts.length - 1 ? N : Math.min(N, i + Math.round((poids / total) * N));
      for (; i < fin; i++) T.set(tirer(), i * 4);
    });
    return T;
  };

  const formes = {
    nuage: () => composer([[1, () => { const p = sphere(0, 0, 0, 1.6 + h() * 1.6)(); return p; }]]),

    // Créer avec l'IA : une ampoule, le filament est orange
    idee: () => {
      const verre = () => { const u = h(), a = h() * PI2, y = -0.62 + u * 1.55, r = y > 0.12 ? Math.sqrt(Math.max(0, 0.66 - (y - 0.12) ** 2)) : 0.3 + 0.512 * (0.5 - 0.5 * Math.cos((y + 0.62) / 0.74 * Math.PI)); return [Math.cos(a) * r, y + 0.1, Math.sin(a) * r, 0]; };
      const vis = (y) => () => { const a = h() * PI2; return [Math.cos(a) * 0.29, y + a / PI2 * 0.09 + e(0.03), Math.sin(a) * 0.29, 0]; };
      const rayon = (a) => trait([Math.cos(a) * 1.08, 0.22 + Math.sin(a) * 1.08, 0], [Math.cos(a) * 1.3, 0.22 + Math.sin(a) * 1.3, 0], 1, 0.035);
      return composer([[46, verre], ...[-0.62, -0.74, -0.86].map((y) => [7, vis(y)]), [2, sphere(0, -0.96, 0, 0.1)],
        [12, () => { const t = h(); return [(t - 0.5) * 0.62, 0.3 + Math.sin(t * PI2 * 3) * 0.13 + e(0.03), Math.cos(t * PI2 * 3) * 0.1 + e(0.03), 1]; }],
        [2, trait([-0.31, 0.3, 0.1], [-0.1, -0.5, 0], 0)], [2, trait([0.31, 0.3, 0.1], [0.1, -0.5, 0], 0)],
        ...[0.15, 0.75, 1.57, 2.39, 2.99].map((a) => [1.6, rayon(a)])]);
    },

    // FeelEat : un haltère
    feeleat: () => composer([
      [9, disque(0, 0.07, 1.1, 0, 1)],
      ...[-1, 1].flatMap((s) => [[15, disque(s * 0.62, 0.74, 0.17)], [12, disque(s * 0.84, 0.58, 0.15, 0)], [6, disque(s * 0.62, 0.75, 0.05, 1, 1)], [8, disque(s * 1.03, 0.4, 0.13)], [3, disque(s * 1.2, 0.09, 0.2, 0, 0.8)]]),
    ]),

    // Vitrine du Perche : une devanture et son store rayé
    'vitrine-du-perche': () => {
      const store = () => { const t = h(), x = e(2.3), b = Math.floor((x + 1.15) / 0.23), o = b % 2; const z = 0.45 + t * 0.42, bas = t > 0.9 ? h() * 0.13 * Math.sqrt(Math.max(0, 1 - (((x + 1.15) / 0.23 - b) * 2 - 1) ** 2)) : 0; return (o || h() < 0.45) ? [x, 0.78 - t * 0.42 - bas, z, o] : store(); };
      const cadre = (x, y, l, ht) => () => { const v = h() * 2 * (l + ht), s = h() < 0.5 ? -1 : 1; return v < 2 * l ? [x + v / 2 - l / 2, y + s * ht / 2, 0.46, 0] : [x + s * l / 2, y + (v - 2 * l) / 2 - ht / 2, 0.46, 0]; };
      return composer([
        [30, boite(0, -0.08, 0, 2.1, 1.75, 0.9, 0, 0.6)], [40, store], [8, boite(0, 0.95, 0.42, 1.5, 0.24, 0.05, 0, 0.6)],
        [8, cadre(-0.38, -0.38, 1.05, 0.72)], [7, cadre(0.62, -0.45, 0.5, 0.98)], [2, sphere(0.45, -0.46, 0.5, 0.04, 1)],
        [4, trait([-0.38, -0.74, 0.46], [-0.38, -0.02, 0.46], 0)],
      ]);
    },

    // Mini Batak Pro : un pare-feu en briques, quatre zones autour
    'mini-batak-pro': () => {
      const briques = [];
      for (let r = 0; r < 6; r++) for (let c = 0; c < 3; c++) {
        const x = -0.36 + c * 0.36 + (r % 2 ? 0.09 : -0.09);
        briques.push([5, boite(x, -0.5 + r * 0.2, 0, 0.33, 0.165, 0.3, (r * 3 + c) % 7 === 3 ? 1 : 0, 0.72)]);
      }
      const zones = [[-1.12, 0.75, 0.15], [1.12, 0.75, -0.15], [-1.12, -0.75, -0.15], [1.12, -0.75, 0.15]];
      return composer([...briques, ...zones.flatMap((z) => [
        [9, boite(...z, 0.42, 0.42, 0.42, 0, 0.7)],
        [6, trait([z[0] * 0.44, z[1] * 0.45, 0], [z[0] * 0.83, z[1] * 0.83, z[2]], 2, 0.035)],
      ])]);
    },

    // Sully26 : une baie de serveurs
    sully26: () => {
      const u = [];
      for (let k = 0; k < 6; k++) {
        const y = 0.87 - k * 0.35;
        u.push([14, boite(0, y, 0, 1.5, 0.25, 0.9, 0, 0.66)]);
        for (let d = 0; d < 4; d++) u.push([0.9, sphere(-0.62 + d * 0.11, y, 0.47, 0.028, (k + d) % 3 ? 2 : 1)]);
        u.push([2.4, trait([0, y, 0.46], [0.62, y, 0.46], 2, 0.06)]);
      }
      return composer([...u, [16, boite(0, 0, 0, 1.72, 2.3, 1.02, 0, 1)]]);
    },

    // Expérience : un poste de travail, des lignes de commande à l'écran
    poste: () => {
      const lignes = [[-0.72, 0.62], [-0.72, 0.95], [-0.72, 0.42], [-0.58, 0.88], [-0.58, 0.5]];
      return composer([
        [30, boite(0, 0.28, 0, 2, 1.25, 0.12, 0, 0.72)], [9, boite(0, 0.28, 0.07, 1.8, 1.05, 0.01, 0, 1)],
        ...lignes.map(([x, l], k) => [5, trait([x, 0.66 - k * 0.17, 0.09], [x + l, 0.66 - k * 0.17, 0.09], k % 2 ? 2 : 0, 0.045)]),
        [3, boite(0.05, -0.02, 0.09, 0.09, 0.1, 0.02, 1, 0.3)],
        [5, boite(0, -0.48, -0.02, 0.2, 0.3, 0.08)], [6, boite(0, -0.66, 0.02, 0.75, 0.05, 0.4, 0, 0.6)],
        [14, boite(0, -0.86, 0.62, 1.5, 0.05, 0.42, 0, 0.55)], [6, trait([-0.68, -0.83, 0.56], [0.68, -0.83, 0.56], 2, 0.05)], [6, trait([-0.68, -0.83, 0.7], [0.68, -0.83, 0.7], 2, 0.05)],
      ]);
    },

    // Autres travaux : un réseau de nœuds, parcouru d'impulsions
    reseau: () => {
      const n = [];
      for (let k = 0; k < 22; k++) { const y = 1 - (k + 0.5) / 11, r = Math.sqrt(1 - y * y), a = k * 2.39996; n.push([Math.cos(a) * r * 1.1, y * 1.1, Math.sin(a) * r * 1.1]); }
      const liens = [];
      n.forEach((p, i) => n.forEach((q, j) => { if (j > i && Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]) < 0.95) liens.push([2, trait(p, q, 2, 0.012)]); }));
      return composer([...liens, ...n.map((p, i) => [3, sphere(...p, i % 4 ? 0.075 : 0.12, i % 4 ? 0 : 1)])]);
    },
  };

  // Portrait : la photo est tramée comme à l'imprimerie, chaque point de trame est un petit carré, comme un pixel.
  // La taille du point (teinte négative) porte la lumière du visage.
  const portrait = (img) => {
    const G = Math.round(Math.sqrt(N / 0.52)), t = document.createElement('canvas');
    t.width = t.height = G;
    const x = t.getContext('2d', { willReadFrequently: true });
    x.drawImage(img, 0, 0, G, G);
    const d = x.getImageData(0, 0, G, G).data;       // refusé si la page est ouverte depuis le disque
    const fond = new Uint8Array(G * G), pile = [];
    const clair = (i) => Math.min(d[i * 4], d[i * 4 + 1], d[i * 4 + 2]) > 236;
    for (let i = 0; i < G; i++) pile.push(i, i * G, i * G + G - 1);
    while (pile.length) {                             // fond blanc, retiré depuis les bords
      const i = pile.pop();
      if (i < 0 || i >= G * G || fond[i] || !clair(i)) continue;
      fond[i] = 1;
      if (i % G) pile.push(i - 1);
      if (i % G < G - 1) pile.push(i + 1);
      pile.push(i - G, i + G);
    }
    const lum = Float32Array.from({ length: G * G }, (_, i) => (d[i * 4] * 0.3 + d[i * 4 + 1] * 0.59 + d[i * 4 + 2] * 0.11) / 255);
    const R = Math.round(G / 18), pts = [];
    for (let y = 0; y < G; y++) for (let c = 0; c < G; c++) {
      const i = y * G + c;
      if (fond[i]) continue;
      let som = 0, nb = 0;                            // contraste local : yeux, nez et bouche ressortent
      for (let v = -R; v <= R; v += 2) for (let u = -R; u <= R; u += 2) { const Y = y + v, X = c + u; if (Y >= 0 && Y < G && X >= 0 && X < G && !fond[Y * G + X]) { som += lum[Y * G + X]; nb++; } }
      const l = Math.min(1, Math.max(0, (lum[i] + 0.55 * (lum[i] - som / nb) - 0.1) / 0.68));
      pts.push([c, y, 0.2 + 0.95 * Math.pow(l, 1.25)]);
    }
    for (let i = pts.length - 1; i > 0; i--) { const j = Math.floor(h() * (i + 1)); [pts[i], pts[j]] = [pts[j], pts[i]]; }
    const T = new Float32Array(N * 4);
    for (let i = 0; i < N; i++) {
      const [c, y, l] = pts[i % pts.length], X = (c / G - 0.5) * 2.7, Y = (0.5 - y / G) * 2.7, r = Math.min(1, Math.hypot(X * 0.95, (Y - 0.2) * 0.75));
      T.set([X, Y, Math.sqrt(1 - r * r) * 0.5 - 0.25, i < pts.length ? -l : -0.01], i * 4);
    }
    return T;
  };

  const VS = `
attribute vec4 a,b;attribute vec4 r;
uniform float m,t,vif,px,echelle,entree;uniform vec2 dec,ecran,souris;uniform vec2 rot;
varying float c;varying float o;
mat2 R(float x){float s=sin(x),k=cos(x);return mat2(k,-s,s,k);}
void main(){
  float d=r.x*.45,q=smoothstep(d,d+.55,m),f=sin(q*3.14159)*vif;
  float za=a.w<0.?-a.w*1.35:.75+r.z*.55,zb=.75+r.z*.55,plat=a.w<0.?1.-q:0.;
  vec3 p=mix(a.xyz,b.xyz,q);
  vec3 v=normalize(r.yzw-.5+.001);
  p+=v*f*(.35+r.x*.9);
  p.xz=R(f*(1.2+r.y*1.6))*p.xz;
  p+=vif*mix(.012,.0012,plat)*sin(t*1.3+r.yzw*40.);
  p+=v*(1.-entree)*(1.5+r.x*3.);
  p.yz=R(rot.y)*p.yz;p.xz=R(rot.x)*p.xz;
  float w=4.6/(4.6-p.z);
  vec2 s=p.xy*w*echelle/ecran+dec;
  vec2 g=(s-souris)*ecran;float l=length(g);
  s+=vif*normalize(g+.0001)*exp(-l*l*22.)*.11/ecran;
  gl_Position=vec4(s,0.,1.);
  float k=mix(max(a.w,0.),max(b.w,0.),q);
  float pu=pow(.5+.5*sin(length(p)*9.+(p.x+p.y)*3.-t*3.2),6.);
  c=k>1.5?pu:(k>.5?1.:0.);if(q>.02&&q<.98)c=max(c,f*step(.86,r.w));
  o=mix(.42+.58*smoothstep(-1.,.7,p.z),1.,plat)*mix(1.,.72,f)*entree;
  gl_PointSize=px*w*(mix(za,zb,q)+c*.5);
}`;
  const FS = `
precision mediump float;varying float c;varying float o;
void main(){vec2 d=abs(gl_PointCoord-.5);float x=smoothstep(.5,.34,max(d.x,d.y)*1.12)*o;gl_FragColor=vec4(mix(vec3(1.),vec3(1.,.47,.28),c)*x,x);}`;

  const demarrer = (img) => {
    const toile = document.createElement('canvas');
    toile.className = 'scene';
    toile.setAttribute('aria-hidden', 'true');
    const gl = toile.getContext('webgl', { alpha: true, antialias: false, premultipliedAlpha: true, powerPreference: 'low-power' });
    if (!gl) return;
    let points;
    try { points = portrait(img); } catch { points = formes.nuage(); }

    const compiler = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; };
    const prog = gl.createProgram();
    gl.attachShader(prog, compiler(gl.VERTEX_SHADER, VS));
    gl.attachShader(prog, compiler(gl.FRAGMENT_SHADER, FS));
    gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return;
    gl.useProgram(prog);
    const U = {};
    for (const n of ['m', 't', 'vif', 'px', 'echelle', 'entree', 'dec', 'ecran', 'souris', 'rot']) U[n] = gl.getUniformLocation(prog, n);
    const A = ['a', 'b', 'r'].map((n) => { const l = gl.getAttribLocation(prog, n); gl.enableVertexAttribArray(l); return l; });
    const tampon = (T) => { const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, T, gl.STATIC_DRAW); return b; };
    const relier = (l, b) => { gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.vertexAttribPointer(l, 4, gl.FLOAT, false, 0, 0); };
    const T = etapes.map((s) => tampon(s.dataset.forme === 'portrait' ? points : formes[s.dataset.forme]()));
    relier(A[2], tampon(Float32Array.from({ length: N * 4 }, h)));
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    monde.prepend(toile);
    racine.classList.add('avec-scene');

    // --- Mesures : relues au redimensionnement, jamais pendant le dessin
    let L, H, hauts = [], dpr;
    const mesurer = () => {
      dpr = Math.min(devicePixelRatio || 1, 2);
      L = toile.clientWidth; H = toile.clientHeight;
      toile.width = Math.round(L * dpr); toile.height = Math.round(H * dpr);
      gl.viewport(0, 0, toile.width, toile.height);
      hauts = etapes.map((s) => s.getBoundingClientRect().top + scrollY);
      demander();
    };
    let pause = doux.matches, image = 0, visible = true, avant = 0, temps = 0, entree = pause ? 1 : 0;
    const souris = { x: 9, y: 9 }, inclin = { x: 0, y: 0 };
    const lisse = (x, a, b) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };

    const dessiner = (ms) => {
      image = 0;
      const dt = Math.min(50, ms - avant || 16) / 1000;
      avant = ms;
      if (!pause) { temps += dt; entree = Math.min(1, entree + dt / 1.9); }
      const y = scrollY;
      let i = 0;
      while (i < hauts.length - 2 && y >= hauts[i + 1]) i++;
      let m = lisse((y - hauts[i]) / (hauts[i + 1] - hauts[i]), 0.22, 0.86);
      if (pause) m = m < 0.5 ? 0 : 1;
      const cote = (k) => (etroit.matches ? 0 : etapes[k].dataset.cote === 'gauche' ? -1 : 1);
      const tourne = (k) => (etapes[k].dataset.forme === 'portrait' ? 0 : -0.42 * (cote(k) || 1));
      const k = Math.sin(m * Math.PI / 2) ** 2;
      const dec = (cote(i) * (1 - k) + cote(i + 1) * k) * Math.min(0.5, 0.36 + L / 9000);
      const port = etapes[i].dataset.forme === 'portrait' ? 1 - k : 0;
      inclin.x += ((souris.x < 2 ? souris.x : 0) - inclin.x) * 0.05;
      inclin.y += ((souris.y < 2 ? souris.y : 0) - inclin.y) * 0.05;
      const ox = tourne(i) * (1 - k) + tourne(i + 1) * k;
      const taille = etroit.matches ? Math.min(L * 0.33, H * 0.128) * (1 - port) + Math.min(L * 0.3, H * 0.178) * port : Math.min(L * 0.175, H * 0.31) * (1 + port * 0.25);
      gl.uniform1f(U.m, m);
      gl.uniform1f(U.t, temps);
      gl.uniform1f(U.vif, pause ? 0 : 1);
      gl.uniform1f(U.px, (etroit.matches ? 1.75 : Math.max(1.8, taille / 118)) * (1 + port * 0.16) * dpr);
      gl.uniform1f(U.entree, 1 - Math.pow(1 - entree, 3));
      gl.uniform1f(U.echelle, taille * 2 / H);
      gl.uniform2f(U.ecran, L / H, 1);
      gl.uniform2f(U.dec, dec, etroit.matches ? 0.49 + port * (y / H * 2 + 0.135) : port * 0.02 - 0.03);
      gl.uniform2f(U.souris, souris.x, souris.y);
      gl.uniform2f(U.rot, ox + Math.sin(temps * 0.55) * (0.34 - port * 0.16) + inclin.x * 0.28, 0.2 * (1 - port) - inclin.y * 0.16);
      relier(A[0], T[i]); relier(A[1], T[i + 1]);
      gl.clear(gl.COLOR_BUFFER_BIT);
      gl.drawArrays(gl.POINTS, 0, N);
      if (!pause) demander();
    };
    const demander = () => { if (!image && visible) image = requestAnimationFrame(dessiner); };

    new IntersectionObserver(([x]) => { visible = x.isIntersecting; bouton.hidden = !visible; demander(); }).observe(monde);
    new ResizeObserver(mesurer).observe(monde);
    addEventListener('resize', mesurer);
    addEventListener('scroll', demander, { passive: true });
    if (matchMedia('(hover:hover)').matches) {
      addEventListener('pointermove', (ev) => { souris.x = ev.clientX / L * 2 - 1; souris.y = 1 - (ev.clientY - toile.getBoundingClientRect().top) / H * 2; }, { passive: true });
      racine.addEventListener('pointerleave', () => { souris.x = souris.y = 9; });
    }
    toile.addEventListener('webglcontextlost', () => { racine.classList.remove('avec-scene'); toile.remove(); bouton.remove(); });

    // --- Pause : rien n'est enregistré, le choix vaut pour la visite de la page
    const bouton = document.createElement('button');
    bouton.type = 'button';
    bouton.className = 'pause';
    const dire = () => { bouton.textContent = pause ? monde.dataset.reprendre : monde.dataset.pause; bouton.setAttribute('aria-label', bouton.textContent + monde.dataset.objet); racine.classList.toggle('fige', pause); };
    const regler = (p) => { pause = p; entree = 1; dire(); demander(); };
    bouton.addEventListener('click', () => regler(!pause));
    doux.addEventListener('change', () => regler(doux.matches));
    monde.append(bouton);
    dire();
    mesurer();
  };

  const img = document.querySelector('.portrait');
  if (img.complete && img.naturalWidth) demarrer(img);
  else img.addEventListener('load', () => demarrer(img), { once: true });
})();
