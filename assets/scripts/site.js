// Ancienne adresse de la version anglaise : /?lang=en mène à /en/
if (new URLSearchParams(location.search).get('lang') === 'en' && document.documentElement.lang === 'fr') {
  location.replace('/en/' + location.hash);
}

// Contact : envoi sans quitter la page. Sans JavaScript, le formulaire part quand même.
const form = document.getElementById('formulaire');
if (form) {
  const etat = document.getElementById('etat');
  const bouton = form.querySelector('button');
  const dire = (cle) => { etat.textContent = etat.dataset[cle]; etat.className = 'entier etat ' + cle; };
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (form.elements.botcheck.checked) return;
    if (!/(^|\.)enzocerejo\.fr$/.test(location.hostname)) return dire('apercu');
    const donnees = Object.fromEntries(new FormData(form));
    donnees.subject = `Portfolio : ${donnees.Objet}, ${donnees.name}`;
    donnees.from_name = `${donnees.name} (portfolio)`;
    bouton.disabled = true;
    dire('envoi');
    try {
      const r = await fetch(form.action, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(donnees),
      });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || j.success === false) throw new Error('refus');
      dire('ok');
      form.reset();
    } catch {
      dire('erreur');
    } finally {
      bouton.disabled = false;
    }
  });
}
