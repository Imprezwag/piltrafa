// =====================================================================
//  PILTRAFA · Dadito clic v0.1
//  Dado fijo de 25 mm con un switch mecánico de teclado (Cherry MX o
//  compatible: Gateron, Outemu, Akko...). La cara de arriba es la tecla:
//  el 3 de la marca, despintado y rayado. Para clickear sin pensar.
//
//  Diseño propio de Claude para Piltrafa (dic 2026).
//  parte: "cuerpo" | "tecla" | "armado"
//  openscad -D 'parte="cuerpo"' -o dadito-cuerpo.stl dadito-clic.scad
// =====================================================================

include <qr_indice.scad>   // QR al índice (generado por qr_a_scad.py desde estilo.py)

parte = "armado";

D      = 25;     // lado del dado
r_canto = 3.2;   // redondeo de cantos
pared  = 2.0;
piso   = 1.6;

// Switch MX (medidas estándar de la industria)
mx_corte   = 14.0;   // agujero de placa (14,0; si el switch baila, 13,9)
mx_placa   = 1.5;    // espesor de placa donde trancan las pestañas
mx_arriba  = 11.6;   // del borde de placa a la punta del vástago
mx_abajo   = 8.3;    // cuerpo (5,0) + patitas (3,3) debajo de la placa
mx_hueco   = 15.8;   // lugar para que abran las pestañas

// Tecla
hol_tecla  = 0.45;   // aire alrededor de la tecla
techo      = 2.0;    // espesor de la cara de la tecla
falda      = 5.5;    // alto de la pollera de la tecla
cruz_l     = 4.15;   // cruz del vástago: largo (ajustar 4,1-4,2 según impresora)
cruz_a     = 1.35;   //                    ancho de cada brazo (1,3-1,4)
cruz_prof  = 3.8;
hundida    = 0.8;    // la tecla queda 0,8 mm por debajo del borde

qr_lado = 18;    // lado del QR en la base (29 módulos → 0,62 mm cada uno; la cara plana mide 18,6)
qr_prof = 0.6;   // grabado: 3 capas de 0,2 → cambio de color en z = 0,6
pip_d   = 4.4;
pip_pro = 0.9;
$fn = 48;

placa_top = D - hundida - techo - mx_arriba;   // z del borde de la placa
lado_tecla = D - 2*pared - 2*hol_tecla;

echo(str("Placa a z=", placa_top, " · lugar abajo=", placa_top - mx_placa - piso, " (necesita ", mx_abajo - mx_placa, ")"));

module cubo_redondeado(s, r) {
    hull() for (x=[r, s-r], y=[r, s-r], z=[r, s-r]) translate([x, y, z]) sphere(r=r, $fn=24);
}

// posiciones de pips en una cara de lado s, centrada en 0
function pips(n, s) = let(a = s*0.27)
    n == 1 ? [[0,0]] :
    n == 2 ? [[-a,-a],[a,a]] :
    n == 3 ? [[-a,a],[0,0],[a,-a]] :
    n == 4 ? [[-a,-a],[a,-a],[-a,a],[a,a]] :
    n == 5 ? [[-a,-a],[a,-a],[-a,a],[a,a],[0,0]] :
             [[-a,-a],[a,-a],[-a,0],[a,0],[-a,a],[a,a]];

module cara(n, s=D) { for (p = pips(n, s)) translate([p[0], p[1], -pip_pro]) cylinder(d=pip_d, h=pip_pro + 1); }

module cuerpo() {
    difference() {
        cubo_redondeado(D, r_canto);
        // lugar de la tecla (arriba)
        translate([pared, pared, placa_top]) cube([D - 2*pared, D - 2*pared, D]);
        // agujero de placa
        translate([(D - mx_corte)/2, (D - mx_corte)/2, placa_top - mx_placa - 1]) cube([mx_corte, mx_corte, mx_placa + 2]);
        // lugar del cuerpo del switch y las pestañas
        translate([(D - mx_hueco)/2, (D - mx_hueco)/2, piso]) cube([mx_hueco, mx_hueco, placa_top - mx_placa - piso]);
        // base: QR al índice de Piltrafa (en el lugar del 4), espejado porque se mira desde abajo
        translate([D/2 + qr_lado/2, D/2 - qr_lado/2, -1]) mirror([1, 0, 0])
            linear_extrude(qr_prof + 1) scale(qr_lado / QR_N) qr_indice();
        // costados 1-2-6-5
        translate([D/2, 0, D*0.45]) rotate([90, 0, 0]) cara(1, D*0.8);
        translate([D, D/2, D*0.45]) rotate([0, 90, 0]) rotate([0, 0, 90]) cara(2, D*0.8);
        translate([D/2, D, D*0.45]) rotate([-90, 0, 0]) cara(6, D*0.8);
        translate([0, D/2, D*0.45]) rotate([0, -90, 0]) rotate([0, 0, 90]) cara(5, D*0.8);
    }
}

// El 3 de la marca: pip del medio despintado (media luna tapada) y tres rayitas
module tres_carcomido() {
    a = lado_tecla * 0.27;
    difference() {
        union() for (p = [[-a, a], [0, 0], [a, -a]]) translate(p) circle(d=pip_d);
        // despintado del pip central (forma de la marca, escalada)
        translate([-0.2, -0.6]) polygon([[1.9,-1.0],[0.9,-0.2],[1.2,0.5],[0.3,0.9],[0.4,1.5],[-0.4,1.8],[-0.6,2.7],[2.6,2.7]]*1.0);
    }
    // rayitas (grabadas finitas, 0,6 mm)
    for (s = [[[-a-1.5, -a+1.8], [-a+1.3, -a+0.6]], [[a-2.4, a+1.4], [a+0.6, a+0.3]], [[a+1.6, a-1.4], [a+3.0, a-1.9]]])
        hull() { translate(s[0]) circle(d=0.6, $fn=12); translate(s[1]) circle(d=0.6, $fn=12); }
}

module tecla() {
    // se imprime con la cara hacia la cama: acá z=0 es la cara de arriba
    difference() {
        union() {
            // cara + pollera hueca
            difference() {
                hull() for (x=[1.2, lado_tecla-1.2], y=[1.2, lado_tecla-1.2]) translate([x, y, 0]) {
                    cylinder(r=1.2, h=techo + falda, $fn=24);
                }
                translate([1.6, 1.6, techo]) cube([lado_tecla - 3.2, lado_tecla - 3.2, falda + 1]);
            }
            // portavástago
            translate([lado_tecla/2, lado_tecla/2, 0]) cylinder(d=5.6, h=techo + cruz_prof);
        }
        // cruz MX
        translate([lado_tecla/2, lado_tecla/2, techo + 0.01]) {
            translate([-cruz_l/2, -cruz_a/2, 0]) cube([cruz_l, cruz_a, cruz_prof + 1]);
            translate([-cruz_a/2, -cruz_l/2, 0]) cube([cruz_a, cruz_l, cruz_prof + 1]);
        }
        // el 3 carcomido, grabado en la cara (espejado porque se imprime boca abajo)
        translate([lado_tecla/2, lado_tecla/2, -0.01]) mirror([1, 0, 0]) linear_extrude(pip_pro) tres_carcomido();
    }
}

if (parte == "cuerpo") cuerpo();
if (parte == "tecla")  tecla();
if (parte == "armado") {
    color("#E9E1CF") cuerpo();
    color("#7A2E1F") translate([pared + hol_tecla, pared + hol_tecla, D - hundida]) mirror([0, 0, 1]) tecla();
}
