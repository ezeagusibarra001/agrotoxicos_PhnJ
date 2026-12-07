#!/usr/bin/env python3
"""
04_modelado_calidad.py — Modelado estructural por homología y control de calidad.

POR QUÉ MODELADO COMPARATIVO Y NO PREDICCIÓN *DE NOVO*
------------------------------------------------------
Sólo dos de los cinco candidatos tienen modelo depositado en AlphaFold DB; el
aislamiento argentino CHLDO ni siquiera tiene accesión UniProt (proviene de
RefSeq), de modo que bajar modelos no cubre el panel.

Se evaluó ESMFold por API como método uniforme y se lo descartó con evidencia:
sobre la propia consulta, el modelo de ESMFold se aparta 21.7 A (RMSD de Ca)
de la estructura experimental de PhnJ, frente a 0.94 A del modelo de AlphaFold.
Un modelo con ese error no sirve para analizar un sitio de unión.

En cambio, estamos en el escenario ideal del modelado comparativo: existe una
estructura experimental de la propia proteína consulta a 1.93 A (7Z15, cadena
D) y los candidatos tienen 75-89 % de identidad con ella, muy por encima del
~30 % en que el modelado por homología se vuelve confiable. Se construye
entonces un modelo por candidato sobre ese molde único, lo que además hace que
las métricas sean comparables entre sí.

PROCEDIMIENTO
-------------
  1. Molde: cadena D de 7Z15 (PhnJ de E. coli), sin ligandos ni aguas.
  2. Correspondencia residuo a residuo tomada del alineamiento múltiple
     MAFFT L-INS-i del paso 03.
  3. Sustitución de las posiciones que difieren, con PDBFixer: reemplaza el
     residuo y reconstruye los átomos de la cadena lateral que faltan a partir
     de las plantillas del campo de fuerzas.
  4. Relajación con OpenMM (campo de fuerzas Amber14 + solvente implícito
     GBn2) para resolver choques estéricos introducidos por las sustituciones.
     Se informa la energía potencial antes y después.
  5. Las regiones de los candidatos sin cobertura del molde (extensiones
     N-terminales) no se modelan: inventarlas sería agregar coordenadas sin
     respaldo. Se informa explícitamente la cobertura de cada modelo.

EVALUACIÓN DE CALIDAD
---------------------
Se usan métricas independientes del método de modelado (no autoconfianza del
predictor, que un modelo comparativo no tiene):

  * Ramachandran: fracción en región favorecida / permitida / atípica. Los
    umbrales se derivan de la densidad de referencia del conjunto Top8000
    (8.000 estructuras de alta resolución), tomando los contornos que
    encierran el 98 % y el 99.95 % de la masa de densidad.
  * Choques estéricos: pares de átomos pesados no enlazados a menos de 2.2 A.
  * RMSD de Ca y TM-score contra el molde experimental.
  * Validación externa: contra el modelo de AlphaFold DB, donde existe
    (A9CKM0 y A6X105). Que dos métodos independientes coincidan es evidencia
    de que el plegamiento es correcto.
  * pLDDT de los modelos de AlphaFold, como referencia de confianza.

Uso:
    ./.venv/bin/python scripts/04_modelado_calidad.py [--forzar]
"""

from __future__ import annotations

import argparse
import io
import sys
from importlib import resources
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import requests
from Bio import AlignIO
from Bio.PDB import PDBParser, PDBIO, Select, Superimposer, NeighborSearch
from Bio.PDB.Polypeptide import PPBuilder

import warnings
warnings.filterwarnings("ignore")

RAIZ = Path(__file__).resolve().parent.parent
DIR_MOD = RAIZ / "results" / "modelos"
DIR_RES = RAIZ / "results" / "calidad"
DIR_FIG = RAIZ / "figures"
DIR_STRUCT = RAIZ / "data" / "struct"
ALN = RAIZ / "results" / "conservacion" / "alineamiento.fasta"

ID_CONSULTA = "P16688_Ecoli_K12_CONSULTA"
MOLDE_PDB = DIR_STRUCT / "7Z15.pdb"
MOLDE_CADENA = "D"

ETIQUETAS = {
    ID_CONSULTA: "Escherichia coli K-12 (consulta)",
    "PANT_LMG5342_A0ACE3JHC5": "Pantoea ananatis LMG 5342",
    "AGRO_C58_A9CKM0": "Agrobacterium fabrum C58",
    "CHLDO_WP_003507325_1": "Agrobacterium tumefaciens CHLDO",
    "ACHR_XYL_A0ACG8AZQ3": "Achromobacter xylosoxidans",
    "OCHR_49188_A6X105": "Ochrobactrum anthropi ATCC 49188",
}

