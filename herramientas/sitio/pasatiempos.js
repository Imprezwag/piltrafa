// Pasatiempos de Piltrafa: sudokus y sopas de letras que se arman en el navegador, listos para imprimir.
// Cada hoja A4 lleva 2 pasatiempos (se puede cortar al medio, A5). Las soluciones van en la última hoja.
(function () {
  const $ = (s, el = document) => el.querySelector(s);
  const azar = n => Math.floor(Math.random() * n);
  const mezclar = a => { for (let i = a.length - 1; i > 0; i--) { const j = azar(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  // ---------- Sudoku ----------
  const PISTAS = { facil: 40, medio: 32, dificil: 26 };
  function puede(g, i, v) {
    const f = Math.floor(i / 9), c = i % 9, bf = f - f % 3, bc = c - c % 3;
    for (let k = 0; k < 9; k++) {
      if (g[f * 9 + k] === v || g[k * 9 + c] === v) return false;
      if (g[(bf + Math.floor(k / 3)) * 9 + bc + k % 3] === v) return false;
    }
    return true;
  }
  function llenar(g) {
    const i = g.indexOf(0);
    if (i < 0) return true;
    for (const v of mezclar([1, 2, 3, 4, 5, 6, 7, 8, 9])) {
      if (puede(g, i, v)) { g[i] = v; if (llenar(g)) return true; g[i] = 0; }
    }
    return false;
  }
  function contar(g, tope) {
    // cuenta soluciones hasta "tope" (para saber si es única); elige la celda con menos opciones
    let mejor = -1, ops = null;
    for (let i = 0; i < 81; i++) if (!g[i]) {
      const o = []; for (let v = 1; v <= 9; v++) if (puede(g, i, v)) o.push(v);
      if (!o.length) return 0;
      if (!ops || o.length < ops.length) { mejor = i; ops = o; if (o.length === 1) break; }
    }
    if (mejor < 0) return 1;
    let n = 0;
    for (const v of ops) { g[mejor] = v; n += contar(g, tope - n); if (n >= tope) break; }
    g[mejor] = 0;
    return n;
  }
  function sudoku(nivel) {
    const sol = Array(81).fill(0); llenar(sol);
    const p = sol.slice();
    let quedan = 81;
    for (const i of mezclar([...Array(81).keys()])) {
      if (quedan <= PISTAS[nivel]) break;
      const v = p[i]; p[i] = 0;
      if (contar(p.slice(), 2) !== 1) p[i] = v; else quedan--;
    }
    return { tipo: "sudoku", nivel, p, sol };
  }
  function htmlSudoku(s, conSol) {
    const celdas = (conSol ? s.sol : s.p).map((v, i) =>
      `<span class="${conSol && !s.p[i] ? "sol" : ""}">${v || ""}</span>`).join("");
    return `<div class="sdk">${celdas}</div>`;
  }

  // ---------- Sopa de letras ----------
  const TEMAS = {
    "Juegos de mesa": ["TRUCO", "ESCOBA", "CHINCHON", "GENERALA", "POKER", "JODETE", "DESCONFIO", "CANASTA", "LOBA", "AHORCADO", "DADOS", "MAZO", "NAIPE", "ENVIDO", "COMODIN"],
    "Comidas": ["MILANESA", "EMPANADA", "ASADO", "NOQUIS", "LOCRO", "PIZZA", "FAINA", "CHORIPAN", "ALFAJOR", "MEDIALUNA", "TORTA", "PURE", "TARTA", "GUISO", "FLAN"],
    "Animales": ["CARPINCHO", "HORNERO", "PUMA", "YACARE", "TERO", "BALLENA", "PINGUINO", "ZORRO", "VIZCACHA", "LORO", "CABALLO", "VACA", "GATO", "PERRO", "TATU"],
    "En la casa": ["MESA", "SILLA", "HELADERA", "TERMO", "PAVA", "ESCOBA", "CUCHARA", "VENTANA", "PUERTA", "ALMOHADA", "LAMPARA", "ESPEJO", "SILLON", "TAZA", "PLATO"],
    "Deportes": ["FUTBOL", "TENIS", "PADEL", "HOCKEY", "RUGBY", "BASQUET", "VOLEY", "NATACION", "BOXEO", "AJEDREZ", "PATO", "CICLISMO", "GOLF", "REMO", "ESGRIMA"],
    "Países": ["ARGENTINA", "URUGUAY", "CHILE", "BRASIL", "PARAGUAY", "BOLIVIA", "PERU", "MEXICO", "ESPAÑA", "ITALIA", "JAPON", "CANADA", "EGIPTO", "INDIA", "GRECIA"],
  };
  const NIVEL_SOPA = { facil: { lado: 11, n: 8, dirs: [[0, 1], [1, 0]] },
    medio: { lado: 13, n: 10, dirs: [[0, 1], [1, 0], [1, 1], [-1, 1]] },
    dificil: { lado: 15, n: 12, dirs: [[0, 1], [1, 0], [1, 1], [-1, 1], [0, -1], [-1, 0], [-1, -1], [1, -1]] } };
  const LETRAS = "AAAAABCDEEEEEFGHIIIJLLMNNÑOOOOPQRRSSSTTUUVYZ";
  const limpiar = w => w.toUpperCase().normalize("NFD").replace(/Ñ/g, "Ñ").replace(/[̀-ͯ]/g, "").replace(/[^A-ZÑ]/g, "");
  function sopa(nivel, tema, propias) {
    const cfg = NIVEL_SOPA[nivel];
    let base = propias.length ? propias : TEMAS[tema];
    base = base.map(limpiar).filter(w => w.length >= 3 && w.length <= cfg.lado);
    let mejor = null;
    for (let intento = 0; intento < 40; intento++) {
      const g = Array(cfg.lado * cfg.lado).fill(""), puestas = [], marcas = new Set();
      for (const w of mezclar(base.slice())) {
        if (puestas.length >= cfg.n) break;
        let ok = false;
        for (let t = 0; t < 200 && !ok; t++) {
          const [df, dc] = cfg.dirs[azar(cfg.dirs.length)], f0 = azar(cfg.lado), c0 = azar(cfg.lado);
          const pos = [...w].map((_, k) => [f0 + df * k, c0 + dc * k]);
          if (pos.some(([f, c]) => f < 0 || c < 0 || f >= cfg.lado || c >= cfg.lado)) continue;
          if (pos.some(([f, c], k) => g[f * cfg.lado + c] && g[f * cfg.lado + c] !== w[k])) continue;
          pos.forEach(([f, c], k) => { g[f * cfg.lado + c] = w[k]; marcas.add(f * cfg.lado + c); });
          puestas.push(w); ok = true;
        }
      }
      if (!mejor || puestas.length > mejor.puestas.length) mejor = { g, marcas, puestas };
      if (puestas.length >= Math.min(cfg.n, base.length)) break;
    }
    if (!mejor || !mejor.puestas.length) return null;
    const { g, marcas, puestas } = mejor;
    for (let i = 0; i < g.length; i++) if (!g[i]) g[i] = LETRAS[azar(LETRAS.length)];
    return { tipo: "sopa", nivel, tema: propias.length ? "Tus palabras" : tema, lado: cfg.lado, g, marcas, palabras: puestas.sort() };
  }
  function htmlSopa(s, conSol) {
    const celdas = s.g.map((l, i) => `<span class="${conSol && s.marcas.has(i) ? "sol" : ""}">${l}</span>`).join("");
    return `<div class="sopa" style="--lado:${s.lado}">${celdas}</div>` +
      (conSol ? "" : `<p class="palabras">${s.palabras.join(" · ")}</p>`);
  }

  // ---------- armado ----------
  const NIVEL_TXT = { facil: "Fácil", medio: "Medio", dificil: "Difícil" };
  let lote = [];
  function armar() {
    const f = new FormData($("#pt-form"));
    const tipo = f.get("tipo"), nivel = f.get("nivel"), hojas = +f.get("hojas"), tema = f.get("tema");
    const propias = (f.get("propias") || "").split(/[,;\n]+/).map(x => x.trim()).filter(Boolean);
    lote = [];
    for (let i = 0; i < hojas * 2; i++) {
      const t = tipo === "mezcla" ? (i % 2 ? "sopa" : "sudoku") : tipo;
      const x = t === "sudoku" ? sudoku(nivel) : sopa(nivel, tema, propias);
      if (x) lote.push(x);
    }
    pintar();
  }
  function bloque(x, n, conSol) {
    const tit = x.tipo === "sudoku" ? "Sudoku" : `Sopa de letras · ${x.tema}`;
    return `<section class="pt-bloque${conSol ? " chico" : ""}">
      <header><b>${tit}</b><span>${NIVEL_TXT[x.nivel]} · Nº ${n}</span></header>
      ${x.tipo === "sudoku" ? htmlSudoku(x, conSol) : htmlSopa(x, conSol)}
      ${conSol ? "" : `<footer><img src="../marca.svg" alt="">Piltrafa · pasatiempos · ${location.host}${location.pathname}</footer>`}
    </section>`;
  }
  function pintar() {
    const hojas = [];
    for (let i = 0; i < lote.length; i += 2)
      hojas.push(`<div class="pt-hoja">${lote.slice(i, i + 2).map((x, k) => bloque(x, i + k + 1, false)).join("")}</div>`);
    hojas.push(`<div class="pt-hoja soluciones"><h2>Soluciones</h2><div class="pt-sols">${lote.map((x, k) => bloque(x, k + 1, true)).join("")}</div></div>`);
    $("#pt-salida").innerHTML = hojas.join("");
  }

  const form = $("#pt-form");
  const sync = () => {
    const tipo = new FormData(form).get("tipo");
    $("#pt-tema").hidden = tipo === "sudoku";
  };
  form.addEventListener("change", () => { sync(); armar(); });
  form.addEventListener("submit", e => { e.preventDefault(); armar(); });
  $("#pt-imprimir").addEventListener("click", () => print());
  $("#pt-tema select").innerHTML = Object.keys(TEMAS).map(t => `<option>${t}</option>`).join("");
  sync(); armar();
})();
