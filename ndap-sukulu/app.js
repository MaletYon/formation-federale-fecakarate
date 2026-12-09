/* NDAP SUKULU FC 1.0 : moteur standard des formations continues à parcours strict.
   Données : donnees.js (unités, parcours), quiz.js (banques sans réponses en clair, empreintes salées),
   langues.js (chaînes FR et EN). Progression et profil dans le stockage local du navigateur. */
(function () {
  'use strict';
  var D = window.NS_DONNEES, Q = window.NS_QUIZ || {}, L = window.NS_LANGUES, CAS = window.NS_CAS || {};
  var CLE = 'ns_fc_' + D.formation, SEUIL = 0.7, ANNEE = new Date().getFullYear();
  var TRONC = ['L1', 'L2', 'L3', 'L4', 'L5', 'L6', 'L7', 'L8'];
  var etat = charger();
  var lg = etat.langue || 'fr';
  var vue = document.getElementById('vue');

  function charger() {
    try { return JSON.parse(localStorage.getItem(CLE)) || { profil: null, prog: {} }; }
    catch (e) { return { profil: null, prog: {} }; }
  }
  function sauver() { try { localStorage.setItem(CLE, JSON.stringify(etat)); } catch (e) {} }
  function t(k) { return (L[lg] && L[lg][k]) || L.fr[k] || k; }
  function el(tag, attrs, enfants) {
    var e = document.createElement(tag);
    for (var a in (attrs || {})) {
      if (a === 'texte') e.textContent = attrs[a];
      else if (a === 'html') e.innerHTML = attrs[a];
      else if (a.slice(0, 2) === 'on') e.addEventListener(a.slice(2), attrs[a]);
      else e.setAttribute(a, attrs[a]);
    }
    (enfants || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return e;
  }

  /* ---------- SHA-256 (sans WebCrypto, pour fonctionner aussi hors ligne en file://) ---------- */
  function sha256(m) {
    function r(x, n) { return (x >>> n) | (x << (32 - n)); }
    var K = [], H = [], i, j, p = 2, c = 0;
    function premier(n) { for (var d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; }
    while (c < 64) { if (premier(p)) { if (c < 8) H[c] = (Math.pow(p, 1 / 2) * 4294967296) | 0; K[c++] = (Math.pow(p, 1 / 3) * 4294967296) | 0; } p++; }
    var b = unescape(encodeURIComponent(m)), w = [], l = b.length * 8;
    for (i = 0; i < b.length; i++) w[i >> 2] |= b.charCodeAt(i) << ((3 - i % 4) * 8);
    w[l >> 5] |= 0x80 << (24 - l % 32); w[((l + 64 >> 9) << 4) + 15] = l;
    for (j = 0; j < w.length; j += 16) {
      var a = H.slice(0), W = [];
      for (i = 0; i < 64; i++) {
        if (i < 16) W[i] = w[j + i] | 0;
        else W[i] = (r(W[i - 2], 17) ^ r(W[i - 2], 19) ^ (W[i - 2] >>> 10)) + W[i - 7] + (r(W[i - 15], 7) ^ r(W[i - 15], 18) ^ (W[i - 15] >>> 3)) + W[i - 16] | 0;
        var t1 = a[7] + (r(a[4], 6) ^ r(a[4], 11) ^ r(a[4], 25)) + ((a[4] & a[5]) ^ (~a[4] & a[6])) + K[i] + W[i] | 0;
        var t2 = (r(a[0], 2) ^ r(a[0], 13) ^ r(a[0], 22)) + ((a[0] & a[1]) ^ (a[0] & a[2]) ^ (a[1] & a[2])) | 0;
        a = [t1 + t2 | 0].concat(a); a[4] = a[4] + t1 | 0; a.pop();
      }
      for (i = 0; i < 8; i++) H[i] = H[i] + a[i] | 0;
    }
    var h = ''; for (i = 0; i < 8; i++) h += ('00000000' + (H[i] >>> 0).toString(16)).slice(-8);
    return h;
  }
  function norm(s) { return String(s).trim().toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/\s+/g, ' '); }
  function juste(q, rep) { return q.h.indexOf(sha256(q.s + '|' + q.id + '|' + norm(rep))) >= 0; }

  /* ---------- Profil, tranche d'âge et parcours ---------- */
  function tranche() {
    var p = etat.profil; if (!p || !p.naissance) return '+21';
    var n = new Date(p.naissance), d = new Date(), age = d.getFullYear() - n.getFullYear();
    if (d.getMonth() < n.getMonth() || (d.getMonth() === n.getMonth() && d.getDate() < n.getDate())) age--;
    return age < 15 ? '-15' : age < 18 ? '15-18' : age < 21 ? '18-21' : '+21';
  }
  var REMPLACE = { '20c': 'R1', '18c': 'R2', '19c': 'R3' };
  function ordre() {
    var o = TRONC.slice(), coms = (etat.profil && etat.profil.commissions) || [], C = D.commissions || {};
    ((etat.profil && etat.profil.fonctions) || []).forEach(function (i) {
      (D.parcours[i] ? D.parcours[i].ordre : []).forEach(function (c) {
        /* module du domaine : celui de chaque commission choisie dans le profil (décision du CA) */
        var liste = c === 'D' ? coms.map(function (k) { return C[k] && C[k].module; }).filter(Boolean) : [c];
        liste.forEach(function (x) { if (o.indexOf(x) < 0) o.push(x); });
      });
    });
    Object.keys(REMPLACE).forEach(function (n) { var r = o.indexOf(REMPLACE[n]); if (o.indexOf(n) >= 0 && r >= 0) o.splice(r, 1); });
    return o.filter(function (c) { return D.unites[c]; });
  }
  function aCommission() {
    return ((etat.profil && etat.profil.fonctions) || []).some(function (i) { return D.parcours[i] && D.parcours[i].ordre.indexOf('D') >= 0; });
  }
  function valide(code) {
    var v = etat.prog[code]; if (!v) return false;
    return TRONC.indexOf(code) < 0 || v.annee === ANNEE;
  }
  function statuts() {
    var o = ordre(), res = {}, ouvert = true;
    o.forEach(function (c) {
      if (valide(c)) res[c] = 'validee';
      else if (ouvert) { res[c] = 'ouverte'; ouvert = false; }
      else res[c] = 'verrouillee';
    });
    return res;
  }
  function valider(code, score) {
    etat.prog[code] = { date: new Date().toISOString().slice(0, 10), annee: ANNEE, score: score };
    sauver();
  }
  function titreU(c) { var u = D.unites[c]; return (u[lg] && u[lg].titre) || c; }

  /* ---------- Vues ---------- */
  function nav(v) {
    ['parcours', 'profil', 'attestation', 'sauvegarde'].forEach(function (n) {
      var b = document.getElementById('n-' + n); b.textContent = t(n); b.className = n === v ? 'actif' : '';
    });
    document.getElementById('h-titre').textContent = t('titre');
    document.getElementById('h-sous').textContent = t('sous_titre');
    document.getElementById('langue').textContent = lg === 'fr' ? 'EN' : 'FR';
    document.getElementById('pied').textContent = t('version') + ' · ' + t('note_v1');
    document.documentElement.lang = lg;
  }
  function vider() { vue.innerHTML = ''; window.scrollTo(0, 0); }

  function vueProfil() {
    nav('profil'); vider();
    var p = etat.profil || { nom: '', naissance: '', identifiant: '', fonctions: [] };
    var f = el('form', { 'class': 'profil' });
    f.appendChild(el('h1', { texte: t('profil') }));
    f.appendChild(el('label', {}, [t('nom'), el('input', { type: 'text', name: 'nom', value: p.nom || '' })]));
    f.appendChild(el('label', {}, [t('naissance'), el('input', { type: 'date', name: 'naissance', value: p.naissance || '', required: 'required' })]));
    f.appendChild(el('label', {}, [t('identifiant'), el('input', { type: 'text', name: 'identifiant', value: p.identifiant || '' })]));
    f.appendChild(el('h2', { texte: t('fonctions') }));
    f.appendChild(el('p', { texte: t('aucune_fonction') }));
    var groupes = {};
    D.parcours.forEach(function (pc, i) {
      var g = pc.niveau[lg];
      if (!groupes[g]) { groupes[g] = el('fieldset', {}, [el('legend', { texte: g })]); f.appendChild(groupes[g]); }
      var cb = el('input', { type: 'checkbox', name: 'f', value: String(i) });
      if ((p.fonctions || []).indexOf(i) >= 0) cb.checked = true;
      groupes[g].appendChild(el('label', {}, [cb, ' ' + pc.fonction[lg] + (pc.ca && !pc.adopte ? ' (' + t('propose_ca') + ')' : '')]));
    });
    if (D.commissions) {
      var fc = el('fieldset', {}, [el('legend', { texte: t('commissions') })]);
      fc.appendChild(el('p', { texte: t('commissions_aide') }));
      Object.keys(D.commissions).forEach(function (k) {
        var cb = el('input', { type: 'checkbox', name: 'c', value: k });
        if ((p.commissions || []).indexOf(k) >= 0) cb.checked = true;
        fc.appendChild(el('label', {}, [cb, ' ' + D.commissions[k][lg]]));
      });
      f.appendChild(fc);
    }
    f.appendChild(el('button', { 'class': 'bouton plein', type: 'submit', texte: t('enregistrer') }));
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var fs = [].slice.call(f.querySelectorAll('input[name=f]:checked')).map(function (x) { return +x.value; });
      var cs = [].slice.call(f.querySelectorAll('input[name=c]:checked')).map(function (x) { return x.value; });
      etat.profil = { nom: f.nom.value.trim(), naissance: f.naissance.value, identifiant: f.identifiant.value.trim(), fonctions: fs, commissions: cs };
      sauver(); vueParcours();
    });
    vue.appendChild(f);
  }

  function vueParcours() {
    if (!etat.profil) return vueProfil();
    nav('parcours'); vider();
    var tr = tranche(), noms = { '-15': 't_m15', '15-18': 't_15', '18-21': 't_18', '+21': 't_21' };
    vue.appendChild(el('h1', { texte: t('parcours') + ' · ' + t('saison') + ' ' + ANNEE }));
    vue.appendChild(el('p', { texte: (etat.profil.nom || '') + ' · ' + t('tranche') + ' : ' + t(noms[tr]) }));
    vue.appendChild(el('p', { 'class': 'regle', texte: t('regle') }));
    if (aCommission() && !((etat.profil.commissions || []).length)) vue.appendChild(el('p', { 'class': 'message info', texte: t('commission_manquante') }));
    var st = statuts(), ol = el('ol', { 'class': 'parcours' }), fini = true;
    ordre().forEach(function (c) {
      var s = st[c], u = D.unites[c];
      if (s !== 'validee') fini = false;
      var lib = s === 'verrouillee' ? t('verrouillee') : s === 'ouverte' ? (etat.prog[c] ? t('a_reprendre') : t('ouverte')) : t('validee');
      var li = el('li', { 'class': s }, [el('span', { 'class': 'pastille', texte: /^\d/.test(c) ? 'M' + c : c }),
        el('span', { texte: titreU(c) + ' (' + u.duree + ' ' + t('minutes') + ')' }), el('span', { 'class': 'etat', texte: lib })]);
      if (s !== 'verrouillee') li.addEventListener('click', function () { ouvrir(c); });
      ol.appendChild(li);
    });
    vue.appendChild(ol);
    if (fini) vue.appendChild(el('p', { 'class': 'message ok', texte: t('termine') }));
  }

  function ouvrir(c) { if (statuts()[c] === 'verrouillee') return vueParcours(); D.unites[c].type === 'module' ? vueModule(c) : vueCapsule(c); }

  function blocVideo(u) {
    if (!u[lg].video) return null;
    return el('details', {}, [el('summary', { texte: t('video') }), el('p', { texte: t('video_bientot') }), el('div', { 'class': 'contenu', html: u[lg].video })]);
  }

  function boutonLu(secondes, faire) {
    var b = el('button', { 'class': 'bouton plein', disabled: 'disabled', texte: t('lu') });
    var info = el('p', { 'class': 'message info', texte: t('lu_attente') });
    setTimeout(function () { b.removeAttribute('disabled'); info.remove(); }, secondes * 1000);
    b.addEventListener('click', faire);
    return el('div', {}, [info, b]);
  }

  function banque(c) {
    var b = Q[c] || Q[/^\d/.test(c) ? 'M' + ('0' + parseInt(c, 10)).slice(-2) : c];
    return b && b[lg] ? b[lg] : null;
  }
  function tirer(liste, n) {
    var a = liste.slice(), r = [];
    while (a.length && r.length < n) r.push(a.splice(Math.floor(Math.random() * a.length), 1)[0]);
    return r;
  }

  function quiz(zone, c, b, nombre, fin) {
    zone.innerHTML = '';
    var tr = tranche(), qs;
    if (b[tr] && b[tr].length) qs = tirer(b.toutes || [], nombre - Math.round(nombre / 5)).concat(tirer(b[tr], Math.round(nombre / 5)));
    else qs = tirer(b.toutes || [], nombre);
    var f = el('form');
    qs.forEach(function (q, i) {
      var d = el('div', { 'class': 'question' }, [el('p', {}, [el('strong', { texte: (i + 1) + '. ' }), q.q])]);
      if (q.k === 'Q') q.o.forEach(function (o, j) { d.appendChild(el('label', {}, [el('input', { type: 'radio', name: q.id, value: 'abcd'[j] }), ' ' + o])); });
      else if (q.k === 'V') [['vrai', t('vrai')], ['faux', t('faux')]].forEach(function (v) { d.appendChild(el('label', {}, [el('input', { type: 'radio', name: q.id, value: v[0] }), ' ' + v[1]])); });
      else d.appendChild(el('label', {}, [t('votre_reponse') + ' ', el('input', { type: 'text', name: q.id })]));
      f.appendChild(d);
    });
    var bv = el('button', { 'class': 'bouton plein', type: 'submit', texte: t('valider') });
    f.appendChild(bv);
    f.addEventListener('submit', function (e) {
      e.preventDefault(); bv.setAttribute('disabled', 'disabled');
      var bons = 0;
      qs.forEach(function (q, i) {
        var champ = f.querySelector('[name="' + q.id + '"]:checked') || f.querySelector('input[type=text][name="' + q.id + '"]');
        var rep = champ ? champ.value : '', ok = rep !== '' && juste(q, rep);
        if (ok) bons++;
        var d = f.children[i]; d.className = 'question ' + (ok ? 'ok' : 'ko');
        d.appendChild(el('p', { texte: (ok ? t('bonne') : t('mauvaise')) + ' · ' + t('fondement') + ' : ' + q.x }));
      });
      var score = bons / qs.length, msg = el('p', { 'class': 'message ' + (score >= SEUIL ? 'ok' : 'ko'),
        texte: t('score') + ' : ' + bons + '/' + qs.length + '. ' + (score >= SEUIL ? t('reussi') : t('echoue')) });
      f.appendChild(msg);
      if (score >= SEUIL) fin(Math.round(score * 100));
      else f.appendChild(el('button', { 'class': 'bouton', type: 'button', texte: t('commencer_quiz'), onclick: function () { quiz(zone, c, b, nombre, fin); } }));
    });
    zone.appendChild(el('p', { texte: t('seuil') }));
    zone.appendChild(f);
  }

  function vueCapsule(c) {
    nav('parcours'); vider();
    var u = D.unites[c];
    vue.appendChild(el('button', { 'class': 'bouton pas-imprimer', texte: t('retour'), onclick: vueParcours }));
    vue.appendChild(el('div', { 'class': 'contenu', html: u[lg].html }));
    var v = blocVideo(u); if (v) vue.appendChild(v);
    vue.appendChild(el('h2', { texte: t('quiz') }));
    var zone = el('div'); vue.appendChild(zone);
    var fin = function (s) { valider(c, s); zone.appendChild(el('button', { 'class': 'bouton plein', texte: t('retour'), onclick: vueParcours })); };
    var b = banque(c);
    if (b) zone.appendChild(el('button', { 'class': 'bouton plein', texte: t('commencer_quiz'), onclick: function () { quiz(zone, c, b, 10, fin); } }));
    else { zone.appendChild(el('p', { 'class': 'message info', texte: t('pas_de_banque') })); zone.appendChild(boutonLu(45, function () { valider(c, null); vueParcours(); })); }
  }

  function seqValide(c, sid) { return !!etat.prog['seq:' + c + ':' + sid]; }

  function vueModule(c) {
    nav('parcours'); vider();
    var u = D.unites[c], seqs = u[lg].sequences || [], ouvert = true;
    vue.appendChild(el('button', { 'class': 'bouton pas-imprimer', texte: t('retour'), onclick: vueParcours }));
    vue.appendChild(el('div', { 'class': 'contenu', html: u[lg].html }));
    var v = blocVideo(u); if (v) vue.appendChild(v);
    vue.appendChild(el('h2', { texte: t('sequences') }));
    var ol = el('ol', { 'class': 'parcours' });
    seqs.forEach(function (s) {
      var st = seqValide(c, s.id) ? 'validee' : ouvert ? 'ouverte' : 'verrouillee';
      if (st === 'ouverte') ouvert = false;
      var li = el('li', { 'class': st }, [el('span', { 'class': 'pastille', texte: s.id }), el('span', { texte: s.titre }),
        el('span', { 'class': 'etat', texte: t(st) })]);
      if (st !== 'verrouillee') li.addEventListener('click', function () { vueSequence(c, s); });
      ol.appendChild(li);
    });
    vue.appendChild(ol);
    /* Enchaînement strict : séquences, puis cas pratique réussi, puis quiz final. */
    var kc = casDe(c), casOk = true;
    if (kc) {
      vue.appendChild(el('h2', { texte: t('cas_pratique') }));
      var ec = etat.prog['cas:' + kc];
      casOk = !!(ec && ec.score >= CAS[kc].seuil);
      var bc = el('div', { 'class': 'question' }, [el('strong', { texte: CAS[kc].titre[lg] }),
        el('p', { texte: t('cas_obligatoire') + (ec ? ' ' + t('cas_meilleur') + ' : ' + ec.score + ' %.' : '') })]);
      if (!ouvert && seqs.length) bc.appendChild(el('p', { 'class': 'message info', texte: t('cas_attente') }));
      else bc.appendChild(el('button', { 'class': 'bouton' + (casOk ? '' : ' plein'), texte: t('ouvrir_cas'), onclick: function () { vueCas(c); } }));
      vue.appendChild(bc);
    }
    vue.appendChild(el('h2', { texte: t('quiz_final') }));
    var zone = el('div'); vue.appendChild(zone);
    if (!ouvert && seqs.length) { zone.appendChild(el('p', { 'class': 'message info', texte: t('quiz_final_attente') })); return; }
    if (!casOk) { zone.appendChild(el('p', { 'class': 'message info', texte: t('quiz_final_cas') })); return; }
    var fin = function (s) { valider(c, s); zone.appendChild(el('p', { 'class': 'message ok', texte: t('module_valide') })); zone.appendChild(el('button', { 'class': 'bouton plein', texte: t('retour'), onclick: vueParcours })); };
    var b = banque(c);
    if (b) zone.appendChild(el('button', { 'class': 'bouton plein', texte: t('commencer_quiz'), onclick: function () { quiz(zone, c, b, 10, fin); } }));
    else { zone.appendChild(el('p', { 'class': 'message info', texte: t('pas_de_banque') })); zone.appendChild(boutonLu(10, function () { valider(c, null); vueParcours(); })); }
  }

  /* Cas pratiques : facultatifs, ils ne bloquent pas le parcours. Les réponses attendues ne sont
     publiées que sous forme d'empreintes salées, comme pour les quiz. */
  function nNum(v, d) {
    v = String(v).replace(/[\s  ]/g, '').replace(/%$/, '').replace(/fcfa$/i, '');
    if (/^-?\d{1,3}([.,]\d{3})+$/.test(v) && !d) v = v.replace(/[.,]/g, '');
    else v = v.replace(',', '.');
    if (v === '' || isNaN(Number(v))) return null;
    return Number(v).toFixed(d || 0);
  }
  function casJuste(k, rep) {
    var n = k.type === 'num' ? nNum(rep, k.decimales) : norm(rep);
    if (n === null || n === '') return false;
    return k.h.indexOf(sha256(k.s + '|' + k.id + '|' + n)) >= 0;
  }
  function casDe(c) { var k = /^\d/.test(c) ? 'M' + ('0' + parseInt(c, 10)).slice(-2) : c; return CAS[k] ? k : null; }
  function vueCas(c) {
    nav('parcours'); vider();
    var kc = casDe(c), k = CAS[kc], base = 'cas/' + kc + '/';
    vue.appendChild(el('button', { 'class': 'bouton pas-imprimer', texte: t('retour_module'), onclick: function () { vueModule(c); } }));
    vue.appendChild(el('h1', { texte: kc + ' · ' + k.titre[lg] }));
    vue.appendChild(el('p', { 'class': 'regle', texte: t('cas_role') + ' : ' + k.role[lg] + '. ' + t('cas_duree') + ' : ' + k.duree + ' ' + t('minutes') + '. ' + t('cas_seuil') + ' : ' + k.seuil + ' %.' }));
    vue.appendChild(el('p', { texte: k.briefing[lg] }));
    vue.appendChild(el('h2', { texte: t('cas_pieces') }));
    var ul = el('ul');
    k.pieces[lg].forEach(function (p) { ul.appendChild(el('li', {}, [el('a', { href: base + p, download: '' , texte: p.split('/').pop() })])); });
    k.modeles.forEach(function (m) { ul.appendChild(el('li', {}, [el('a', { href: base + m, download: '', texte: m }), ' (' + t('cas_modele') + ')'])); });
    vue.appendChild(ul);
    if (k.rappel[lg].length) {
      vue.appendChild(el('h2', { texte: t('cas_rappels') }));
      var ur = el('ul'); k.rappel[lg].forEach(function (r) { ur.appendChild(el('li', { texte: r })); }); vue.appendChild(ur);
    }
    vue.appendChild(el('h2', { texte: t('cas_controles') }));
    var f = el('form');
    k.controles.forEach(function (q, i) {
      var d = el('div', { 'class': 'question' }, [el('p', {}, [el('strong', { texte: (i + 1) + '. ' }), q.q[lg] + ' (' + q.points + ' pts)'])]);
      d.appendChild(el('input', { type: 'text', name: q.id, 'class': 'saisie', autocomplete: 'off' }));
      f.appendChild(d);
    });
    f.appendChild(el('button', { 'class': 'bouton plein', type: 'submit', texte: t('valider') }));
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var pts = 0, tot = 0;
      k.controles.forEach(function (q, i) {
        var bloc = f.children[i], rep = f.querySelector('input[name="' + q.id + '"]').value, ok = casJuste(q, rep);
        tot += q.points; if (ok) pts += q.points;
        bloc.className = 'question ' + (ok ? 'ok' : 'ko');
      });
      var sc = Math.round(100 * pts / tot), ancien = etat.prog['cas:' + kc];
      var hist = (ancien && ancien.essais) || [];
      hist.push({ date: new Date().toISOString().slice(0, 10), score: sc });
      etat.prog['cas:' + kc] = { score: Math.max(sc, ancien ? ancien.score : 0), essais: hist.slice(-10), date: hist[hist.length - 1].date };
      sauver();
      var m = f.querySelector('.message'); if (m) m.remove();
      f.appendChild(el('p', { 'class': 'message ' + (sc >= k.seuil ? 'ok' : 'ko'), texte: t('score') + ' : ' + sc + ' %. ' + (sc >= k.seuil ? t('cas_reussi') : t('cas_echoue')) }));
    });
    vue.appendChild(f);
  }

  function vueSequence(c, s) {
    nav('parcours'); vider();
    vue.appendChild(el('button', { 'class': 'bouton pas-imprimer', texte: t('retour'), onclick: function () { vueModule(c); } }));
    vue.appendChild(el('div', { 'class': 'contenu', html: s.html }));
    if (seqValide(c, s.id)) return;
    var marquer = function (sc) { etat.prog['seq:' + c + ':' + s.id] = { date: new Date().toISOString().slice(0, 10), score: sc }; sauver(); };
    var b = banque(c);
    if (b && s.q && s.q.length) {
      /* Quiz de séquence : 5 questions tirées des questions rattachées à la séquence, seuil de 70 %. */
      var ids = {}; s.q.forEach(function (i) { ids[i] = 1; });
      var bs = { toutes: (b.toutes || []).filter(function (q) { return ids[q.id]; }) };
      vue.appendChild(el('h2', { texte: t('quiz_sequence') }));
      var zone = el('div'); vue.appendChild(zone);
      var fin = function (sc) { marquer(sc); zone.appendChild(el('p', { 'class': 'message ok', texte: t('sequence_validee') })); zone.appendChild(el('button', { 'class': 'bouton plein', texte: t('retour_module'), onclick: function () { vueModule(c); } })); };
      zone.appendChild(el('button', { 'class': 'bouton plein', texte: t('commencer_quiz'), onclick: function () { quiz(zone, c, bs, 5, fin); } }));
    } else vue.appendChild(boutonLu(45, function () { marquer(null); vueModule(c); }));
  }

  function vueAttestation() {
    nav('attestation'); vider();
    var p = etat.profil || {}, lignes = ordre().filter(valide);
    var d = el('div', { 'class': 'att' }, [el('h2', { texte: t('att_titre') + ' · ' + (lg === 'fr' ? L.en.att_titre : L.fr.att_titre) }),
      el('p', { texte: (p.nom || '...') + (p.identifiant ? ' (' + p.identifiant + ')' : '') + ' ' + t('att_texte') + ' (' + t('saison') + ' ' + ANNEE + ').' })]);
    if (!lignes.length) d.appendChild(el('p', { texte: t('att_vide') }));
    else {
      var tb = el('table', {}, [el('tr', {}, [el('th', { texte: t('unite') }), el('th', { texte: 'FR' }), el('th', { texte: 'EN' }), el('th', { texte: t('date') })])]);
      lignes.forEach(function (c) { var u = D.unites[c]; tb.appendChild(el('tr', {}, [el('td', { texte: c }), el('td', { texte: u.fr.titre }), el('td', { texte: u.en.titre }), el('td', { texte: etat.prog[c].date })])); });
      d.appendChild(el('div', { 'class': 'contenu' }, [tb]));
    }
    d.appendChild(el('p', { texte: t('version') }));
    vue.appendChild(d);
    var cs = Object.keys(etat.prog).filter(function (x) { return x.indexOf('cas:') === 0; }).sort();
    if (cs.length) {
      vue.appendChild(el('h2', { texte: t('cas_pratiques') }));
      var tc = el('table', { 'class': 'contenu' });
      cs.forEach(function (x) { var cc = x.slice(4); tc.appendChild(el('tr', {}, [el('td', { texte: cc }), el('td', { texte: CAS[cc] ? CAS[cc].titre[lg] : '' }), el('td', { texte: etat.prog[x].score + ' %' }), el('td', { texte: etat.prog[x].date })])); });
      vue.appendChild(tc);
    }
    vue.appendChild(el('button', { 'class': 'bouton plein pas-imprimer', texte: t('imprimer'), onclick: function () { window.print(); } }));
  }

  function vueSauvegarde() {
    nav('sauvegarde'); vider();
    vue.appendChild(el('h1', { texte: t('sauvegarde') }));
    vue.appendChild(el('button', { 'class': 'bouton plein', texte: t('exporter'), onclick: function () {
      var a = el('a', { href: URL.createObjectURL(new Blob([JSON.stringify(etat, null, 1)], { type: 'application/json' })), download: 'NDAP_SUKULU_FC_' + D.formation + '_' + ANNEE + '.json' });
      document.body.appendChild(a); a.click(); a.remove();
    } }));
    var fi = el('input', { type: 'file', accept: '.json' });
    fi.addEventListener('change', function () {
      var r = new FileReader();
      r.onload = function () { try { var x = JSON.parse(r.result); if (x && x.prog) { etat = x; sauver(); alert(t('importe')); vueParcours(); } } catch (e) {} };
      if (fi.files[0]) r.readAsText(fi.files[0]);
    });
    vue.appendChild(el('p', {}, [t('importer') + ' : ', fi]));
    vue.appendChild(el('button', { 'class': 'bouton', texte: t('effacer'), onclick: function () {
      var r = prompt(t('effacer_confirmer'));
      if (r === 'EFFACER' || r === 'ERASE') { try { localStorage.removeItem(CLE); } catch (e) {} etat = { profil: null, prog: {} }; vueProfil(); }
    } }));
  }

  var VUES = { parcours: vueParcours, profil: vueProfil, attestation: vueAttestation, sauvegarde: vueSauvegarde };
  [].forEach.call(document.querySelectorAll('nav button[data-vue]'), function (b) { b.addEventListener('click', function () { VUES[b.getAttribute('data-vue')](); }); });
  document.getElementById('langue').addEventListener('click', function () { lg = lg === 'fr' ? 'en' : 'fr'; etat.langue = lg; sauver(); vueParcours(); });
  vueParcours();
})();
