// =====================================================================
//  PILTRAFA · Caja anotador v0.1
//  Caja con tapa corrediza que es anotador de truco (fichas en agujeros)
//  y guarda las tarjetas de reglas Piltrafa (63x88) y, en la versión
//  "completa", también el mazo español.
//
//  Diseño propio de Claude para Piltrafa (dic 2026). Paramétrico:
//  cambiá las medidas de abajo y exportá cada parte con
//    openscad -D 'modelo="completa"' -D 'parte="caja"' -o caja.stl caja-anotador.scad
//  modelo: "completa" | "bolsillo"
//  parte: "caja" | "caja_grabado" | "tapa" | "tapa_relieve" | "fichas" | "armada"
//  Las piezas finales (caja con logo, tapa con relieve) las arma armar.py con manifold3d.
// =====================================================================

include <piltrafa_logo.scad>
use <ArchivoNarrow-Bold.ttf>

modelo = "completa";
parte  = "armada";

// ---------- Contenido (medí tu mazo y tus tarjetas antes de imprimir) ----------
mazo    = [61.5, 95, 16];   // baraja española 50 cartas (Fournier ~61,5x95). Alto: SUPUESTO, medir.
reglas  = [63,   88, 21];   // tarjetas Piltrafa póker 63x88; 21 mm ≈ 60 tarjetas en cartulina de 300 g (Santi 12/12: un mazo entero de reglas).
juego_carta = 1.0;          // aire por lado alrededor de las cartas

// ---------- Construcción ----------
pared  = 3.0;    // paredes laterales (llevan la ranura de la tapa)
piso   = 1.6;
div    = 1.6;    // tabiques
tapa_e = 4.0;    // espesor de la tapa
ala    = 1.4;    // cuánto entra la tapa en cada pared (cola de milano 45°)
hol    = 0.30;   // holgura de la corredera (subir a 0.35-0.4 si queda dura)
relieve = 0.6;   // altura del logo y textos en relieve (cambio de color en esa capa)
grabado = 0.6;   // profundidad de grabados
dedo    = 24;    // agujero en el piso para empujar las cartas desde abajo

// ---------- Fichas (clavijas) ----------
ficha_d   = 3.0;           // vástago
aguj_d    = 3.35;          // agujero en la tapa (3.3 = más apretado)
aguj_prof = 3.0;
ficha_cab = [6.5, 2.4];    // cabeza: diámetro, alto

$fn = 40;
fuente = "Archivo Narrow:style=Bold";

// ---------- Medidas derivadas ----------
P   = max(mazo.z, reglas.z) + 1;                   // profundidad de los bolsillos
Yi  = mazo.y + 2*juego_carta + 2;                  // largo interior (99)
bol_mazo   = [mazo.x + 2*juego_carta, Yi];
bol_reglas = [reglas.x + 2*juego_carta, reglas.y + 2*juego_carta + 0.5];
bandeja    = Yi - bol_reglas.y - div;              // bandejita para las fichas
Xi  = modelo == "completa" ? bol_mazo.x + div + bol_reglas.x : bol_reglas.x;
X   = Xi + 2*pared;
Y   = Yi + 2*pared;
z_tapa = piso + P;
H   = z_tapa + tapa_e;
x_reglas = modelo == "completa" ? pared + bol_mazo.x + div : pared;

echo(str("Caja ", modelo, ": ", X, " x ", Y, " x ", H, " mm  (bandeja fichas ", bandeja, " mm)"));

// Perfil de la tapa (corte X-Z), z=0 en la cara de abajo; ancho interior w
module perfil_tapa(w, extra=0) {
    polygon([
        [-ala - extra, -extra], [w + ala + extra, -extra],
        [w + ala + extra, 0.8 + extra*0.4], [w + extra, 0.8 + ala + extra*0.4],
        [w + extra, tapa_e + 1], [-extra, tapa_e + 1],
        [-extra, 0.8 + ala + extra*0.4], [-ala - extra, 0.8 + extra*0.4]
    ]);
}

module redondeado(x, y, z, r=2) {
    hull() for (i=[r, x-r], j=[r, y-r]) translate([i, j, 0]) cylinder(r=r, h=z);
}

