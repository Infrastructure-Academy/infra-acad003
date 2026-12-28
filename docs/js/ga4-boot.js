/**
 * Early GA4 host gate for the Academy measurement ID G-2V0JTTFM97.
 * Production Academy hosts keep the existing snippet unchanged.
 * Staging, preview, local and Manus hosts are marked so they do not mix
 * with production measurement. This file does not claim that GA4 received events.
 */
(function () {
  'use strict';

  var MEASUREMENT_ID = 'G-2V0JTTFM97';
  var host = '';
  try {
    host = String(window.location.hostname || '').toLowerCase();
  } catch (e) {
    host = '';
  }

  function classify(hostname) {
    if (hostname === 'www.infrastructure-academy.com' || hostname === 'infrastructure-academy.com') {
      return 'production';
    }
    if (hostname === 'app.infrastructure-academy.com') {
      return 'production-app';
    }
    if (!hostname || hostname === 'localhost' || hostname === '127.0.0.1' || hostname === '::1') {
      return 'preview';
    }
    if (/\.github\.io$/.test(hostname) || /\.githubusercontent\.com$/.test(hostname)) {
      return 'preview';
    }
    if (/\.manus\.space$/.test(hostname) || hostname.indexOf('manus') !== -1) {
      return 'manus';
    }
    if (/preview|staging|localhost/.test(hostname)) {
      return 'preview';
    }
    return 'other';
  }

  var hostClass = classify(host);
  var isProduction = hostClass === 'production' || hostClass === 'production-app';

  window.IAAI_GA_HOST = {
    hostname: host,
    hostClass: hostClass,
    isProduction: isProduction,
    measurementId: MEASUREMENT_ID
  };

  if (!isProduction) {
    window['ga-disable-' + MEASUREMENT_ID] = true;
  }
})();
