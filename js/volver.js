/* Botón "Volver" de las apps y páginas náuticas.
   Si la persona llegó desde otra página de la web (o de Navegauy), vuelve atrás en el historial,
   como el botón de retroceder del celular. Si entró directo (link, QR, Google o app instalada),
   va al destino del enlace: normalmente el listado de Apps náuticas. */
(function () {
  var propios = [location.host, "ignacioporrini.github.io", "navegauy.github.io"];
  var standalone = matchMedia("(display-mode: standalone)").matches;
  var ref = "";
  try { ref = document.referrer ? new URL(document.referrer).host : ""; } catch (e) {}
  var puedeVolver = !standalone && history.length > 1 && ref && propios.indexOf(ref) !== -1 && document.referrer.split("#")[0] !== location.href.split("#")[0];
  document.querySelectorAll("a[data-volver]").forEach(function (a) {
    if (!puedeVolver) return;
    a.textContent = "← Volver";
    a.setAttribute("aria-label", "Volver a la página anterior");
    a.addEventListener("click", function (e) { e.preventDefault(); history.back(); });
  });
})();
