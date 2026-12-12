// "Sugerí un juego": formulario guiado que arma las reglas con la misma estructura que
// juegos/_plantilla/reglas.md, para pasarlas a una ficha sin reescribir. No guarda nada en
// ningún servidor: el texto se manda por WhatsApp, por el menú de compartir, se copia o se abre
// como issue en GitHub. El borrador queda en este navegador (localStorage) hasta que lo borres.
(function () {
  const CLAVE = "piltrafa-sugerir-v1";
  const REPO = "https://github.com/Imprezwag/piltrafa/issues/new";
  const f = document.getElementById("sug");
  const $ = s => f.querySelector(s);
  const salida = document.getElementById("sug-salida");

  // Material: valor → [texto para leer, código del sitio]
  const MAT = {
    esp40: ["Mazo español de 40", "espanola40"], esp50: ["Mazo español de 50 (con 8, 9 y comodines)", "espanola50"],
    poker: ["Mazo de póker", "poker"], d6: ["Dados comunes de 6 caras", ""], colores: ["Dados de colores", ""],
    rol: ["Dados de rol (d4, d8, d10, d12, d20)", ""], papel: ["Papel y lapicera", ""],
    fichas: ["Fichas, porotos o monedas", ""], tablero: ["Tablero o algo para dibujar", ""],
  };

  function leer() {
    const d = Object.fromEntries(new FormData(f).entries());
    d.material = [...f.querySelectorAll('input[name="material"]:checked')].map(i => i.value);
    return d;
  }
  function guardar() { try { localStorage.setItem(CLAVE, JSON.stringify(leer())); } catch (e) {} }
  function cargar() {
    let d; try { d = JSON.parse(localStorage.getItem(CLAVE) || "null"); } catch (e) {}
    if (!d) return;
    for (const [k, v] of Object.entries(d)) {
      if (k === "material") f.querySelectorAll('input[name="material"]').forEach(i => { i.checked = v.includes(i.value); });
      else { const el = f.elements[k]; if (el && el.type !== "checkbox") el.value = v; }
    }
  }
  function ver() { $("#cuantos-d6").hidden = !$('input[value="d6"]').checked; }

  const lim = t => (t || "").trim();
  const sec = (titulo, t) => lim(t) ? `\n## ${titulo}\n${lim(t)}\n` : "";

  function texto() {
    const d = leer();
    const mat = d.material.map(m => m === "d6" && d.d6 ? `${d.d6} ${MAT.d6[0].toLowerCase()}` : MAT[m][0]);
    if (lim(d.otro)) mat.push(lim(d.otro));
    const jug = d.jmin && d.jmax && d.jmin !== d.jmax ? `${d.jmin} a ${d.jmax}` : (d.jmin || d.jmax || "");
    const mazos = d.material.map(m => MAT[m][1]).filter(Boolean);
    const meta = [`mazo=${mazos.join("|") || "-"}`, `dados=${d.material.includes("d6") ? (d.d6 || "?") : 0}`,
      `papel=${d.material.includes("papel") ? "si" : "no"}`, `jugadores=${jug.replace(" a ", "-") || "?"}`];
    if (d.material.includes("colores")) meta.push("colores=si");
    return `# ${lim(d.nombre) || "(sin nombre)"} · reglas sugeridas para Piltrafa
> ${lim(d.linea) || "(qué tipo de juego es)"}
> Origen: ${d.origen || "-"}${lim(d.quien) ? ` · Lo manda: ${lim(d.quien)}` : ""}

| Ficha | |
|---|---|
| Jugadores | ${jug || "-"} |
| Duración | ${lim(d.duracion) || "-"} |
| Edad | ${lim(d.edad) || "-"} |
| Material | ${mat.join(", ") || "-"} |
${sec("1. Objetivo y preparación", [lim(d.objetivo), lim(d.prep)].filter(Boolean).join("\n\n"))}${sec("2. Desarrollo del turno", d.turno)}${sec("3. Puntuación / cartas / acciones", d.puntos)}${sec("4. Fin de la partida", d.fin)}${sec("5. Variantes y reglas opcionales", d.variantes)}${sec("Notas", d.notas)}
<!-- piltrafa: ${meta.join(" · ")} -->`;
  }

  function faltan() {
    const req = [["nombre", "el nombre"], ["objetivo", "el objetivo"], ["turno", "cómo se juega un turno"], ["fin", "cómo se gana"]];
    const no = req.filter(([k]) => !lim(f.elements[k].value)).map(([, t]) => t);
    if (!leer().material.length && !lim(f.elements.otro.value)) no.unshift("qué se necesita");
    return no;
  }

  function armar() {
    const no = faltan();
    const t = texto();
    const ped = `Hola! Te mando un juego para Piltrafa (${location.origin + location.pathname.replace(/sugerir\/?$/, "")}):\n\n`;
    const wa = "https://wa.me/?text=" + encodeURIComponent(ped + t);
    let gh = REPO + "?labels=sugerencia&title=" + encodeURIComponent("Juego sugerido: " + (lim(f.elements.nombre.value) || "sin nombre"))
      + "&body=" + encodeURIComponent(t);
    const largo = gh.length > 7500;
    if (largo) gh = REPO + "?labels=sugerencia&title=" + encodeURIComponent("Juego sugerido: " + lim(f.elements.nombre.value))
      + "&body=" + encodeURIComponent("(Pegá acá el texto que copiaste en Piltrafa)");
    salida.hidden = false;
    salida.innerHTML = `
      <h2>Así queda</h2>
      ${no.length ? `<p class="aviso-falta">Falta ${no.join(", ")}. Lo podés mandar igual, pero así se entiende mejor.</p>` : ""}
      <pre class="sug-pre">${t.replace(/[&<>]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]))}</pre>
      <p class="sub">Mandáselo a quien te pasó Piltrafa. No se guarda en ningún lado hasta que lo mandes.</p>
      <a class="grande" href="${wa}" target="_blank" rel="noopener">Mandar por WhatsApp</a>
      ${navigator.share ? `<button type="button" class="grande sec" data-sug-compartir>Mandar por otra app</button>` : ""}
      <button type="button" class="grande sec" data-sug-copiar>Copiar el texto</button>
      <a class="discreto" href="${gh}" target="_blank" rel="noopener">¿Tenés GitHub? Dejalo como sugerencia en el repo${largo ? " (copiá el texto primero y pegalo ahí)" : ""}</a>`;
    salida.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  f.addEventListener("input", () => { ver(); guardar(); });
  f.addEventListener("submit", e => { e.preventDefault(); armar(); });
  document.addEventListener("click", async e => {
    const b = e.target.closest("[data-sug-copiar], [data-sug-compartir], [data-sug-borrar]");
    if (!b) return;
    if (b.dataset.sugBorrar !== undefined) {
      f.reset(); ver(); salida.hidden = true; try { localStorage.removeItem(CLAVE); } catch (err) {}
      window.scrollTo({ top: 0, behavior: "smooth" });
    } else if (b.dataset.sugCopiar !== undefined) {
      try { await navigator.clipboard.writeText(texto()); b.textContent = "¡Copiado!"; }
      catch (err) { b.textContent = "No se pudo copiar: seleccioná el texto de arriba"; }
    } else {
      try { await navigator.share({ title: "Juego para Piltrafa", text: texto() }); } catch (err) {}
    }
  });
  cargar(); ver();
})();