#: Modelos de AlphaFold DB disponibles, para validación externa.
AFDB = {"AGRO_C58_A9CKM0": "A9CKM0", "OCHR_49188_A6X105": "A6X105",
        ID_CONSULTA: "P16688"}

POS_FUNCIONALES = sorted({45, 46, 47, 48, 49, 50, 51, 107, 108, 124, 125, 126,
                          187, 206, 207, 208, 209, 241, 244, 266, 272, 32})

TRES = {"A": "ALA", "R": "ARG", "N": "ASN", "D": "ASP", "C": "CYS",
        "Q": "GLN", "E": "GLU", "G": "GLY", "H": "HIS", "I": "ILE",
        "L": "LEU", "K": "LYS", "M": "MET", "F": "PHE", "P": "PRO",
        "S": "SER", "T": "THR", "W": "TRP", "Y": "TYR", "V": "VAL"}
UNA = {v: k for k, v in TRES.items()}


# --------------------------------------------------------------------------- #
class SoloProteina(Select):
    def __init__(self, cadena): self.cadena = cadena
    def accept_chain(self, c): return c.id == self.cadena
    def accept_residue(self, r): return r.id[0] == " "
    def accept_atom(self, a): return a.element != "H" and not a.is_disordered() \
        or a.get_altloc() in (" ", "A")


def preparar_molde() -> Path:
    """Aísla la cadena D de 7Z15 (PhnJ) como molde limpio."""
    destino = DIR_MOD / "molde_7Z15_D.pdb"
    if not destino.exists():
        st = PDBParser(QUIET=True).get_structure("m", MOLDE_PDB)
        io_ = PDBIO(); io_.set_structure(st)
        io_.save(str(destino), SoloProteina(MOLDE_CADENA))
    return destino


def residuos_molde(pdb: Path) -> dict[int, str]:
    st = PDBParser(QUIET=True).get_structure("m", pdb)
    ch = next(iter(st[0]))
    return {r.id[1]: r.get_resname() for r in ch if r.id[0] == " "}


def cas(pdb: Path) -> dict[int, object]:
    st = PDBParser(QUIET=True).get_structure("x", pdb)
    ch = next(iter(st[0]))
    return {r.id[1]: r["CA"] for r in ch if r.id[0] == " " and "CA" in r}


def correspondencia(aln: dict[str, str], id_cand: str) -> dict[int, int]:
    """{posición en la consulta (= numeración del molde): posición en candidato}"""
    sq, sc = aln[ID_CONSULTA], aln[id_cand]
    pq = pc = 0
    mapa = {}
    for cq, cc in zip(sq, sc):
        if cq != "-":
            pq += 1
        if cc != "-":
            pc += 1
        if cq != "-" and cc != "-":
            mapa[pq] = pc
    return mapa


