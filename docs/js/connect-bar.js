/* iAAi Connect bar — one simple bar linking the Academy to its media platforms.
   Added 24 December 2026 at Nigel Dearden's instruction. Links are the ones already
   used on the Academy homepage, plus the YouTube channel and Nigel Dearden's Instagram, nigel.dearden, which he confirmed on 24 December 2026. */
(function () {
  if (window.__iaaiConnectBar) return;
  window.__iaaiConnectBar = true;
  if (/http-equiv=["']?refresh/i.test(document.documentElement.innerHTML.slice(0, 4000))) return;

  var LINKS = [
    { name: 'X / Twitter', href: 'https://x.com/dearden_ni37258', bg: '#000000', fg: '#ffffff', bd: '#555555' },
    { name: 'Facebook', href: 'https://www.facebook.com/nigeldearden', bg: '#1877F2', fg: '#ffffff', bd: '#1877F2' },
    { name: 'LinkedIn', href: 'https://www.linkedin.com/in/nigeldearden', bg: '#0A66C2', fg: '#ffffff', bd: '#0A66C2' },
    { name: 'YouTube', href: 'https://www.youtube.com/@iAAi-COSMOS-CSE', bg: '#FF0000', fg: '#ffffff', bd: '#FF0000' },
    { name: 'Instagram', href: 'https://www.instagram.com/nigel.dearden/', bg: '#C13584', fg: '#ffffff', bd: '#C13584' },
    { name: 'Handshake', href: 'https://app.joinhandshake.com/profiles/nigeldearden', bg: '#FF7043', fg: '#ffffff', bd: '#FF7043' },
    { name: 'Movies & Films', href: '/pages/movies.html', bg: 'transparent', fg: '#ffd700', bd: 'rgba(255,215,0,0.6)' }
  ];

  function build() {
    if (document.getElementById('iaai-connect-bar')) return;
    var css = document.createElement('style');
    css.textContent =
      '#iaai-connect-bar{display:block!important;max-height:none!important;height:auto!important;overflow:visible!important;background:#0a1628;border-top:2px solid #d4a843;border-bottom:2px solid #d4a843;' +
      'padding:14px 16px;text-align:center;font-family:inherit;position:relative;z-index:5}' +
      '#iaai-connect-bar .iaai-connect-label{display:block;width:100%;color:#ffd700;font-size:15px;font-weight:700;' +
      'letter-spacing:2px;margin:0 0 10px}' +
      '#iaai-connect-bar .iaai-connect-links{display:flex;flex-wrap:wrap;justify-content:center;gap:10px}' +
      '#iaai-connect-bar a{display:inline-flex;align-items:center;justify-content:center;min-height:38px;' +
      'padding:6px 16px;border-radius:20px;font-size:15px;font-weight:700;text-decoration:none;border:1px solid;white-space:nowrap}' +
      '#iaai-connect-bar a:hover,#iaai-connect-bar a:focus{filter:brightness(1.15);outline:2px solid #ffd700;outline-offset:2px}';
    document.head.appendChild(css);

    var bar = document.createElement('div');
    bar.setAttribute('role', 'navigation');
    bar.id = 'iaai-connect-bar';
    bar.setAttribute('aria-label', 'Connect with the Infrastructure Academy');
    var label = document.createElement('span');
    label.className = 'iaai-connect-label';
    label.textContent = 'CONNECT WITH THE INFRASTRUCTURE ACADEMY';
    var wrap = document.createElement('div');
    wrap.className = 'iaai-connect-links';
    LINKS.forEach(function (l) {
      var a = document.createElement('a');
      a.href = l.href;
      a.textContent = l.name;
      if (/^https?:/.test(l.href)) { a.target = '_blank'; a.rel = 'noopener'; }
      a.style.background = l.bg;
      a.style.color = l.fg;
      a.style.borderColor = l.bd;
      wrap.appendChild(a);
    });
    bar.appendChild(label);
    bar.appendChild(wrap);

    var footers = document.querySelectorAll('footer');
    var footer = footers.length ? footers[footers.length - 1] : null;
    if (footer && footer.parentNode) footer.parentNode.insertBefore(bar, footer);
    else document.body.appendChild(bar);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', build);
  else build();
})();
