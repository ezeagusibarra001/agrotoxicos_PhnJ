#!/usr/bin/env python3
"""
06_figuras_estructurales.py — Figuras estructurales y sesión para la DEMO.

Genera, con PyMOL:

  * fig5_sitio_activo.png — el sitio activo completo PhnJ+PhnI con el
    glifosato acoplado y, superpuesto, el producto cristalográfico (I9X) en
    su posición experimental. Es la figura que muestra de un vistazo que el
    docking cae donde tiene que caer.

  * fig6_superposicion_candidatos.png — los cinco modelos superpuestos sobre
    la estructura experimental, con los residuos del sitio en varillas.

  * demo_sitio_activo.pse — sesión de PyMOL lista para abrir y rotar en la
    exposición oral.

Uso:
    ./.venv/bin/python scripts/06_figuras_estructurales.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIR_MOD = RAIZ / "results" / "modelos"
DIR_DOCK = RAIZ / "results" / "docking"
DIR_LIG = RAIZ / "data" / "ligand"
DIR_FIG = RAIZ / "figures"
DIR_DEMO = RAIZ / "demo"

#: Residuos de PhnJ que contactan el producto en la estructura experimental.
SITIO_PHNJ = [45, 46, 47, 48, 49, 50, 51, 107, 108, 124, 125, 126,
              187, 206, 207, 208, 209]
#: Residuos de PhnI que completan el sitio.
SITIO_PHNI = [325, 328, 331, 333]


def mejor_pose_a_pdb(receptor_stem: str, destino: Path) -> Path | None:
    """Extrae el modo 1 del mejor .pdbqt de salida y lo pasa a PDB."""
    candidatos = sorted(DIR_DOCK.glob(f"glifosato_{receptor_stem}_s*.pdbqt"))
    if not candidatos:
        print(f"  ! no hay salidas de docking para {receptor_stem}")
        return None
    mejor, mejor_af = None, 1e9
    for c in candidatos:
        for linea in c.read_text().splitlines():
            if linea.startswith("REMARK VINA RESULT"):
                af = float(linea.split()[3])
                if af < mejor_af:
                    mejor_af, mejor = af, c
                break
    if mejor is None:
        return None
    # primer MODEL del archivo elegido
    lineas, dentro = [], False
    for linea in mejor.read_text().splitlines():
        if linea.startswith("MODEL"):
            dentro = True if not lineas else False
            continue
        if linea.startswith("ENDMDL"):
            break
        if dentro and linea.startswith(("ATOM", "HETATM")):
            lineas.append(linea)
    tmp = destino.with_suffix(".pdbqt")
    tmp.write_text("\n".join(lineas) + "\n")
    subprocess.run(["obabel", str(tmp), "-O", str(destino)],
                   capture_output=True, text=True)
    tmp.unlink(missing_ok=True)
    print(f"  mejor pose de {receptor_stem}: {mejor_af:.2f} kcal/mol -> "
          f"{destino.name}")
    return destino if destino.exists() else None


GUION = r"""
from pymol import cmd
cmd.set("ray_opaque_background", 0)
cmd.set("orthoscopic", 1)
cmd.set("ray_shadows", 0)
cmd.set("antialias", 2)
cmd.set("hide_hydrogens", 1)
cmd.hide("everything", "hydro")
cmd.set("cartoon_transparency", 0.15)
cmd.set("stick_radius", 0.13)
cmd.bg_color("white")

# ---------- Figura 5: sitio activo con glifosato acoplado ----------
cmd.load("{sitio}", "complejo")
cmd.load("{glifo}", "glifosato")
cmd.load("{i9x}", "producto_cristal")

cmd.hide("everything")
cmd.show("cartoon", "complejo")
cmd.color("grey80", "complejo and chain D")
cmd.color("palecyan", "complejo and chain C")

sitio_j = "complejo and chain D and resi {res_j}"
sitio_i = "complejo and chain C and resi {res_i}"
cmd.show("sticks", sitio_j + " and not (name C+N+O)")
cmd.show("sticks", sitio_i + " and not (name C+N+O)")
cmd.color("deepteal", sitio_j + " and elem C")
cmd.color("lightblue", sitio_i + " and elem C")

cmd.show("spheres", "complejo and resn ZN")
cmd.color("grey40", "complejo and resn ZN")
cmd.set("sphere_scale", 0.35, "complejo and resn ZN")