# --------------------------------------------------------------------------- #
def modelar(sid: str, aln: dict[str, str], molde: Path,
            forzar: bool) -> tuple[Path | None, dict]:
    """Construye el modelo comparativo del candidato sobre el molde."""
    from pdbfixer import PDBFixer
    from openmm import app, unit, LangevinIntegrator, Platform

    destino = DIR_MOD / f"{sid}_modelo.pdb"
    info: dict = {"id": sid, "organismo": ETIQUETAS.get(sid, sid)}

    seq_cand = aln[sid].replace("-", "")
    mapa = correspondencia(aln, sid)
    res_molde = residuos_molde(molde)

    mutaciones, iguales, sin_molde = [], 0, 0
    for pos_q, nombre3 in sorted(res_molde.items()):
        if pos_q not in mapa:
            sin_molde += 1
            continue
        aa_cand = seq_cand[mapa[pos_q] - 1]
        if UNA.get(nombre3) == aa_cand:
            iguales += 1
        else:
            mutaciones.append(f"{nombre3}-{pos_q}-{TRES[aa_cand]}")

    info.update({
        "residuos_molde": len(res_molde),
        "posiciones_identicas": iguales,
        "sustituciones": len(mutaciones),
        "identidad_con_molde_pct": round(100 * iguales / max(len(res_molde), 1), 1),
        "residuos_candidato": len(seq_cand),
        "cobertura_modelo_pct": round(100 * (iguales + len(mutaciones))
                                      / max(len(seq_cand), 1), 1),
    })

    if destino.exists() and destino.stat().st_size > 1000 and not forzar:
        print(f"    = ya existe {destino.name} "
              f"({len(mutaciones)} sustituciones)")
        info["energia_inicial_kJ"] = info.get("energia_inicial_kJ", "")
        info["energia_final_kJ"] = info.get("energia_final_kJ", "")
        return destino, info

    print(f"    > {ETIQUETAS.get(sid,sid)}: {len(mutaciones)} sustituciones "
          f"sobre {len(res_molde)} posiciones del molde", flush=True)

    fixer = PDBFixer(filename=str(molde))
    if mutaciones:
        fixer.applyMutations(mutaciones, MOLDE_CADENA)
    fixer.findMissingResidues()
    fixer.missingResidues = {}          # no inventar lazos ni extremos ausentes
    fixer.findMissingAtoms()
    fixer.addMissingAtoms()
    fixer.addMissingHydrogens(7.0)

    campo = app.ForceField("amber14-all.xml", "implicit/gbn2.xml")
    try:
        sistema = campo.createSystem(fixer.topology,
                                     nonbondedMethod=app.CutoffNonPeriodic,
                                     nonbondedCutoff=1.5 * unit.nanometer,
                                     constraints=app.HBonds)
    except Exception as exc:                                      # noqa: BLE001
        print(f"      ! no se pudo armar el sistema: {exc}")
        return None, info

    integrador = LangevinIntegrator(300 * unit.kelvin, 1 / unit.picosecond,
                                    0.002 * unit.picoseconds)
    sim = app.Simulation(fixer.topology, sistema, integrador,
                         Platform.getPlatformByName("CPU"))
    sim.context.setPositions(fixer.positions)

    e0 = sim.context.getState(getEnergy=True).getPotentialEnergy()
    sim.minimizeEnergy(maxIterations=2000)
    e1 = sim.context.getState(getEnergy=True).getPotentialEnergy()
    print(f"      energía {e0.value_in_unit(unit.kilojoule_per_mole):,.0f} -> "
          f"{e1.value_in_unit(unit.kilojoule_per_mole):,.0f} kJ/mol")

    pos = sim.context.getState(getPositions=True).getPositions()
    with destino.open("w") as fh:
        app.PDBFile.writeFile(sim.topology, pos, fh, keepIds=True)

    info["energia_inicial_kJ"] = round(
        e0.value_in_unit(unit.kilojoule_per_mole), 1)
    info["energia_final_kJ"] = round(
        e1.value_in_unit(unit.kilojoule_per_mole), 1)
    return destino, info


def bajar_afdb(sid: str, acc: str) -> Path | None:
    destino = DIR_MOD / f"{sid}_alphafold.pdb"
    if destino.exists() and destino.stat().st_size > 1000:
        return destino
    try:
        meta = requests.get(
            f"https://alphafold.ebi.ac.uk/api/prediction/{acc}", timeout=60).json()[0]
        r = requests.get(meta["pdbUrl"], timeout=120); r.raise_for_status()
        destino.write_text(r.text)
        return destino
    except Exception as exc:                                      # noqa: BLE001
        print(f"    ! AlphaFold {acc}: {exc}")
        return None


# --------------------------------------------------------------------------- #
def cargar_umbrales() -> tuple[np.ndarray, float, float]:
    archivo = resources.files("ramachandraw") / "kde.dat"
    with archivo.open("r") as fh:
        z = np.fromfile(fh).reshape(100, 100)
    plano = np.sort(z.ravel())[::-1]
    acum = np.cumsum(plano) / plano.sum()
    return (z, float(plano[np.searchsorted(acum, 0.98)]),
            float(plano[min(np.searchsorted(acum, 0.9995), len(plano) - 1)]))


def ramachandran(pdb: Path, z, u_fav, u_perm):
    st = PDBParser(QUIET=True).get_structure("x", pdb)
    fav = perm = atip = 0
    atipicos = []
    for pp in PPBuilder().build_peptides(next(iter(st[0]))):
        for res, (phi, psi) in zip(pp, pp.get_phi_psi_list()):
            if phi is None or psi is None:
                continue
            gi = min(max(int((np.degrees(phi) + 180) / 3.6), 0), 99)
            gj = min(max(int((np.degrees(psi) + 180) / 3.6), 0), 99)
            d = z[gi, gj]
            if d >= u_fav:
                fav += 1
            elif d >= u_perm:
                perm += 1
            else:
                atip += 1
                atipicos.append((res.id[1], res.get_resname(),
                                 round(float(np.degrees(phi)), 1),
                                 round(float(np.degrees(psi)), 1)))
    return fav, perm, atip, atipicos


