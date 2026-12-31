// Accueil : le nom qui respire, et les données que lisent les IA.
(() => {
  const racine = document.documentElement;
  const doux = matchMedia('(prefers-reduced-motion:reduce)');

  // --- Nom : la largeur de chaque lettre suit le pointeur (axe de largeur de la police Archivo)
  const nom = document.querySelector('.hero h1');
  if (nom && !doux.matches) {
    nom.setAttribute('aria-label', nom.textContent.trim());
    const lettres = [];
    nom.querySelectorAll('span').forEach((mot) => {
      mot.setAttribute('aria-hidden', 'true');
      const texte = mot.textContent;
      mot.textContent = '';
      for (const c of texte) { const l = document.createElement('i'); l.textContent = c; mot.append(l); lettres.push({ l, v: 0.5, x: 0, y: 0 }); }
    });
    const mesurer = () => lettres.forEach((o) => { const r = o.l.getBoundingClientRect(); o.x = r.left + r.width / 2; o.y = r.top + scrollY + r.height / 2; });
    let px = null, py = 0, id = 0, visible = true;
    const pas = (ms) => {
      id = 0;
      const R = innerWidth * 0.2;
      lettres.forEach((o, i) => {
        const but = px === null ? 0.5 + 0.5 * Math.sin(ms / 900 - i * 0.75) : Math.exp(-((px - o.x) ** 2 + (py - o.y) ** 2) / (R * R));
        o.v += (but - o.v) * 0.09;
        o.l.style.fontVariationSettings = `"wdth" ${(68 + o.v * 57).toFixed(1)},"wght" ${(560 + o.v * 340).toFixed(0)}`;
      });
      if (visible && !racine.classList.contains('fige')) id = requestAnimationFrame(pas);
    };
    const lancer = () => { if (!id) id = requestAnimationFrame(pas); };
    if (matchMedia('(hover:hover)').matches) {
      addEventListener('pointermove', (e) => { px = e.clientX; py = e.clientY + scrollY; }, { passive: true });
      racine.addEventListener('pointerleave', () => { px = null; });
    }
    addEventListener('resize', mesurer);
    new IntersectionObserver(([x]) => { visible = x.isIntersecting; if (visible) lancer(); }).observe(nom);
    new MutationObserver(lancer).observe(racine, { attributes: true, attributeFilter: ['class'] });
    document.fonts.ready.then(mesurer);
    lancer();
  }

  // --- Ce qu'une IA lit : extrait des vraies données structurées de cette page
  const bloc = document.querySelector('.lecture');
  const source = document.querySelector('script[type="application/ld+json"]');
  if (bloc && source) {
    const graphe = JSON.parse(source.textContent)['@graph'];
    const trouver = (type) => graphe.find((n) => n['@type'] === type);
    const vue = document.createElement('div');
    vue.className = 'donnees';
    const titre = document.createElement('p');
    titre.textContent = bloc.dataset.titre;
    const pre = document.createElement('pre');
    pre.tabIndex = 0;
    pre.setAttribute('aria-label', bloc.dataset.titre);
    vue.append(titre, pre);
    bloc.append(vue);
    const montrer = (d) => {
      const [type, ...cles] = d.dataset.lit.split(' ');
      const noeud = trouver(type), extrait = { '@type': type };
      cles.forEach((c) => { extrait[c] = noeud[c]; });
      pre.textContent = '';
      pre.scrollTop = 0;
      JSON.stringify(extrait, null, 2).split('\n').forEach((ligne, i) => {
        const s = document.createElement('span');
        s.style.animationDelay = Math.min(i * 22, 900) + 'ms';
        const m = ligne.match(/^(\s*)("[^"]+")(: )(.*)$/);
        if (m) { const k = document.createElement('b'); k.textContent = m[2]; s.append(m[1], k, m[3], m[4] + '\n'); } else s.textContent = ligne + '\n';
        pre.append(s);
      });
    };
    const details = [...bloc.querySelectorAll('details')];
    details.forEach((d) => d.addEventListener('toggle', () => {
      if (!d.open) return;
      details.forEach((o) => { if (o !== d) o.open = false; });
      montrer(d);
    }));
    montrer(details.find((d) => d.open) || details[0]);
  }

  // --- Copier la consigne pour son propre assistant IA
  const copier = document.querySelector('[data-copie]');
  if (copier && navigator.clipboard) {
    const dit = copier.textContent;
    copier.hidden = false;
    copier.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(document.getElementById('consigne').textContent); copier.textContent = copier.dataset.copie; } catch { copier.textContent = copier.dataset.echec; }
      setTimeout(() => { copier.textContent = dit; }, 2500);
    });
  }
})();