cmd.show("sticks", "glifosato")
cmd.color("firebrick", "glifosato and elem C")
cmd.show("sticks", "producto_cristal")
cmd.color("yelloworange", "producto_cristal and elem C")
cmd.set("stick_radius", 0.09, "producto_cristal")
cmd.set("stick_transparency", 0.35, "producto_cristal")

cmd.util.cnc("glifosato")
cmd.orient("glifosato")
cmd.zoom("glifosato", 10)
cmd.turn("y", 12)
cmd.ray(1800, 1350)
cmd.png("{fig5}", dpi=200)

# sesión para la demo
cmd.save("{pse}")

# ---------- Figura 6: superposición de los candidatos ----------
cmd.delete("all")
cmd.load("{molde}", "experimental")
"""


def main() -> int:
    DIR_FIG.mkdir(parents=True, exist_ok=True)
    DIR_DEMO.mkdir(parents=True, exist_ok=True)
    tmp = DIR_DOCK / "poses"
    tmp.mkdir(exist_ok=True)

    print("=" * 74)
    print("FIGURAS ESTRUCTURALES")
    print("=" * 74)

    print("\n[1/3] Extrayendo las mejores poses de glifosato")
    pose_chldo = mejor_pose_a_pdb(
        "CHLDO_WP_003507325_1_modelo_sitio_completo",
        tmp / "glifosato_CHLDO_sitio_completo.pdb")
    if pose_chldo is None:
        print("  ! sin poses; corré antes scripts/05_docking_glifosato.py")
        return 1

    sitio = DIR_MOD / "CHLDO_WP_003507325_1_modelo_sitio_completo.pdb"
    i9x = DIR_LIG / "I9X_cristalografico.pdb"
    molde = DIR_MOD / "molde_7Z15_D.pdb"

    print("\n[2/3] Renderizando con PyMOL")
    guion = GUION.format(
        sitio=sitio, glifo=pose_chldo, i9x=i9x, molde=molde,
        res_j="+".join(map(str, SITIO_PHNJ)),
        res_i="+".join(map(str, SITIO_PHNI)),
        fig5=DIR_FIG / "fig5_sitio_activo.png",
        pse=DIR_DEMO / "demo_sitio_activo.pse")

    # superposición de los cinco candidatos
    extra = []
    for p in sorted(DIR_MOD.glob("*_modelo.pdb")):
        nombre = p.stem.replace("_modelo", "")
        extra.append(f'cmd.load("{p}", "{nombre}")')
        extra.append(f'cmd.align("{nombre}", "experimental")')
    guion += "\n".join(extra) + r"""
cmd.hide("everything")
cmd.show("cartoon")
cmd.color("grey70", "experimental")
colores = ["skyblue", "salmon", "palegreen", "wheat", "violet"]
objs = [o for o in cmd.get_object_list() if o != "experimental"]
for o, c in zip(objs, colores):
    cmd.color(c, o)
cmd.show("sticks", "experimental and resi {res_j} and not (name C+N+O)")
cmd.color("firebrick", "experimental and resi {res_j} and elem C")
cmd.orient("experimental")
cmd.ray(1800, 1350)
cmd.png("{fig6}", dpi=200)
""".format(res_j="+".join(map(str, SITIO_PHNJ)),
           fig6=DIR_FIG / "fig6_superposicion_candidatos.png")

    guion_path = DIR_DOCK / "pymol_figuras.py"
    guion_path.write_text(guion)
    res = subprocess.run(["pymol", "-cq", str(guion_path)],
                         capture_output=True, text=True)
    if res.returncode != 0:
        print("ERROR en PyMOL:\n", res.stderr[:2000], file=sys.stderr)
        return 1
    if res.stdout.strip():
        print("  ", res.stdout.strip()[:600])

    print("\n[3/3] Salidas")
    for f in ("fig5_sitio_activo.png", "fig6_superposicion_candidatos.png"):
        p = DIR_FIG / f
        print(f"  {'OK ' if p.exists() else '!! '}{f} "
              f"({p.stat().st_size//1024 if p.exists() else 0} KB)")
    pse = DIR_DEMO / "demo_sitio_activo.pse"
    print(f"  {'OK ' if pse.exists() else '!! '}demo/demo_sitio_activo.pse")
    return 0


if __name__ == "__main__":
    sys.exit(main())