def choques(pdb: Path, umbral: float = 2.2) -> int:
    """Pares de átomos pesados no enlazados a menos de `umbral` A."""
    st = PDBParser(QUIET=True).get_structure("x", pdb)
    at = [a for a in st.get_atoms() if a.element != "H"]
    ns = NeighborSearch(at)
    n = 0
    for a, b in ns.search_all(umbral):
        ra, rb = a.get_parent(), b.get_parent()
        if ra is rb:
            continue
        if abs(ra.id[1] - rb.id[1]) <= 1:      # residuos contiguos: enlace peptídico
            continue
        n += 1
    return n


def superponer(cas_mov: dict, cas_ref: dict, pares, l_ref: int):
    disp = [(a, b) for a, b in pares if a in cas_mov and b in cas_ref]
    if len(disp) < 10:
        return float("nan"), float("nan"), len(disp)
    d0 = max(1.24 * (l_ref - 15) ** (1 / 3) - 1.8, 0.5)
    mov = [cas_mov[a] for a, b in disp]
    ref = [cas_ref[b] for a, b in disp]
    sup = Superimposer(); sup.set_atoms(ref, mov)
    sup.apply(list(cas_mov.values()))
    d = np.array([np.linalg.norm(cas_mov[a].coord - cas_ref[b].coord)
                  for a, b in disp])
    tm = float(np.sum(1.0 / (1.0 + (d / d0) ** 2)) / l_ref)
    return float(np.sqrt(np.mean(d ** 2))), tm, len(disp)


# --------------------------------------------------------------------------- #
def figura(filas: list[dict], ruta: Path) -> None:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.6))
    nombres = [f["organismo"].replace(" ", "\n", 1) for f in filas]
    y = np.arange(len(filas))

    fav = [f["rama_favorecida_pct"] for f in filas]
    perm = [f["rama_permitida_pct"] for f in filas]
    atip = [f["rama_atipica_pct"] for f in filas]
    a1.barh(y, fav, color="#2e6f4e", label="favorecida")
    a1.barh(y, perm, left=fav, color="#d4a62a", label="permitida")
    a1.barh(y, atip, left=np.array(fav) + np.array(perm), color="#b3402f",
            label="atípica")
    a1.set_yticks(y); a1.set_yticklabels(nombres, fontsize=7.5)
    a1.set_xlabel("% de residuos"); a1.set_xlim(0, 100)
    a1.set_title("Ramachandran (referencia Top8000)", fontsize=10)
    a1.legend(fontsize=7.5, loc="lower left")
    a1.invert_yaxis()

    rmsd = [f["rmsd_vs_molde"] for f in filas]
    a2.barh(y, rmsd, color="#36507d")
    for i, v in enumerate(rmsd):
        a2.text(v + 0.012, i, f"{v:.2f} Å  TM={filas[i]['tm_vs_molde']:.3f}",
                va="center", fontsize=7.5)
    a2.set_yticks(y); a2.set_yticklabels([])
    a2.set_xlabel("RMSD de Cα contra el molde experimental (Å)")
    a2.set_xlim(0, max(rmsd) * 1.65 if rmsd else 1)
    a2.set_title("Desvío respecto del molde 7Z15-D", fontsize=10)
    a2.invert_yaxis()
    for ax in (a1, a2):
        for lado in ("top", "right"):
            ax.spines[lado].set_visible(False)
    fig.tight_layout()
    fig.savefig(ruta, dpi=200)
    plt.close(fig)
    print(f"  figura -> {ruta.relative_to(RAIZ)}")


# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--forzar", action="store_true")
    args = ap.parse_args()
    for d in (DIR_MOD, DIR_RES, DIR_FIG):
        d.mkdir(parents=True, exist_ok=True)

    print("=" * 78)
    print("MODELADO COMPARATIVO Y EVALUACIÓN DE CALIDAD")
    print("=" * 78)

    aln = {r.id: str(r.seq) for r in AlignIO.read(ALN, "fasta")}
    molde = preparar_molde()
    cas_molde = cas(molde)
    print(f"\nMolde: 7Z15 cadena D — {len(cas_molde)} residuos, crio-EM 1.93 Å")

    print("\n[1/3] Construcción de los modelos")
    modelos: dict[str, Path] = {}
    infos: dict[str, dict] = {}
    for sid in aln:
        if sid == ID_CONSULTA:
            continue
        p, info = modelar(sid, aln, molde, args.forzar)
        infos[sid] = info
        if p:
            modelos[sid] = p

    print("\n[2/3] Métricas de calidad")
    z, u_fav, u_perm = cargar_umbrales()
    print(f"  umbrales Ramachandran: favorecida ≥ {u_fav:.2e}, "
          f"permitida ≥ {u_perm:.2e}")

    # el molde como control de calidad del propio método
    f_m, p_m, a_m, _ = ramachandran(molde, z, u_fav, u_perm)
    t_m = f_m + p_m + a_m
    print(f"  CONTROL — molde experimental: {100*f_m/t_m:.1f} % favorecida, "
          f"{100*a_m/t_m:.1f} % atípica, {choques(molde)} choques")

    filas = []
    for sid, pdb in modelos.items():
        info = infos[sid]
        fav, perm, atip, atipicos = ramachandran(pdb, z, u_fav, u_perm)
        tot = fav + perm + atip
        cm = cas(pdb)
        pares = [(i, i) for i in cm]
        rmsd, tm, npar = superponer(cas(pdb), cas_molde, pares, len(cas_molde))

        rmsd_af = tm_af = float("nan")
        plddt_af = ""
        if sid in AFDB:
            paf = bajar_afdb(sid, AFDB[sid])
            if paf:
                mapa = correspondencia(aln, sid)   # consulta -> candidato
                pares_af = [(q, mapa[q]) for q in cm if q in mapa]
                caf = cas(paf)
                rmsd_af, tm_af, _ = superponer(cas(pdb), caf, pares_af, len(caf))
                st = PDBParser(QUIET=True).get_structure("af", paf)
                b = [r["CA"].get_bfactor() for r in next(iter(st[0]))
                     if r.id[0] == " " and "CA" in r]
                plddt_af = round(float(np.mean(b)), 1)

        info.update({
            "rama_favorecida_pct": round(100 * fav / tot, 2),
            "rama_permitida_pct": round(100 * perm / tot, 2),
            "rama_atipica_pct": round(100 * atip / tot, 2),
            "rama_n_atipicos": atip,
            "choques_<2.2A": choques(pdb),
            "rmsd_vs_molde": round(rmsd, 3),
            "tm_vs_molde": round(tm, 4),
            "rmsd_vs_alphafold": round(rmsd_af, 3) if rmsd_af == rmsd_af else "",
            "tm_vs_alphafold": round(tm_af, 4) if tm_af == tm_af else "",
            "plddt_medio_alphafold": plddt_af,
        })
        info["_atipicos"] = atipicos
        filas.append(info)

    print("\n[3/3] Resultados")
    print("=" * 94)
    print(f"{'organismo':<34}{'id.molde':>9}{'sust.':>7}{'Rama fav':>10}"
          f"{'atíp.':>7}{'choq':>6}{'RMSD':>8}{'TM':>7}")
    print("-" * 94)
    for f in sorted(filas, key=lambda x: -x["identidad_con_molde_pct"]):
        print(f"{f['organismo'][:33]:<34}{f['identidad_con_molde_pct']:>8.1f}%"
              f"{f['sustituciones']:>7}{f['rama_favorecida_pct']:>9.1f}%"
              f"{f['rama_atipica_pct']:>6.1f}%{f['choques_<2.2A']:>6}"
              f"{f['rmsd_vs_molde']:>8.2f}{f['tm_vs_molde']:>7.3f}")
    print("=" * 94)

    val = [f for f in filas if f["tm_vs_alphafold"] != ""]
    if val:
        print("\nValidación externa contra AlphaFold DB:")
        for f in val:
            print(f"  {f['organismo'][:40]:<42} RMSD={f['rmsd_vs_alphafold']:.2f} Å"
                  f"  TM={f['tm_vs_alphafold']:.3f}"
                  f"  (pLDDT medio AF = {f['plddt_medio_alphafold']})")

    cols = [c for c in filas[0] if not c.startswith("_")]
    with (DIR_RES / "calidad_modelos.tsv").open("w") as fh:
        fh.write("\t".join(cols) + "\n")
        for f in filas:
            fh.write("\t".join(str(f.get(c, "")) for c in cols) + "\n")
    with (DIR_RES / "ramachandran_atipicos.tsv").open("w") as fh:
        fh.write("modelo\tresiduo\taa\tphi\tpsi\n")
        for f in filas:
            for r, aa, phi, psi in f["_atipicos"]:
                fh.write(f"{f['organismo']}\t{r}\t{aa}\t{phi}\t{psi}\n")

    figura(sorted(filas, key=lambda x: -x["identidad_con_molde_pct"]),
           DIR_FIG / "fig3_calidad_modelos.png")
    print(f"\nTablas en {DIR_RES.relative_to(RAIZ)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
