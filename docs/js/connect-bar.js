/* iAAi Connect bar — one simple bar linking the Academy to its media platforms.
   Added 24 December 2026 at Nigel Dearden's instruction. Links are the ones already
   used on the Academy homepage, plus the YouTube channel and Nigel Dearden's Instagram, nigel.dearden, which he confirmed on 24 December 2026.
   24 December 2026, later: Nigel asked that the bar use logos, and that any words on it stay small. */
(function () {
  if (window.__iaaiConnectBar) return;
  window.__iaaiConnectBar = true;
  if (/http-equiv=["']?refresh/i.test(document.documentElement.innerHTML.slice(0, 4000))) return;

  if (!window.__iaaiGa4Academy) {
    var ga = document.createElement('script');
    ga.src = '/js/ga4-academy.js';
    ga.defer = true;
    document.head.appendChild(ga);
  }

  var LINKS = [
    { name: 'X / Twitter', href: 'https://x.com/dearden_ni37258', bg: '#000000', fg: '#ffffff', bd: '#555555',
      svg: '<path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>' },
    { name: 'Facebook', href: 'https://www.facebook.com/nigeldearden', bg: '#1877F2', fg: '#ffffff', bd: '#1877F2',
      svg: '<path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/>' },
    { name: 'LinkedIn', href: 'https://www.linkedin.com/in/nigeldearden', bg: '#0A66C2', fg: '#ffffff', bd: '#0A66C2',
      svg: '<path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 01-2.063-2.065 2.064 2.064 0 112.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>' },
    { name: 'YouTube', href: 'https://www.youtube.com/@iAAi-COSMOS-CSE', bg: '#FF0000', fg: '#ffffff', bd: '#FF0000',
      svg: '<path d="M23.5 6.2a3 3 0 00-2.1-2.1C19.5 3.5 12 3.5 12 3.5s-7.5 0-9.4.6A3 3 0 00.5 6.2 31.5 31.5 0 000 12a31.5 31.5 0 00.5 5.8 3 3 0 002.1 2.1c1.9.6 9.4.6 9.4.6s7.5 0 9.4-.6a3 3 0 002.1-2.1A31.5 31.5 0 0024 12a31.5 31.5 0 00-.5-5.8zM9.75 15.5v-7l6.5 3.5-6.5 3.5z"/>' },
    { name: 'Instagram', href: 'https://www.instagram.com/nigel.dearden/', bg: '#C13584', fg: '#ffffff', bd: '#C13584',
      svg: '<path d="M12 2.2c3.2 0 3.6 0 4.9.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.7.1 4.9s0 3.6-.1 4.9c-.1 3.2-1.6 4.8-4.9 4.9-1.3.1-1.7.1-4.9.1s-3.6 0-4.9-.1c-3.3-.1-4.8-1.7-4.9-4.9C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.9C2.4 3.9 3.9 2.3 7.1 2.3 8.4 2.2 8.8 2.2 12 2.2zm0-2.2C8.7 0 8.3 0 7 .1 2.7.3.3 2.7.1 7 0 8.3 0 8.7 0 12s0 3.7.1 5c.2 4.3 2.6 6.7 6.9 6.9 1.3.1 1.7.1 5 .1s3.7 0 5-.1c4.3-.2 6.7-2.6 6.9-6.9.1-1.3.1-1.7.1-5s0-3.7-.1-5C23.7 2.7 21.3.3 17 .1 15.7 0 15.3 0 12 0zm0 5.8a6.2 6.2 0 100 12.4 6.2 6.2 0 000-12.4zm0 10.2a4 4 0 110-8 4 4 0 010 8zm6.4-11.8a1.4 1.4 0 100 2.9 1.4 1.4 0 000-2.9z"/>' },
    { name: 'Handshake', href: 'https://app.joinhandshake.com/profiles/nigeldearden', bg: '#FF7043', fg: '#ffffff', bd: '#FF7043',
      svg: '<path d="M2.3 10.25Q2.45 10.56 2.83 10.56Q3.22 10.56 3.37 10.25Q3.52 9.94 3.37 9.64Q3.22 9.33 2.83 9.33Q2.45 9.33 2.3 9.64Q2.15 9.94 2.3 10.25ZM16.9 10Q16.8 9.88 16.53 9.52Q16.26 9.17 16.13 9.01Q16.01 8.85 15.77 8.54Q15.53 8.24 15.37 8.03Q15.2 7.83 14.98 7.59Q14.76 7.34 14.55 7.12L13.36 8.45Q12.56 9.35 11.37 9.33Q10.17 9.31 9.4 8.4Q8.86 7.74 8.86 6.89Q8.87 6.04 9.42 5.39L11.11 3.42Q10.9 3.32 10.63 3.27Q10.35 3.21 10.17 3.21Q9.99 3.2 9.63 3.21Q9.27 3.22 9.16 3.22Q8.29 3.22 7.66 3.85L6.15 5.36H4.67V10.56Q4.71 10.56 4.87 10.55Q5.02 10.55 5.08 10.55Q5.13 10.56 5.26 10.57Q5.39 10.58 5.46 10.61Q5.53 10.64 5.63 10.69Q5.73 10.75 5.8 10.82L8.64 13.61Q9.74 14.67 10.81 14.67Q11.55 14.67 12 14.22Q12.54 14.41 13.07 14.15Q13.6 13.88 13.77 13.33Q14.47 13.39 14.98 12.91Q15.17 12.74 15.32 12.48Q15.48 12.22 15.46 12Q15.55 12.09 15.87 12.09Q16.28 12.09 16.6 11.89Q16.93 11.69 17.08 11.39Q17.22 11.08 17.19 10.7Q17.16 10.33 16.9 10ZM18.42 10.56H19.33V5.67H18.45L16.95 3.95Q16.32 3.22 15.33 3.22H13.74Q12.89 3.22 12.34 3.86L10.35 6.18Q10.08 6.5 10.08 6.9Q10.08 7.3 10.34 7.61Q10.75 8.1 11.39 8.11Q12.03 8.12 12.45 7.64L14.29 5.56Q14.53 5.34 14.8 5.36Q15.07 5.37 15.25 5.61Q15.43 5.86 15.33 6.15Q15.49 6.34 15.87 6.76Q16.25 7.18 16.44 7.4Q16.72 7.75 17.23 8.41Q17.74 9.08 17.84 9.22Q18.34 9.85 18.42 10.56ZM20.63 10.25Q20.78 10.56 21.17 10.56Q21.55 10.56 21.7 10.25Q21.85 9.94 21.7 9.64Q21.55 9.33 21.17 9.33Q20.78 9.33 20.63 9.64Q20.48 9.94 20.63 10.25ZM23 5.06V11.17Q23 11.41 22.82 11.6Q22.64 11.78 22.39 11.78H18.24Q17.99 12.4 17.46 12.79Q16.94 13.19 16.27 13.29Q15.95 13.74 15.5 14.06Q15.05 14.38 14.52 14.5Q14.12 15.01 13.52 15.28Q12.93 15.55 12.3 15.51Q11.72 15.84 11.09 15.89Q10.46 15.94 9.88 15.75Q9.29 15.57 8.76 15.24Q8.23 14.92 7.77 14.47L5.03 11.78H1.61Q1.36 11.78 1.18 11.6Q1 11.41 1 11.17V4.75Q1 4.5 1.18 4.32Q1.36 4.14 1.61 4.14H5.63Q5.76 4.01 6.08 3.68Q6.39 3.36 6.53 3.22Q6.67 3.09 6.95 2.84Q7.24 2.59 7.44 2.48Q7.64 2.37 7.92 2.24Q8.21 2.11 8.51 2.05Q8.82 2 9.16 2H10.28Q11.23 2 12.01 2.53Q12.79 2 13.74 2H15.33Q15.67 2 15.97 2.06Q16.28 2.11 16.51 2.2Q16.75 2.28 17 2.45Q17.26 2.62 17.43 2.74Q17.6 2.87 17.84 3.12Q18.08 3.38 18.21 3.52Q18.34 3.67 18.6 3.98Q18.87 4.29 19 4.44H22.39Q22.64 4.44 22.82 4.63Q23 4.81 23 5.06Z"/>' },
    { name: 'Movies & Films', href: '/pages/movies.html', bg: 'transparent', fg: '#ffd700', bd: 'rgba(255,215,0,0.6)',
      svg: '<path d="M4 4h16a2 2 0 012 2v12a2 2 0 01-2 2H4a2 2 0 01-2-2V6a2 2 0 012-2zm0 2v2h2V6H4zm14 0v2h2V6h-2zM4 10v4h2v-4H4zm14 0v4h2v-4h-2zM4 16v2h2v-2H4zm14 0v2h2v-2h-2zM8 7v10h8V7H8zm3 2.2l4 2.8-4 2.8V9.2z"/>' }
  ];

  function build() {
    if (document.getElementById('iaai-connect-bar')) return;
    var css = document.createElement('style');
    css.textContent =
      '#iaai-connect-bar{display:block!important;max-height:none!important;height:auto!important;overflow:visible!important;background:#0a1628;border-top:2px solid #d4a843;border-bottom:2px solid #d4a843;' +
      'padding:10px 16px 12px;text-align:center;font-family:inherit;position:relative;z-index:5}' +
      '#iaai-connect-bar .iaai-connect-label{display:block;width:100%;color:#ffd700;font-size:10px;font-weight:600;' +
      'letter-spacing:1px;margin:0 0 8px}' +
      '#iaai-connect-bar .iaai-connect-links{display:flex;flex-wrap:wrap;justify-content:center;gap:10px}' +
      '#iaai-connect-bar a{display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;' +
      'padding:0;border-radius:50%;text-decoration:none;border:1px solid}' +
      '#iaai-connect-bar a svg{width:20px;height:20px;display:block;fill:currentColor}' +
      '#iaai-connect-bar a:hover,#iaai-connect-bar a:focus{filter:brightness(1.15);outline:2px solid #ffd700;outline-offset:2px}';
    document.head.appendChild(css);

    var bar = document.createElement('div');
    bar.setAttribute('role', 'navigation');
    bar.id = 'iaai-connect-bar';
    bar.setAttribute('aria-label', 'Connect with the Infrastructure Academy');
    var label = document.createElement('span');
    label.className = 'iaai-connect-label';
    label.textContent = 'CONNECT';
    var wrap = document.createElement('div');
    wrap.className = 'iaai-connect-links';
    LINKS.forEach(function (l) {
      var a = document.createElement('a');
      a.href = l.href;
      a.setAttribute('aria-label', l.name);
      a.setAttribute('title', l.name);
      a.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">' + l.svg + '</svg>';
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