// ======================= CAJA =======================
module caja() {
    difference() {
        redondeado(X, Y, H, 2);
        // bolsillos
        if (modelo == "completa")
            translate([pared, pared, piso]) cube([bol_mazo.x, Yi, P + 1]);
        translate([x_reglas, pared + bandeja + div, piso]) cube([bol_reglas.x, bol_reglas.y, P + 1]);
        // bandeja de fichas (al fondo del lado de las reglas, cerca de la entrada)
        translate([x_reglas, pared, piso]) cube([bol_reglas.x, bandeja, P + 1]);
        // agujeros para empujar las cartas
        if (modelo == "completa")
            translate([pared + bol_mazo.x/2, pared + Yi/2, -1]) cylinder(d=dedo, h=piso + 2, $fn=64);
        translate([x_reglas + bol_reglas.x/2, pared + bandeja + div + bol_reglas.y/2, -1])
            cylinder(d=dedo, h=piso + 2, $fn=64);
        // corredera: ranura con holgura, abierta por el frente
        translate([pared, -1, z_tapa]) rotate([90, 0, 0]) mirror([0, 0, 1])
            linear_extrude(Y - pared + 1) perfil_tapa(Xi, hol);
        // frente rebajado para que entre la tapa
        translate([pared - ala - hol, -1, z_tapa - hol]) cube([Xi + 2*(ala + hol), pared + 2, tapa_e + 2]);
    }
    // tope: lomito en el frente que traba la tapa cerrada
    translate([pared - ala, pared/2, z_tapa - hol]) rotate([0, 90, 0])
        intersection() { cylinder(r=0.5, h=Xi + 2*ala, $fn=24); translate([-1, -1, 0]) cube([1, 2, Xi + 2*ala]); }
}

// ======================= TAPA =======================
L_tapa = Y - pared - 0.4;   // del frente hasta la pared del fondo

module logo_escalado(ancho) {
    s = ancho / (LOGO_BOUNDS[2] - LOGO_BOUNDS[0]);
    scale([s, s]) translate([-(LOGO_BOUNDS[0] + LOGO_BOUNDS[2])/2, -(LOGO_BOUNDS[1] + LOGO_BOUNDS[3])/2]) logo_vertical();
}

module texto(t, tam, esp=1.15) {
    text(t, size=tam, font=fuente, halign="center", valign="center", spacing=esp);
}

// Zona de tanteador: 2 equipos x (malas 0..15 + buenas 1..15)
paso_y = 5.0;
module tanteador(ancho, alto) {
    col = ancho / 4;
    y0 = 9;                                  // primer agujero (el 0 / salida)
    for (eq = [0, 1]) {
        xm = col * (eq*2 + 0.5);
        xb = col * (eq*2 + 1.5);
        // agujeros
        for (i = [0:15]) translate([xm, y0 + i*paso_y, tapa_e - aguj_prof]) cylinder(d=aguj_d, h=aguj_prof + 1, $fn=24);
        for (i = [1:15]) translate([xb, y0 + i*paso_y, tapa_e - aguj_prof]) cylinder(d=aguj_d, h=aguj_prof + 1, $fn=24);
        // marcas de 5 en 5 (grabadas)
        for (k = [1:3]) translate([xm - col*0.42, y0 + (k*5 + 0.5)*paso_y - 0.4, tapa_e - 0.5]) cube([col*1.84, 0.8, 1]);
    }
}

module tanteador_relieve(ancho, alto) {
    col = ancho / 4;
    y0 = 9;
    for (eq = [0, 1]) {
        xm = col * (eq*2 + 0.5);
        xb = col * (eq*2 + 1.5);
        translate([(xm + xb)/2, y0 + 16.4*paso_y, 0]) texto(eq == 0 ? "NOS" : "ELLOS", 4.2, 1.2);
        translate([xm, y0 - 5.2, 0]) texto("M", 3.4);
        translate([xb, y0 - 5.2, 0]) texto("B", 3.4);
        // números 5-10-15 al costado de las malas y buenas
        for (k = [1:3]) {
            translate([xm - col*0.36, y0 + k*5*paso_y, 0]) texto(str(k*5), 2.4, 1);
            translate([xb + col*0.36, y0 + k*5*paso_y, 0]) texto(str(k*5), 2.4, 1);
        }
    }
    // separador entre equipos
    translate([ancho/2 - 0.5, 3, 0]) square([1, y0 + 15*paso_y - 3]);
}

