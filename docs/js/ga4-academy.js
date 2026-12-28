/**
 * Academy GA4 conversion events for G-2V0JTTFM97.
 * Fires only when the existing gtag snippet is present and the host is production.
 * Event receipt in the GA4 property cannot be verified from this static site.
 */
(function () {
  'use strict';

  if (window.__iaaiGa4Academy) return;
  window.__iaaiGa4Academy = true;

  var hostInfo = window.IAAI_GA_HOST || {};
  var isProduction = hostInfo.isProduction === true;
  if (!hostInfo.hostClass) {
    var host = String(window.location.hostname || '').toLowerCase();
    isProduction = host === 'www.infrastructure-academy.com' || host === 'infrastructure-academy.com';
  }

  function send(name, params) {
    if (!isProduction) return;
    if (typeof window.gtag !== 'function') return;
    try {
      window.gtag('event', name, params || {});
    } catch (e) {}
  }

  window.iaaiTrack = send;

  function pathOf(anchor) {
    try {
      return (anchor.getAttribute('href') || '').toLowerCase();
    } catch (e) {
      return '';
    }
  }

  function onClick(event) {
    var target = event.target;
    if (!target || !target.closest) return;
    var anchor = target.closest('a');
    if (!anchor) return;
    var href = pathOf(anchor);
    var track = (anchor.getAttribute('data-inherit-track') || '').toLowerCase();
    var text = (anchor.textContent || '').replace(/\s+/g, ' ').trim().toLowerCase();

    if (track.indexOf('journey-') === 0 || track.indexOf('path-') === 0 || track === 'read' || track === 'watch' || track === 'play') {
      send('start_journey', {
        event_category: 'conversion',
        journey: track || text,
        link_url: anchor.href
      });
    }

    if (track.indexOf('journey-institution') === 0 || track.indexOf('path-institution') === 0 || href.indexOf('institutions.html') !== -1 || href.indexOf('about-author.html') !== -1 && text.indexOf('institution') !== -1) {
      send('institutional_enquiry', {
        event_category: 'conversion',
        method: 'path',
        link_url: anchor.href
      });
    }

    if (track.indexOf('relay-') === 0 || /relay-0[1-9]|relay-1[0-2]|\/volumes\/volume[123]\/relay-/.test(href)) {
      send('relay_open', {
        event_category: 'conversion',
        link_url: anchor.href
      });
    }

    if (/\.pdf($|\?)/.test(href) || anchor.hasAttribute('download') || text.indexOf('download') !== -1) {
      send('download', {
        event_category: 'conversion',
        link_url: anchor.href,
        file_name: href.split('/').pop()
      });
    }

    if (href.indexOf('buy.stripe.com') !== -1 || href.indexOf('/api/stripe/') !== -1) {
      send('checkout_start', {
        event_category: 'conversion',
        link_url: anchor.href
      });
    }
  }

  function onSubmit(event) {
    var form = event.target;
    if (!form || !form.id) return;
    if (form.id === 'academy-dispatch-form' || form.id === 'sgar-dispatch' || form.id === 'deck-preorder-form') {
      send('sign_up', {
        event_category: 'conversion',
        method: form.id
      });
    }
    if (form.id === 'sgar-form') {
      send('sgar_complete', {
        event_category: 'conversion',
        method: 'sgar-check'
      });
    }
  }

  document.addEventListener('click', onClick, true);
  document.addEventListener('submit', onSubmit, true);

  var path = String(window.location.pathname || '');
  if (/\/volumes\/volume[123]\/relay-/.test(path) || /\/explore\/[0-9]/.test(path)) {
    send('relay_open', {
      event_category: 'conversion',
      page_path: path
    });
  }

  var params = new URLSearchParams(window.location.search);
  if (params.get('purchase') === 'success' || params.get('donation') === 'success') {
    send('purchase', {
      event_category: 'conversion',
      page_path: path
    });
  }
})();
