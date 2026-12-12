// Botón compartir: en el celu abre el menú del sistema (WhatsApp, Telegram, etc.);
// en la compu muestra un panel con WhatsApp y "copiar link".
(function () {
  document.addEventListener("click", async e => {
    const b = e.target.closest("[data-compartir]");
    if (!b) return;
    const datos = { title: b.dataset.titulo, text: b.dataset.texto, url: b.dataset.url };
    if (navigator.share && matchMedia("(pointer: coarse)").matches) {
      try { await navigator.share(datos); } catch (err) {}
      return;
    }
    panel(datos);
  });

  function panel(d) {
    let p = document.getElementById("compartir-panel");
    if (p) p.remove();
    p = document.createElement("div");
    p.id = "compartir-panel";
    p.setAttribute("role", "dialog");
    p.setAttribute("aria-label", "Compartir");
    const wa = "https://wa.me/?text=" + encodeURIComponent(d.text + " " + d.url);
    p.innerHTML = `<div class="cp-caja">
      <b class="cp-t">Compartir</b>
      <a class="grande cp-wa" href="${wa}" target="_blank" rel="noopener">Mandar por WhatsApp</a>
      <div class="cp-link"><input readonly value="${d.url}" aria-label="Link"><button class="grande sec" data-copiar>Copiar link</button></div>
      <button class="discreto" data-cerrar>Cerrar</button></div>`;
    document.body.appendChild(p);
    const inp = p.querySelector("input");
    p.querySelector("[data-copiar]").onclick = async ev => {
      try { await navigator.clipboard.writeText(d.url); } catch (err) { inp.select(); document.execCommand("copy"); }
      ev.target.textContent = "¡Copiado!";
    };
    p.onclick = ev => { if (ev.target === p || ev.target.matches("[data-cerrar]")) p.remove(); };
    addEventListener("keydown", function esc(ev) { if (ev.key === "Escape") { p.remove(); removeEventListener("keydown", esc); } });
  }
})();