zona = modelo == "completa" ? bol_mazo.x + ala : Xi + ala;   // ancho del tanteador
module tapa() {
    difference() {
        translate([pared, 0, 0]) rotate([90, 0, 0]) mirror([0, 0, 1])
            linear_extrude(L_tapa) intersection() { perfil_tapa(Xi); translate([-ala - 1, 0]) square([Xi + 2*ala + 2, tapa_e]); }
        translate([pared - ala + 1.2, 0, 0]) tanteador(zona - 1.2, L_tapa);
        // canaleta del tope (cara de abajo)
        translate([pared - ala - 1, pared/2, 0]) rotate([0, 90, 0]) cylinder(r=0.65, h=Xi + 2*ala + 2, $fn=24);
        // uñero para abrir
        translate([X/2, -3, tapa_e + 2.2]) scale([1, 1, 0.5]) sphere(d=12, $fn=48);
    }
}
// Grabado del logo en la base (solo bolsillo). Se resta en Python (ver armar.py):
// OpenSCAD 2021 falla con CGAL al restar el logo.
module caja_grabado_2d() { if (modelo == "bolsillo") translate([X/2, Y/2 + 4]) mirror([1, 0]) logo_escalado(44); }
module caja_grabado() { translate([0, 0, -1]) linear_extrude(grabado + 1) caja_grabado_2d(); }
// Relieve de la tapa (segundo color). Se une en Python (ver armar.py).
module tapa_relieve() { translate([0, 0, tapa_e - 0.01]) linear_extrude(relieve) tapa_relieve_2d(); }
module tapa_relieve_2d() {
    {
        translate([pared - ala + 1.2, 0]) tanteador_relieve(zona - 1.2, L_tapa);
        if (modelo == "completa") {
            cx = pared + bol_mazo.x + div + bol_reglas.x/2;
            translate([cx, L_tapa*0.58]) logo_escalado(48);
            translate([cx, L_tapa*0.22]) texto("ANOTADOR", 5, 1.35);
            translate([cx, L_tapa*0.22 - 7]) texto("TRUCO · 15 MALAS + 15 BUENAS", 2.6, 1.1);
        }
    }
}

// ======================= FICHAS =======================
module ficha() {
    cylinder(d=ficha_cab[0], h=ficha_cab[1], $fn=36);
    translate([0, 0, ficha_cab[1]]) cylinder(d=ficha_d, h=aguj_prof - 0.3, $fn=24);
    translate([0, 0, ficha_cab[1] + aguj_prof - 0.3]) cylinder(d1=ficha_d, d2=ficha_d - 0.8, h=0.4, $fn=24);
}
module fichas(n=6) { for (i=[0:n-1]) translate([(i%3)*9, floor(i/3)*9, 0]) ficha(); }

// ======================= SALIDA =======================
if (parte == "caja")   caja();
if (parte == "caja_grabado") caja_grabado();
if (parte == "caja_grabado_2d") caja_grabado_2d();
if (parte == "tapa_relieve_2d") tapa_relieve_2d();
if (parte == "tapa")   tapa();
if (parte == "tapa_relieve") tapa_relieve();
if (parte == "fichas") fichas();
if (parte == "armada") {
    color("#E9E1CF") caja();
    color("#E9E1CF") translate([0, 0, z_tapa]) tapa();
    color("#7A2E1F") translate([0, 0, z_tapa]) tapa_relieve();
    color("#1C2233") for (p = [[0, 4], [2, 9]]) {
        col = (zona - 1.2) / 4;
        translate([pared - ala + 1.2 + col*(p[0] + 0.5), 9 + p[1]*paso_y, z_tapa + tapa_e - aguj_prof + 0.3]) ficha();
    }
}
