// Prépare l'état d'un écran de l'appli pour une capture du deck (voir rendus.py) : ?etat=panier ou ?etat=livraison.
(function(){
  const etat = new URLSearchParams(location.search).get('etat');
  const btn = (nom) => [...document.querySelectorAll('button')].find(b => (b.getAttribute('aria-label')||'').includes(nom));
  const parTexte = (t) => [...document.querySelectorAll('button')].find(b => b.textContent.trim() === t);
  const champ = (l) => { const lab = [...document.querySelectorAll('label')].find(x => x.textContent.trim() === l); return document.getElementById(lab.htmlFor); };
  const saisir = (l, v) => { const c = champ(l); c.value = v; c.dispatchEvent(new Event('input', {bubbles:true})); c.dispatchEvent(new Event('change', {bubbles:true})); };
  setTimeout(() => {
    if (etat === 'panier' || etat === 'livraison') { btn('Marteau').click(); btn('Mètre ruban').click(); }
    if (etat === 'livraison') {
      parTexte('Commander').click();
      setTimeout(() => {
        saisir('Nom', 'Camille Martin'); saisir('Adresse', '12 rue des Lilas'); saisir('Code postal', '69003');
        const c = champ("J'accepte les conditions de vente"); c.click();
      }, 100);
    }
  }, 100);
})();
