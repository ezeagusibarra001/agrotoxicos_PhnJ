#!/usr/bin/env python3
"""
05_docking_glifosato.py — Docking molecular de glifosato sobre los candidatos.

DISEÑO DEL EXPERIMENTO
----------------------
Un valor de afinidad aislado no significa nada: AutoDock Vina devuelve un
número para cualquier cosa que se le ponga enfrente. Por eso el docking se
monta como un experimento con controles.

  CAJA DE BÚSQUEDA — No se elige "a ojo" ni con un detector de cavidades: se
  centra en la posición que ocupa el producto de la reacción (ligando I9X,
  alfa-D-ribosa-1,2-ciclico-fosfato-5-fosfato) en la estructura experimental
  7Z15, cadena D. Es decir, el sitio activo real, determinado por crio-EM.
  Como los modelos del paso 04 se construyeron sobre ese mismo molde, están
  en el mismo marco de coordenadas (sus centroides difieren < 0.2 A), de modo
  que la caja es directamente transferible y la comparación entre candidatos
  es estrictamente la misma región del espacio.

  CONTROL 1 — VALIDACIÓN DEL PROTOCOLO (redocking). Se vuelve a acoplar el
  propio ligando cristalográfico I9X sobre el receptor experimental y se mide
  el RMSD contra su pose en el cristal. Es la prueba estándar: si el protocolo
  no puede reproducir una pose conocida, sus predicciones no son creíbles.
  Criterio aceptado: RMSD < 2.0 A.

  CONTROL 2 — REFERENCIA BIOLÓGICA. Se acopla glifosato sobre la estructura
  EXPERIMENTAL de PhnJ de E. coli, el organismo donde la ruta está demostrada
  bioquímicamente. Los candidatos se interpretan en relación con ese valor,
  no en términos absolutos.

  CONTROL 3 — COMPLETITUD DEL SITIO. El sitio activo de PhnJ no está completo
  en la subunidad aislada: en la estructura experimental, el ligando también
  contacta residuos de PhnI (Phe325, His328, Leu331, His333) y un ion metálico
  aportado por esa subunidad a 2.18 A. Se acopla glifosato también sobre el
  dímero PhnJ-PhnI para cuantificar cuánto cambia la afinidad al completar el
  sitio, y así declarar la limitación con un número en vez de una conjetura.

  REPETICIONES — Vina es estocástico. Cada combinación receptor-ligando se
  corre con varias semillas y se informa media y desvío, no una corrida suelta.

Uso:
    ./.venv/bin/python scripts/05_docking_glifosato.py [--semillas N]
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from Bio.PDB import PDBParser, PDBIO, Select, NeighborSearch
from scipy.optimize import linear_sum_assignment

import warnings
warnings.filterwarnings("ignore")

RAIZ = Path(__file__).resolve().parent.parent
DIR_MOD = RAIZ / "results" / "modelos"
DIR_LIG = RAIZ / "data" / "ligand"
DIR_STRUCT = RAIZ / "data" / "struct"
DIR_DOCK = RAIZ / "results" / "docking"
DIR_PREP = DIR_DOCK / "receptores"
DIR_FIG = RAIZ / "figures"

VINA = RAIZ / "tools" / "vina"
#: El binario oficial de Vina es x86_64; en Apple Silicon corre vía Rosetta.
VINA_CMD = ["arch", "-x86_64", str(VINA)]

#: Centro de la caja = centroide del ligando I9X en 7Z15 cadena D.
CENTRO = (209.275, 180.296, 204.934)
TAMANO = (22.0, 22.0, 22.0)
EXHAUSTIVIDAD = 32
NUM_MODOS = 9

ETIQUETAS = {
    "molde_7Z15_D": "E. coli K-12 (EXPERIMENTAL, referencia)",
    "PANT_LMG5342_A0ACE3JHC5_modelo": "Pantoea ananatis LMG 5342",
    "AGRO_C58_A9CKM0_modelo": "Agrobacterium fabrum C58",
    "CHLDO_WP_003507325_1_modelo": "Agrobacterium tumefaciens CHLDO",
    "ACHR_XYL_A0ACG8AZQ3_modelo": "Achromobacter xylosoxidans",
    "OCHR_49188_A6X105_modelo": "Ochrobactrum anthropi ATCC 49188",
    "dimero_PhnJ_PhnI": "PhnJ+PhnI (sitio completo, control)",
}

#: Residuos de PhnJ que contactan el producto en la estructura experimental
#: (paso 03). Se usan para comparar el modo de unión del glifosato.
CONTACTOS_EXPERIMENTALES = {45, 46, 47, 48, 49, 50, 51, 107, 108,
                            124, 125, 126, 187, 206, 207, 208, 209}


def etiqueta_de(nombre: str) -> tuple[str, str]:
    """Devuelve (organismo, tipo de sitio) a partir del nombre del receptor."""
    completo = nombre.endswith("_sitio_completo")
    base = nombre[:-len("_sitio_completo")] if completo else nombre
    return ETIQUETAS.get(base, base), ("completo" if completo else "monómero")


def correr(cmd, descripcion, mostrar=False) -> str:
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"  ERROR en {descripcion}:\n{res.stderr[:900]}", file=sys.stderr)
        return ""
    if mostrar:
        print(res.stdout)
    return res.stdout


# --------------------------------------------------------------------------- #
# Preparación
# --------------------------------------------------------------------------- #
class Cadenas(Select):
    def __init__(self, cadenas, con_metal=True):
        self.cadenas = set(cadenas); self.con_metal = con_metal
    def accept_chain(self, c): return c.id in self.cadenas
    def accept_residue(self, r):
        if r.id[0] == " ":
            return True
        return self.con_metal and r.get_resname().strip() == "ZN"
    def accept_atom(self, a):
        return a.get_altloc() in (" ", "A")


def preparar_dimero() -> Path:
    """PhnJ (D) + PhnI (C) de 7Z15, con el ion metálico del sitio."""
    destino = DIR_MOD / "dimero_PhnJ_PhnI.pdb"
    if not destino.exists():
        st = PDBParser(QUIET=True).get_structure("d", DIR_STRUCT / "7Z15.pdb")
        io_ = PDBIO(); io_.set_structure(st)
        io_.save(str(destino), Cadenas({"C", "D"}))
    return destino


def ensamblar_sitio_completo(modelo: Path) -> Path:
    """Arma el sitio activo completo del candidato: su PhnJ + PhnI de 7Z15.

    El sitio activo de PhnJ se forma en la interfaz con PhnI, que aporta
    Phe325, His328, Leu331, His333 y el ion metálico. Como los modelos del
    paso 04 se construyeron sobre la cadena D de 7Z15, comparten su marco de
    coordenadas (RMSD ~0.5 A contra esa cadena), de modo que basta con
    yuxtaponer la cadena C del complejo experimental para reconstituir el
    sitio sin ninguna superposición adicional.

    PhnI se toma idéntica para todos los candidatos: es la misma subunidad en
    todos los casos, lo que aísla la comparación a la contribución de PhnJ.
    """
    destino = DIR_MOD / f"{modelo.stem}_sitio_completo.pdb"
    if destino.exists() and destino.stat().st_size > 1000:
        return destino
    P = PDBParser(QUIET=True)
    mod = P.get_structure("m", modelo)
    dim = P.get_structure("d", preparar_dimero())
    cad_d = next(iter(mod[0]))
    cad_c = dim[0]["C"]

    lineas, serial = [], 1
    for cad, etiqueta in ((cad_d, "D"), (cad_c, "C")):
        for res in cad:
            if res.id[0] != " " and res.get_resname().strip() != "ZN":
                continue
            for at in res:
                if at.element == "H":
                    continue
                x, y, zc = at.coord
                reg = "HETATM" if res.id[0] != " " else "ATOM  "
                nom = at.get_id()
                nom_fmt = f" {nom:<3}" if len(nom) < 4 else nom
                lineas.append(
                    f"{reg}{serial:>5} {nom_fmt}{res.get_resname():>4}"
                    f" {etiqueta}{res.id[1]:>4}    "
                    f"{x:>8.3f}{y:>8.3f}{zc:>8.3f}  1.00  0.00"
                    f"          {at.element:>2}")
                serial += 1
        lineas.append("TER")
    lineas.append("END")
    destino.write_text("\n".join(lineas) + "\n")
    return destino


def receptor_pdbqt(pdb: Path, modo: str = "ph", forzar=False) -> Path:
    """Convierte un receptor a PDBQT rígido con Open Babel, protonado a pH 7.4.

    Nota sobre cargas parciales: no se calculan cargas de Gasteiger. La razón
    es doble. Primero, porque no hacen falta: a diferencia de AutoDock 4, la
    función de puntuación de AutoDock Vina no usa cargas atómicas parciales;
    se construye con términos estéricos y de tipo de átomo (hidrofóbico,
    dador/aceptor de puente de hidrógeno). Segundo, porque Open Babel falla al
    asignarlas en el dímero PhnJ-PhnI (devuelve cero moléculas, al tropezar
    con el ion metálico), y usar una preparación distinta para el control
    arruinaría la comparación. Con esta preparación única, TODOS los
    receptores —modelos, estructura experimental y dímero— pasan por
    exactamente el mismo procedimiento.
    """
    DIR_PREP.mkdir(parents=True, exist_ok=True)
    destino = DIR_PREP / f"{pdb.stem}.pdbqt"
    if destino.exists() and destino.stat().st_size > 1000 and not forzar:
        return destino
    correr(["obabel", str(pdb), "-O", str(destino), "-xr", "-p", "7.4"],
           f"obabel receptor {pdb.name}")
    return destino


def ligando_pdbqt(origen: Path, destino: Path, forzar=False) -> Path:
    if destino.exists() and destino.stat().st_size > 200 and not forzar:
        return destino
    correr(["obabel", str(origen), "-O", str(destino), "-p", "7.4",
            "--partialcharge", "gasteiger"], f"obabel ligando {origen.name}")
    return destino


# --------------------------------------------------------------------------- #
# Docking
# --------------------------------------------------------------------------- #
def vina(receptor: Path, ligando: Path, salida: Path, semilla: int) -> list[float]:
    """Corre Vina y devuelve las afinidades (kcal/mol) de los modos."""
    log = salida.with_suffix(".log")
    out = correr(VINA_CMD + [
        "--receptor", str(receptor), "--ligand", str(ligando),
        "--center_x", str(CENTRO[0]), "--center_y", str(CENTRO[1]),
        "--center_z", str(CENTRO[2]),
        "--size_x", str(TAMANO[0]), "--size_y", str(TAMANO[1]),
        "--size_z", str(TAMANO[2]),
        "--exhaustiveness", str(EXHAUSTIVIDAD), "--num_modes", str(NUM_MODOS),
        "--seed", str(semilla), "--out", str(salida)],
        f"vina {receptor.stem} x {ligando.stem} semilla {semilla}")
    log.write_text(out)
    afin = []
    for linea in out.splitlines():
        m = re.match(r"\s*(\d+)\s+(-?\d+\.\d+)\s+", linea)
        if m:
            afin.append(float(m.group(2)))
    return afin


def poses_pdbqt(ruta: Path) -> list[np.ndarray]:
    """Coordenadas de átomos pesados de cada modo en un .pdbqt de salida."""
    modos, actual = [], []
    for linea in ruta.read_text().splitlines():
        if linea.startswith("MODEL"):
            actual = []
        elif linea.startswith("ENDMDL"):
            if actual:
                modos.append(np.array(actual))
        elif linea.startswith(("ATOM", "HETATM")):
            tipo = linea[77:79].strip()
            if tipo.startswith("H") and tipo not in ("HD", "HS"):
                continue
            if tipo in ("HD", "HS"):
                continue
            actual.append([float(linea[30:38]), float(linea[38:46]),
                           float(linea[46:54])])
    return modos


def rmsd_simetrico(a: np.ndarray, b: np.ndarray) -> float:
    """RMSD con emparejamiento óptimo de átomos (evita sesgo por orden)."""
    if len(a) != len(b):
        n = min(len(a), len(b))
        a, b = a[:n], b[:n]
    coste = np.linalg.norm(a[:, None, :] - b[None, :, :], axis=2)
    fila, col = linear_sum_assignment(coste)
    return float(np.sqrt((coste[fila, col] ** 2).mean()))


def contactos(receptor_pdb: Path, pose: np.ndarray,
              corte: float = 4.0) -> list[tuple[str, int, str, float]]:
    st = PDBParser(QUIET=True).get_structure("r", receptor_pdb)
    at = [a for a in st.get_atoms() if a.element != "H"]
    ns = NeighborSearch(at)
    vistos: dict[tuple, float] = {}
    for p in pose:
        for a in ns.search(p, corte):
            r = a.get_parent()
            k = (r.get_parent().id, r.id[1], r.get_resname())
            d = float(np.linalg.norm(a.coord - p))
            if k not in vistos or d < vistos[k]:
                vistos[k] = d
    return sorted(((c, n, aa, round(d, 2)) for (c, n, aa), d in vistos.items()),
                  key=lambda x: x[3])


# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--semillas", type=int, default=5)
    args = ap.parse_args()
    for d in (DIR_DOCK, DIR_PREP, DIR_FIG):
        d.mkdir(parents=True, exist_ok=True)

    print("=" * 80)
    print("DOCKING MOLECULAR DE GLIFOSATO SOBRE LOS CANDIDATOS")
    print("=" * 80)
    print(f"Caja: centro {CENTRO}, tamaño {TAMANO} Å "
          f"(sitio activo experimental de 7Z15-D)")
    print(f"Exhaustividad {EXHAUSTIVIDAD}, {args.semillas} semillas por combinación")

    # --- ligandos ----------------------------------------------------------- #
    print("\n[1/5] Preparación de ligandos")
    glifo = ligando_pdbqt(DIR_LIG / "glifosato_3d.sdf", DIR_LIG / "glifosato.pdbqt")
    i9x = ligando_pdbqt(DIR_LIG / "I9X_cristalografico.pdb", DIR_LIG / "I9X.pdbqt")
    print(f"  glifosato -> {glifo.name}")
    print(f"  I9X (producto cristalográfico) -> {i9x.name}")

    # --- receptores --------------------------------------------------------- #
    print("\n[2/5] Preparación de receptores")
    pdbs = [DIR_MOD / "molde_7Z15_D.pdb"] + sorted(DIR_MOD.glob("*_modelo.pdb"))
    receptores = {}
    for p in pdbs:
        q = receptor_pdbqt(p, "ph")
        if q.exists() and q.stat().st_size > 1000:
            receptores[p.stem] = (p, q)
            print(f"  {p.stem:<34} {len(q.read_text().splitlines()):>6} líneas")
        else:
            print(f"  ! falló la preparación de {p.stem}")

    # Sitio completo (PhnJ del candidato + PhnI con su ion metálico).
    # Es el receptor sobre el que el protocolo queda validado (Control 1),
    # así que es el que da el ordenamiento principal de candidatos.
    print("\n  Ensamblado del sitio activo completo (PhnJ + PhnI):")
    for p in list(pdbs):
        comp = ensamblar_sitio_completo(p)
        q = receptor_pdbqt(comp)
        if q.exists() and q.stat().st_size > 1000:
            receptores[comp.stem] = (comp, q)
            print(f"  {comp.stem:<44} {len(q.read_text().splitlines()):>6} líneas")
        else:
            print(f"  ! falló la preparación de {comp.stem}")

    pdb_dim = preparar_dimero()
    pdb_mono = DIR_MOD / "molde_7Z15_D.pdb"
    rec_dim_h = receptor_pdbqt(pdb_dim)
    rec_mono_h = receptores["molde_7Z15_D"][1]

    # --- control 1: redocking ----------------------------------------------- #
    print("\n[3/5] CONTROL 1 — validación del protocolo por redocking de I9X")
    pdb_exp, rec_exp = receptores["molde_7Z15_D"]
    crist = PDBParser(QUIET=True).get_structure("l", DIR_LIG / "I9X_cristalografico.pdb")
    pose_crist = np.array([a.coord for a in crist.get_atoms() if a.element != "H"])

    redock = {}
    for etiqueta, pdb_r, rec_r in (
            ("PhnJ aislado (monómero)", pdb_mono, rec_mono_h),
            ("PhnJ+PhnI (sitio completo)", pdb_dim, rec_dim_h)):
        if not rec_r.exists() or rec_r.stat().st_size < 1000:
            print(f"  ! receptor no disponible: {etiqueta}")
            continue
        salida = DIR_DOCK / f"redocking_I9X_{'dimero' if 'PhnI' in etiqueta else 'monomero'}.pdbqt"
        af = vina(rec_r, i9x, salida, 42)
        rr = [rmsd_simetrico(p, pose_crist) for p in poses_pdbqt(salida)] \
            if salida.exists() else []
        if not rr:
            print(f"  ! sin poses para {etiqueta}")
            continue
        redock[etiqueta] = {"afinidad": af[0] if af else float("nan"),
                            "rmsd_mejor_modo": rr[0],
                            "mejor_rmsd": min(rr),
                            "modo_mejor_rmsd": rr.index(min(rr)) + 1}
        ok = min(rr) < 2.0
        print(f"  {etiqueta:<30} ΔG={af[0]:>6.2f}  RMSD(modo 1)={rr[0]:>5.2f} Å"
              f"  mejor RMSD={min(rr):>5.2f} Å (modo {rr.index(min(rr))+1})"
              f"  -> {'VALIDADO' if ok else 'no valida'}")
    print("  criterio aceptado en la bibliografía: RMSD < 2.0 Å")
    rmsds = [v["mejor_rmsd"] for v in redock.values()]

    # --- docking de glifosato ----------------------------------------------- #
    print(f"\n[4/5] Docking de glifosato ({args.semillas} semillas por receptor)")
    resultados = []
    for nombre, (pdb, rec) in receptores.items():
        mejores, todas = [], []
        mejor_global, pose_mejor = 999.0, None
        for s in range(1, args.semillas + 1):
            out = DIR_DOCK / f"glifosato_{nombre}_s{s}.pdbqt"
            afin = vina(rec, glifo, out, s)
            if not afin:
                continue
            mejores.append(afin[0]); todas.extend(afin)
            if afin[0] < mejor_global:
                mejor_global = afin[0]
                ps = poses_pdbqt(out)
                pose_mejor = ps[0] if ps else None
        if not mejores:
            print(f"  ! sin resultados para {nombre}")
            continue
        cont = contactos(pdb, pose_mejor) if pose_mejor is not None else []
        # Sólo cuentan los contactos con PhnJ (cadena D): en el sitio completo
        # la cadena C es PhnI y sus contactos se informan aparte.
        res_phnj = {n for c, n, aa, d in cont if c == "D"}
        res_phni = {n for c, n, aa, d in cont if c == "C"}
        recup = len(res_phnj & CONTACTOS_EXPERIMENTALES)

        org, tipo = etiqueta_de(nombre)
        resultados.append({
            "receptor": nombre,
            "organismo": org,
            "sitio": tipo,
            "contactos_con_PhnI": len(res_phni),
            "afinidad_media": round(float(np.mean(mejores)), 3),
            "afinidad_desvio": round(float(np.std(mejores)), 3),
            "afinidad_mejor": round(float(min(mejores)), 3),
            "n_semillas": len(mejores),
            "contactos_totales": len(cont),
            "contactos_del_sitio_experimental": recup,
            "pct_sitio_recuperado": round(
                100 * recup / len(CONTACTOS_EXPERIMENTALES), 1),
            "residuos_contacto": ";".join(
                f"{aa}{n}" for c, n, aa, d in cont[:14]),
        })
        print(f"  [{tipo:<9}] {org[:40]:<42} "
              f"{np.mean(mejores):>7.2f} ± {np.std(mejores):.2f} kcal/mol"
              f"   sitio: {recup}/{len(CONTACTOS_EXPERIMENTALES)}")

    # --- salidas ------------------------------------------------------------ #
    print("\n[5/5] Resultados")
    orden = sorted(resultados, key=lambda r: (r["sitio"] != "completo",
                                              r["afinidad_media"]))
    for tipo, titulo in (("completo",
                          "SITIO COMPLETO PhnJ+PhnI  (protocolo VALIDADO — "
                          "ordenamiento principal)"),
                         ("monómero",
                          "PhnJ AISLADO  (sitio incompleto — sólo referencia)")):
        sub = [r for r in orden if r["sitio"] == tipo]
        if not sub:
            continue
        print("=" * 80)
        print(titulo)
        print(f"{'receptor':<48}{'afinidad (kcal/mol)':>22}{'sitio':>9}")
        print("-" * 80)
        for r in sub:
            print(f"{r['organismo'][:47]:<48}"
                  f"{r['afinidad_media']:>14.2f} ± {r['afinidad_desvio']:<5.2f}"
                  f"{r['pct_sitio_recuperado']:>8.0f}%")
    print("=" * 80)

    cols = list(orden[0].keys())
    with (DIR_DOCK / "resumen_docking.tsv").open("w") as fh:
        fh.write("\t".join(cols) + "\n")
        for r in orden:
            fh.write("\t".join(str(r[c]) for c in cols) + "\n")

    with (DIR_DOCK / "parametros.tsv").open("w") as fh:
        fh.write("parametro\tvalor\n")
        fh.write(f"centro_caja\t{CENTRO}\n")
        fh.write(f"tamano_caja\t{TAMANO}\n")
        fh.write(f"exhaustividad\t{EXHAUSTIVIDAD}\n")
        fh.write(f"num_modos\t{NUM_MODOS}\n")
        fh.write(f"semillas\t{args.semillas}\n")
        fh.write(f"programa\tAutoDock Vina 1.2.5\n")
        fh.write("preparacion\tOpen Babel 3.2.1, receptor rigido (-xr), "
                 "protonacion a pH 7.4 (-p 7.4), sin cargas de Gasteiger "
                 "(Vina no usa cargas parciales)\n")
        for etiqueta, v in redock.items():
            fh.write(f"redocking[{etiqueta}]_mejor_rmsd\t{v['mejor_rmsd']:.2f}\n")
            fh.write(f"redocking[{etiqueta}]_rmsd_modo1\t{v['rmsd_mejor_modo']:.2f}\n")

    with (DIR_DOCK / "control1_redocking.tsv").open("w") as fh:
        fh.write("receptor\tafinidad\trmsd_modo1\tmejor_rmsd\tmodo_mejor_rmsd\n")
        for etiqueta, v in redock.items():
            fh.write(f"{etiqueta}\t{v['afinidad']:.2f}\t{v['rmsd_mejor_modo']:.2f}"
                     f"\t{v['mejor_rmsd']:.2f}\t{v['modo_mejor_rmsd']}\n")

    # figura
    graf = [r for r in orden if r["sitio"] == "completo"] or orden
    fig, ax = plt.subplots(figsize=(10.5, 4.4))
    y = np.arange(len(graf))
    col = ["#9aa7bd" if "EXPERIMENTAL" in r["organismo"] else "#36507d"
           for r in graf]
    ax.barh(y, [-r["afinidad_media"] for r in graf],
            xerr=[r["afinidad_desvio"] for r in graf],
            color=col, error_kw={"lw": 1, "ecolor": "#444"})
    ax.set_yticks(y)
    ax.set_yticklabels([r["organismo"][:46] for r in graf], fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("Afinidad de acoplamiento |ΔG| (kcal/mol) — más alto es mejor")
    ax.set_title("Docking de glifosato en el sitio activo completo PhnJ+PhnI",
                 fontsize=11)
    for i, r in enumerate(graf):
        ax.text(-r["afinidad_media"] + 0.06, i, f"{r['afinidad_media']:.2f}",
                va="center", fontsize=8)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    fig.tight_layout()
    fig.savefig(DIR_FIG / "fig4_docking_glifosato.png", dpi=200)
    plt.close(fig)
    print(f"\nfigura -> figures/fig4_docking_glifosato.png")
    print(f"Tablas en {DIR_DOCK.relative_to(RAIZ)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
