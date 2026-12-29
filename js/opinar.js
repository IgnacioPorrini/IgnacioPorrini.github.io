/* Botón para opinar y aviso de ejercicio terminado, para todas las apps náuticas.
   - El botón abre WhatsApp con el nombre de la app ya escrito. No envía nada solo.
   - Con Google Analytics cuenta que alguien terminó un ejercicio: nunca el resultado ni las respuestas.
   - En la app instalada no se cuenta nada (ver privacidad-apps.html). */
(function () {
  var yo = document.currentScript, app = yo.dataset.app;
  var enApp = window.ES_APP || matchMedia("(display-mode: standalone)").matches || /[?&]fuente=app/.test(location.search);
  function contar(evento, tipo) {
    if (enApp || typeof window.gtag !== "function") return;
    window.gtag("event", evento, { content_type: tipo, content_id: app });
  }

  // Dónde se ve que terminó: [elemento, texto que aparece (o null: alcanza con que se muestre), ejercicio]
  var FINES = {
    "Cuestionario Brevet": [["#exam", /^\s*Resultado/, "simulacro"]],
    "Carta a bordo": [["#p-simulacro", /respuestas correctas\. Mínimo/, "simulacro"]],
    "Meteorología a bordo": [["#qtext", /^Resultado:/, "quiz"]],
    "Táctica a bordo": [["#quizCard", /^\s*Resultado/, "quiz"], ["#fastCard", /^\s*Tiempo/, "60 segundos"]],
    "Entrenamiento a bordo": [["#qz-q", /^Resultado:/, "quiz"]],
    "Estadística a bordo": [["#exam-end", null, "simulacro"]],
    "Revisión de seguridad": [["#c-none", /^0$/, "revisión completa"]],
    "Plan semanal de regata": [["#semana-t", /: 7 de 7/, "semana completa"]]
  };
  (FINES[app] || []).forEach(function (f) {
    var el = document.querySelector(f[0]);
    if (!el) return;
    var listo = function () { return !el.hidden && (!f[1] || f[1].test(el.textContent)); };
    var antes = listo();
    new MutationObserver(function () {
      var ahora = listo();
      if (ahora && !antes) contar("ejercicio_terminado", f[2]);
      antes = ahora;
    }).observe(el, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ["hidden"] });
  });

  var p = document.createElement("p"), a = document.createElement("a");
  p.style.cssText = "margin:18px 0;text-align:center";
  a.href = "https://wa.me/59899348110?text=" + encodeURIComponent("Hola Ignacio, sobre " + app + ": ");
  a.target = "_blank"; a.rel = "noopener";
  a.textContent = "¿Encontró un error o le falta algo? Escríbame";
  a.style.cssText = "display:inline-block;max-width:100%;box-sizing:border-box;padding:12px 18px;border:1.5px solid currentColor;border-radius:10px;color:inherit;font:inherit;font-size:16px;font-weight:600;line-height:1.35;text-decoration:none";
  a.addEventListener("click", function () { contar("opinar", "WhatsApp"); });
  p.appendChild(a);
  var pie = document.querySelector("footer .wrap") || document.querySelector("footer"), main = document.querySelector("main") || document.querySelector(".wrap") || document.body;
  if (pie) pie.insertBefore(p, pie.firstChild); else main.appendChild(p);
})();
