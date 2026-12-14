// Índice de Piltrafa: pregunta qué hay a mano y muestra qué se puede jugar.
// JUEGOS lo inyecta generar_sitio.py desde los reglas.md.
(function () {
  const $ = (s, el = document) => el.querySelector(s);
  const PASOS_TODOS = ["mesa", "tipos", "dados", "papel", "impresora", "jugadores"];
  const P = {
    mesa: { t: "¿Qué tenés para jugar?", sub: "Marcá todo lo que haya en la casa. Si no hay nada, seguí igual.", multi: true,
      ops: [["e40", "Baraja española de 40", "del 1 al 7 y del 10 al 12"],
            ["e50", "Baraja española de 50", "con 8, 9 y comodines (o de 48)"],
            ["poker", "Mazo de póker", "francés, 52 cartas"],
            ["dados", "Dados", "después te pregunto cuáles"]] },
    tipos: { t: "¿Qué dados tenés?", sub: "Marcá todos los que haya.", multi: true,
      ops: [["d6", "Comunes, de 6 caras", "los de la Generala"],
            ["colores", "De 6 caras, de varios colores", "un color por jugador: variantes de dados trucados"],
            ["rol", "De rol", "de 4, 8, 10, 12 o 20 caras"]] },
    dados: { t: "¿Cuántos de 6 caras?", sub: "Contando todos los de la casa.",
      ops: [["1", "1", ""], ["2", "2", ""], ["3", "3", ""], ["4", "4", ""], ["5", "5", ""], ["6", "6", ""],
            ["9", "7 a 11", ""], ["12", "12 o más", ""]], chico: true },
    papel: { t: "¿Papel y lapicera?", sub: "Para anotar los puntos.",
      ops: [["1", "Sí", ""], ["0", "No", ""]] },
    impresora: { t: "¿Tenés impresora?", sub: "Hay tarjetas de reglas y hasta un mazo propio para imprimir y recortar.",
      ops: [["1", "Sí", ""], ["0", "No, ahora no", ""]] },
    jugadores: { t: "¿Cuántos son?", sub: "Contando con vos.",
      ops: [["1", "Solo yo", ""], ["2", "2", ""], ["3", "3", ""], ["4", "4", ""], ["5", "5", ""], ["6", "6", ""],
            ["7", "7", ""], ["8", "8", ""], ["10", "9 o más", ""], ["", "Todavía no sé", ""]], chico: true }
  };
  const MAZO_TXT = { espanola40: "baraja española", espanola50: "baraja española de 50", poker: "mazo de póker",
    propio: "imprimir su mazo propio" };
  const VACIO = () => ({ mesa: [], tipos: [], dados: null, papel: null, impresora: null, jugadores: undefined });
  const CLAVE = "piltrafa-mesa-v2";

  let s = leer();
  let paso = null;
  const tieneDados = () => s.mesa.includes("dados");
  const tieneD6 = () => tieneDados() && (s.tipos.includes("d6") || s.tipos.includes("colores"));
  const nDados = () => tieneD6() ? (s.dados || 0) : 0;
  const colores = () => tieneDados() && s.tipos.includes("colores");
  const pasos = () => PASOS_TODOS.filter(k => (k !== "tipos" || tieneDados()) && (k !== "dados" || tieneD6()));
  let PASOS = pasos();

  function leer() {
    const h = new URLSearchParams(location.hash.slice(1));
    if (!h.has("m")) {
      try { return Object.assign(VACIO(), JSON.parse(localStorage.getItem(CLAVE)) || {}); } catch (e) { return VACIO(); }
    }
    const l = k => (h.get(k) || "").split(",").filter(Boolean);
    return { mesa: l("m"), tipos: l("t"), dados: +h.get("d") || 0, papel: h.get("p") === "1",
      impresora: h.get("i") === "1", jugadores: h.get("j") ? +h.get("j") : null };
  }
  function guardar() {
    try { localStorage.setItem(CLAVE, JSON.stringify(s)); } catch (e) {}
    const h = `m=${s.mesa.join(",")}&t=${s.tipos.join(",")}&d=${s.dados || 0}&p=${+s.papel}&i=${+s.impresora}&j=${s.jugadores || ""}`;
    history.replaceState(null, "", "#" + h);
  }
  const completo = () => s.papel !== null && s.impresora !== null && s.jugadores !== undefined;

  function evaluar(j) {
    const falta = [];
    let via = null;
    if (j.mazo.length) {
      const ok = j.mazo.find(m => (m === "espanola40" && (s.mesa.includes("e40") || s.mesa.includes("e50"))) ||
        (m === "espanola50" && s.mesa.includes("e50")) || (m === "poker" && s.mesa.includes("poker")) ||
        (m === "propio" && s.impresora));
      if (!ok) falta.push(j.mazo.filter(m => m !== "propio").map(m => MAZO_TXT[m]).join(" o ") || "un mazo");
      else via = ok;
    }
    if (nDados() < j.dados) falta.push(`${j.dados} dados de 6 caras`);
    if (j.papel === "si" && !s.papel) falta.push("papel y lapicera");
    const n = s.jugadores;
    if (n && !(n >= 10 ? j.jugadores.some(x => x >= 9) : j.jugadores.includes(n)))
      falta.push(j.jugadores.length === 1 && j.jugadores[0] === 1 ? "es para jugar solo" : `es para ${j.jug_txt} jugadores`);
    return { falta, via };
  }

  function tarjeta(j, ev) {
    const notas = [];
    if (ev && ev.via === "propio") notas.push("🖨 con el mazo propio impreso");
    if (ev && !ev.falta.length && colores() && j.colores) notas.push("🎲 con tus dados de colores: variante trucada");
    if (ev && ev.falta.length) notas.push("Te falta: " + ev.falta.join(" · "));
    else if (s.impresora && j.pdfs && ev) notas.push("🖨 tiene material para imprimir");
    return `<a class="juego" href="${j.clave}/" style="--ac:${j.acento}">
      <span class="j-num">Nº ${j.n}</span>
      <b class="j-nom">${j.nombre}</b>
      <span class="j-baj">${j.bajada.split(/[.:]/)[0]}.</span>
      <span class="j-dat">👥 ${j.jug_txt} · ⏱ ${j.dur_txt}</span>
      <span class="j-mat">${j.material}</span>
      ${notas.map(n => `<span class="j-nota${ev.falta.length ? " falta" : ""}">${n}</span>`).join("")}
    </a>`;
  }

  function mostrar(id) {
    for (const x of ["portada", "q", "r"]) $("#" + x).hidden = x !== id;
    $("#todos").hidden = id === "q";
    window.scrollTo(0, 0);
  }

  function pregunta(k) {
    paso = k;
    PASOS = pasos();
    const p = P[k], i = PASOS.indexOf(k);
    const val = s[k];
    const marcado = v => p.multi ? val.includes(v)
      : (val !== null && val !== undefined && String(typeof val === "boolean" ? +val : val) === v);
    $("#q").innerHTML = `
      <div class="pasos">${PASOS.map((x, n) => `<span class="${n < i ? "hecho" : n === i ? "actual" : ""}"></span>`).join("")}</div>
      <h2>${p.t}</h2><p class="sub">${p.sub}</p>
      ${p.multi ? `<p class="varios">✓ Podés elegir más de uno</p>` : ""}
      <div class="ops${p.chico ? " chicas" : ""}${p.multi ? " multi" : ""}">${p.ops.map(([v, t, d]) =>
        `<button class="op${marcado(v) ? " si" : ""}" data-v="${v}" aria-pressed="${marcado(v)}"><b>${t}</b>${d ? `<small>${d}</small>` : ""}</button>`).join("")}</div>
      <div class="nav">
        <button class="grande sec" data-atras>‹ ${desdeResultados ? "Volver" : i ? "Volver" : "Inicio"}</button>
        ${p.multi || (val !== null && val !== undefined) ? `<button class="grande" data-seguir>Seguir →</button>` : ""}
      </div>
      ${i > 0 || desdeResultados ? `<button class="discreto" data-reiniciar>↺ Borrar todo y empezar de nuevo</button>` : ""}`;
    mostrar("q");
  }

  let desdeResultados = false;
  function siguiente() {
    PASOS = pasos();
    const i = PASOS.indexOf(paso);
    guardar();
    const prox = PASOS[i + 1];
    // desde "cambiar": solo se vuelve a preguntar lo que depende de la respuesta (tipos y cantidad de dados)
    if (prox && (!desdeResultados || (["mesa", "tipos"].includes(paso) && ["tipos", "dados"].includes(prox)) || !completo()))
      pregunta(prox);
    else resultados();
  }

  function resultados() {
    paso = null;
    const ev = JUEGOS.map(j => [j, evaluar(j)]);
    const si = ev.filter(([, e]) => !e.falta.length);
    const casi = ev.filter(([, e]) => e.falta.length === 1);
    const NOM = { e40: "Española 40", e50: "Española 50", poker: "Póker" };
    const cartas = s.mesa.filter(x => NOM[x]).map(x => NOM[x]);
    const n = nDados();
    const tiposTxt = s.tipos.includes("colores") ? " de colores" : "";
    const dadosTxt = !tieneDados() ? "Sin dados"
      : (n ? ({ 9: "7 a 11 dados", 12: "12+ dados" }[n] || n + (n > 1 ? " dados" : " dado")) + tiposTxt : "")
        + (s.tipos.includes("rol") ? (n ? " + de rol" : "Dados de rol") : "") || "Dados";
    const chips = [["mesa", cartas.join(" + ") || "Sin cartas"], [tieneDados() ? "tipos" : "mesa", dadosTxt],
      ["papel", s.papel ? "Papel y lapicera" : "Sin papel"], ["impresora", s.impresora ? "Impresora" : "Sin impresora"],
      ["jugadores", s.jugadores ? (s.jugadores >= 10 ? "9 o más" : s.jugadores === 1 ? "Solo yo" : s.jugadores + " jugadores") : "Cualquier cantidad"]];
    $("#r").innerHTML = `
      <div class="mesa"><span class="mesa-t">En tu mesa <button class="reini" data-reiniciar>↺ Empezar de nuevo</button></span>${chips.map(([k, t]) =>
        `<button class="chip" data-cambiar="${k}">${t}</button>`).join("")}</div>
      <h2>${si.length ? `Podés jugar ${si.length === 1 ? "a esto" : `a ${si.length} juegos`}` : "Con eso no alcanza todavía"}</h2>
      ${si.length ? "" : `<p class="sub">Mirá abajo qué te falta para cada uno.</p>`}
      <div class="lista">${si.map(([j, e]) => tarjeta(j, e)).join("")}</div>
      ${casi.length ? `<h3>Te falta una sola cosa</h3><div class="lista casi">${casi.map(([j, e]) => tarjeta(j, e)).join("")}</div>` : ""}
      ${tieneDados() && s.tipos.includes("rol") ? `<p class="sub">Todavía no hay juegos para dados de rol: van a ir apareciendo acá.</p>` : ""}
      ${si.length ? `<div class="compartir-fila"><button class="compartir" data-compartir data-titulo="Piltrafa: qué podemos jugar"
        data-texto="Con lo que hay en la mesa podemos jugar a ${si.length} juego${si.length > 1 ? "s" : ""}: ${si.slice(0, 4).map(([j]) => j.nombre).join(", ")}${si.length > 4 ? "…" : ""}. Mirá las reglas acá:"
        data-url="${location.href.split("#")[0] + location.hash}"><picture><source srcset="marca-negativo.svg" media="(prefers-color-scheme: dark)"><img src="marca.svg" alt="" width="22" height="22"></picture>Mandarle esto a los que juegan</button></div>` : ""}
      <button class="grande sec" data-reiniciar>↺ Elegir de nuevo desde cero</button>
      <p class="sug-link">¿Juegan a algo que no está? <a href="sugerir/">Sugerí un juego</a> y lo sumamos.</p>`;
    mostrar("r");
  }

  function todos() {
    $("#todos").innerHTML = `<h2>Todos los juegos</h2><div class="lista">${JUEGOS.map(j => tarjeta(j, null)).join("")}</div>`;
  }

  document.addEventListener("click", e => {
    const b = e.target.closest("button, a[data-ver-todos]");
    if (!b) return;
    if (b.dataset.ir) { s = VACIO(); desdeResultados = false; pregunta("mesa"); }
    else if (b.dataset.v !== undefined && paso) {
      const v = b.dataset.v;
      if (P[paso].multi) {
        s[paso] = s[paso].includes(v) ? s[paso].filter(x => x !== v) : [...s[paso], v];
        pregunta(paso);
      } else {
        s[paso] = paso === "papel" || paso === "impresora" ? v === "1" : (v ? +v : null);
        siguiente();
      }
    }
    else if (b.dataset.seguir !== undefined) siguiente();
    else if (b.dataset.atras !== undefined) {
      const i = PASOS.indexOf(paso);
      if (desdeResultados) resultados(); else if (i > 0) pregunta(PASOS[i - 1]); else mostrar("portada");
    }
    else if (b.dataset.cambiar) { desdeResultados = true; pregunta(b.dataset.cambiar); }
    else if (b.dataset.reiniciar !== undefined) {
      s = VACIO();
      try { localStorage.removeItem(CLAVE); } catch (e) {}
      history.replaceState(null, "", location.pathname); desdeResultados = false; pregunta("mesa");
    }
    else if (b.dataset.verTodos !== undefined) { e.preventDefault(); $("#todos").scrollIntoView({ behavior: "smooth" }); }
  });

  // Instalar como app: Android muestra el botón; en iPhone se explica cómo.
  let aviso = null;
  const standalone = matchMedia("(display-mode: standalone)").matches || navigator.standalone;
  const ios = /iphone|ipad|ipod/i.test(navigator.userAgent);
  const caja = $("#instalar");
  addEventListener("beforeinstallprompt", ev => {
    ev.preventDefault(); aviso = ev;
    caja.innerHTML = `<button class="grande sec" data-instalar>📲 Instalar Piltrafa en el celu</button>`; caja.hidden = false;
    caja.querySelector("[data-instalar]").onclick = async () => { aviso.prompt(); await aviso.userChoice; caja.hidden = true; };
  });
  if (ios && !standalone) {
    caja.innerHTML = `<p class="tip">📲 Para tenerla como app: tocá <b>Compartir</b> y después <b>Agregar a inicio</b>.</p>`; caja.hidden = false;
  }

  todos();
  if (location.hash.includes("m=") && completo()) resultados();
  else if (completo()) {
    // vuelve alguien que ya respondió: se lo saluda con su mesa, sin preguntar de nuevo
    const p = $("#portada .grande");
    p.insertAdjacentHTML("afterend", `<button class="grande sec" data-volver>Ver lo que puedo jugar con mi mesa</button>`);
    $("[data-volver]").onclick = resultados;
  }
})();
