// Instalar la app en el celular: registra el modo sin conexión y ofrece instalarla.
// En Android (Chrome, Edge, Samsung Internet) aparece el botón "Instalar".
// En iPhone y iPad explica cómo agregarla a la pantalla de inicio.
// Uso: <script src="/js/instalar.js" data-sw="/sw-x.js" data-scope="/x.html" data-nombre="Nombre" defer></script>
(function () {
  var me = document.currentScript || document.querySelector('script[src$="/js/instalar.js"]');
  if (!me) return;
  var sw = me.getAttribute('data-sw'), scope = me.getAttribute('data-scope');
  var nombre = me.getAttribute('data-nombre') || 'esta app';
  if (sw && 'serviceWorker' in navigator) {
    navigator.serviceWorker.register(sw, { scope: scope }).catch(function () {});
  }
  var instalada = (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
  if (instalada) return;
  var CLAVE = 'instalar-cerrado:' + scope;
  function cerrado() { try { return localStorage.getItem(CLAVE) === '1'; } catch (e) { return false; } }
  function cerrar() { try { localStorage.setItem(CLAVE, '1'); } catch (e) {} }
  if (cerrado()) return;

  var css = '.inst-bar{position:fixed;left:12px;right:12px;bottom:12px;z-index:9999;display:flex;gap:10px;align-items:center;' +
    'background:#0F4C6E;color:#fff;border-radius:14px;padding:12px 12px 12px 16px;box-shadow:0 6px 24px rgba(0,0,0,.25);' +
    'font:15px/1.35 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;max-width:560px;margin:0 auto}' +
    '.inst-bar p{margin:0;flex:1}.inst-bar strong{display:block}' +
    '.inst-bar button{font:inherit;border:0;border-radius:10px;cursor:pointer;min-height:44px}' +
    '.inst-si{background:#F0B41E;color:#10222e;font-weight:700;padding:0 16px}' +
    '.inst-no{background:transparent;color:#fff;min-width:44px;font-size:22px;line-height:1}' +
    '.inst-si:focus-visible,.inst-no:focus-visible{outline:3px solid #fff;outline-offset:2px}' +
    '@media print{.inst-bar{display:none}}';

  function barra(html, conBoton, alInstalar) {
    if (document.querySelector('.inst-bar')) return;
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    var b = document.createElement('div');
    b.className = 'inst-bar'; b.setAttribute('role', 'region'); b.setAttribute('aria-label', 'Instalar la app');
    b.innerHTML = '<p>' + html + '</p>' + (conBoton ? '<button class="inst-si" type="button">Instalar</button>' : '') +
      '<button class="inst-no" type="button" aria-label="Cerrar">×</button>';
    document.body.appendChild(b);
    var pad = document.body.style.paddingBottom; document.body.style.paddingBottom = (b.offsetHeight + 24) + 'px';
    var quitar = b.remove.bind(b); b.remove = function () { document.body.style.paddingBottom = pad; quitar(); };
    b.querySelector('.inst-no').onclick = function () { cerrar(); b.remove(); };
    if (conBoton) b.querySelector('.inst-si').onclick = function () { alInstalar(b); };
  }

  var pedido = null;
  window.addEventListener('beforeinstallprompt', function (e) {
    if (document.getElementById('instalar') || document.getElementById('btn-instalar')) return; // la app ya trae su botón
    e.preventDefault(); pedido = e;
    barra('<strong>Instale ' + nombre + '</strong>Queda como app en el celular y funciona sin conexión.', true, function (b) {
      if (!pedido) return;
      pedido.prompt();
      pedido.userChoice.then(function () { pedido = null; b.remove(); }, function () {});
    });
  });
  window.addEventListener('appinstalled', function () { var b = document.querySelector('.inst-bar'); if (b) b.remove(); cerrar(); });

  // iPhone y iPad no tienen botón de instalación: se explica el paso a paso.
  var ios = /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  if (ios) {
    window.addEventListener('load', function () {
      setTimeout(function () {
        barra('<strong>Tenga ' + nombre + ' a mano</strong>Toque Compartir <span aria-hidden="true">⬆︎</span> y después «Agregar a inicio».', false);
      }, 1500);
    });
  }
})();
