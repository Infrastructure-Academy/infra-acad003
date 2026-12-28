/**
 * Infrastructure Academy Dispatch capture.
 * Submits to a configured store only when IAAI_DISPATCH_STORE.endpoint is set.
 * mailto is not used. This static GitHub Pages site has no subscriber database.
 */
(function () {
  'use strict';

  function storeConfig() {
    return window.IAAI_DISPATCH_STORE || { endpoint: '', method: 'POST' };
  }

  function validEmail(value) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(String(value || '').trim());
  }

  function setNote(note, text) {
    if (note) note.textContent = text;
  }

  function bindForm(form) {
    if (!form || form.dataset.dispatchBound === 'true') return;
    form.dataset.dispatchBound = 'true';
    form.setAttribute('novalidate', 'novalidate');

    form.addEventListener('submit', function (event) {
      event.preventDefault();
      var emailInput = form.querySelector('input[type="email"], input[name="email"]');
      var note = form.querySelector('[data-dispatch-note]') || document.getElementById(form.getAttribute('data-note-id') || '');
      var email = emailInput ? String(emailInput.value || '').trim() : '';
      var source = form.getAttribute('data-dispatch-source') || form.id || 'dispatch';

      if (!validEmail(email)) {
        setNote(note, 'Enter a valid email address. Nothing was stored.');
        if (emailInput) emailInput.focus();
        return;
      }

      var config = storeConfig();
      var endpoint = String(config.endpoint || '').trim();
      if (!endpoint) {
        setNote(note, 'The form is complete. This website cannot yet store subscriber addresses, so this address was not saved. A configured store is still required.');
        return;
      }

      var payload = {
        email: email,
        source: source,
        page: window.location.pathname,
        submittedAt: new Date().toISOString()
      };

      fetch(endpoint, {
        method: config.method || 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(payload)
      }).then(function (response) {
        if (!response.ok) throw new Error('store rejected');
        setNote(note, 'Thank you. Your Dispatch request was sent to the configured store.');
        form.reset();
      }).catch(function () {
        setNote(note, 'The address could not be stored. Please try again later. Nothing was saved.');
      });
    });
  }

  function boot() {
    document.querySelectorAll('form[data-dispatch-capture]').forEach(bindForm);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
