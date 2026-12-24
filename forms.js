/* RAKSYON form delivery. Change the endpoint here only.
   FormSubmit (formsubmit.co) forwards each submission to the inbox below by email.
   The first submission sends a one-time activation email to that inbox: open it and confirm. */
(function(){
  'use strict';
  var ENDPOINT = 'https://formsubmit.co/ajax/sales@raksyon.tech';
  var RK = window.RK = window.RK || {};
  RK.send = function(fields){
    var body = {_template: 'table', _captcha: 'false'};
    for (var k in fields) if (Object.prototype.hasOwnProperty.call(fields, k)) body[k] = fields[k];
    return fetch(ENDPOINT, {method: 'POST', headers: {'Content-Type': 'application/json', 'Accept': 'application/json'}, body: JSON.stringify(body)})
      .then(function(r){
        return r.json().catch(function(){ return {}; }).then(function(j){
          if (!r.ok || String(j.success) === 'false') throw new Error(j.message || 'Send failed');
          return j;
        });
      });
  };
  /* Analytics hook. Does nothing until a cookieless analytics script (Plausible) is enabled in the page head. */
  RK.track = function(name, props){ try { if (typeof window.plausible === 'function') window.plausible(name, {props: props || {}}); } catch (e) {} };
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a.btn, a.more, .nav-cta');
    if (a) RK.track('CTA click', {label: (a.textContent || '').trim().slice(0, 40), page: location.pathname});
  });
})();
