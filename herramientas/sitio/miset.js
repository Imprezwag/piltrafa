// "Jugar con mi set": para juegos con una tarjeta por jugador (p. ej. los sets trucados de Dados de Taberna).
// Cada uno elige su set en el celu y la tarjeta queda abierta a pantalla completa para consultarla
// durante la partida. La pantalla no se apaga (Wake Lock, donde exista) y el set queda recordado.
(function () {
  const datos = document.getElementById("sets-datos");
  if (!datos) return;
  const D = JSON.parse(datos.textContent);
  const CLAVE = "piltrafa-set-" + D.juego;
  const capa = document.getElementById("miset");
  const boton = document.getElementById("miset-abrir");
  let lock = null;

  const guardado = () => { try { return localStorage.getItem(CLAVE); } catch (e) { return null; } };
  const guardar = v => { try { v == null ? localStorage.removeItem(CLAVE) : localStorage.setItem(CLAVE, v); } catch (e) {} };
  const buscar = id => D.sets.find(s => s.id === id);

  function etiqueta() {
    const s = buscar(guardado());
    boton.innerHTML = s ? `${s.dado}<span>Mi set: <b>${s.nombre}</b></span>` : `<span class="ms-dados">${D.sets.slice(1, 4).map(s => s.dado).join("")}</span><span><b>Jugar con mi set</b><small>Sin dados de colores: elegí tu set y dejalo en el celu</small></span>`;
  }

  async function despierto(si) {
    try {
      if (si && "wakeLock" in navigator && !lock) { lock = await navigator.wakeLock.request("screen"); lock.addEventListener("release", () => { lock = null; }); }
      if (!si && lock) { await lock.release(); lock = null; }
    } catch (e) { lock = null; }
  }
  document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible" && !capa.hidden && capa.dataset.vista === "tarjeta") despierto(true); });

  function elegir() {
    capa.dataset.vista = "elegir";
    capa.style.removeProperty("--set");
    capa.innerHTML = `<div class="ms-caja">
      <div class="ms-top"><b>Elegí tu set</b><button class="ms-x" data-ms-cerrar aria-label="Cerrar">✕</button></div>
      <p class="ms-sub">${D.ayuda}</p>
      <div class="ms-lista">${D.sets.map(s => `<button class="ms-op" data-ms-set="${s.id}" style="--set:${s.hex}">${s.dado}<span><b>${s.nombre}</b><small>${s.color}</small></span></button>`).join("")}</div>
      <button class="grande sec" data-ms-azar>🎲 Sacar uno al azar</button></div>`;
    despierto(false);
  }

  function tarjeta(id) {
    const s = buscar(id);
    if (!s) return elegir();
    guardar(id); etiqueta();
    capa.dataset.vista = "tarjeta";
    capa.style.setProperty("--set", s.hex);
    capa.style.setProperty("--set-t", s.texto);
    capa.innerHTML = `<div class="ms-carta">
      <div class="ms-top"><span class="ms-juego">${D.nombre}</span><button class="ms-x" data-ms-cerrar aria-label="Cerrar">✕</button></div>
      <div class="ms-cab">${s.dado}<div><small>${s.color}</small><h2>${s.nombre}</h2></div></div>
      <div class="ms-cuerpo">
        <p class="ms-poder">${s.poder}</p>
        ${s.uso && s.uso !== "—" ? `<p class="ms-uso"><b>Uso</b> ${s.uso}</p>` : ""}
        ${D.reglas ? `<details class="ms-mas"><summary>Cómo se usan los sets</summary>${D.reglas}</details>` : ""}
        ${D.puntos ? `<details class="ms-mas"><summary>Puntos</summary>${D.puntos}</details>` : ""}
      </div>
      <p class="ms-pie">${"wakeLock" in navigator ? "La pantalla queda encendida mientras está abierta." : "Dejá el celu a la vista de todos."}</p>
      <button class="grande sec ms-cambiar" data-ms-cambiar>Cambiar de set</button></div>`;
    despierto(true);
  }

  function abrir() {
    capa.hidden = false;
    document.documentElement.classList.add("ms-abierto");
    if (location.hash !== "#miset") history.pushState(null, "", "#miset");
    guardado() && buscar(guardado()) ? tarjeta(guardado()) : elegir();
  }
  function cerrar(desdeHistorial) {
    capa.hidden = true;
    document.documentElement.classList.remove("ms-abierto");
    despierto(false);
    if (!desdeHistorial && location.hash === "#miset") history.back();
  }

  boton.addEventListener("click", abrir);
  addEventListener("popstate", () => { if (location.hash !== "#miset" && !capa.hidden) cerrar(true); });
  capa.addEventListener("click", e => {
    const b = e.target.closest("button");
    if (!b) return;
    if (b.dataset.msSet) tarjeta(b.dataset.msSet);
    else if (b.dataset.msAzar !== undefined) tarjeta(D.sets[Math.floor(Math.random() * D.sets.length)].id);
    else if (b.dataset.msCambiar !== undefined) elegir();
    else if (b.dataset.msCerrar !== undefined) cerrar(false);
  });
  addEventListener("keydown", e => { if (e.key === "Escape" && !capa.hidden) cerrar(false); });
  etiqueta();
  if (location.hash === "#miset") abrir();
})();
