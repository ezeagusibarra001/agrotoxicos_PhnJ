#!/usr/bin/env python3
"""
03_residuos_cataliticos.py — Verificación de residuos funcionales conservados.

De dónde salen los residuos que se verifican
--------------------------------------------
No se toman de la bibliografía de memoria ni de la anotación de UniProt (que
para P16688 no incluye ACT_SITE ni METAL): se derivan de evidencia estructural
primaria, analizando las estructuras experimentales descargadas en el paso 01.

  (a) SITIO DE SUSTRATO — residuos de PhnJ a <= 4.5 A del producto de la
      reacción, alfa-D-ribosa-1,2-ciclico-fosfato-5-fosfato (ligando I9X),
      tal como está unido en la cadena D de 7Z15 (crio-EM, 1.93 A).
      Los contactos son idénticos en las dos copias de PhnJ del complejo
      (cadenas D y H), lo que da consistencia interna a la asignación.

  (b) CLÚSTER METÁLICO — las cuatro cisteínas que coordinan tetraédricamente
      el ion metálico en la cadena D de 4XB6 (rayos X, 1.70 A), a 2.19-2.41 A:
      Cys241, Cys244, Cys266 y Cys272. En el cristal el metal modelado es Zn,
      sustituyendo al clúster [4Fe-4S] fisiológico.

  (c) SITIO DEL RADICAL — Gly32, descrita en la bibliografía estructural de
      la familia como la glicina que forma el radical glicilo que inicia la
      ruptura homolítica del enlace C-P (Seweryn et al. 2015; Kamat et al.
      2011 establecen el carácter radicalario de la reacción).

Los tres centros están espacialmente separados en PhnJ (el ligando queda a
18.3 A del CA de Gly32 y a 25.8 A del metal), de modo que se informan y se
evalúan por separado.

Qué hace el script
------------------
1. Arma un FASTA con la consulta y los candidatos ortólogos del paso 02.
2. Alinea con MAFFT (L-INS-i, el modo de mayor exactitud para pocos taxones).
3. Proyecta cada posición funcional de la consulta sobre la columna
   correspondiente del alineamiento y registra qué residuo tiene cada candidato.
4. Cuantifica la conservación por columna y contrasta estadísticamente la
   conservación de las posiciones funcionales contra el resto de la proteína
   (U de Mann-Whitney), para mostrar que el sitio activo está bajo presión
   selectiva y no conservado por azar.
5. Genera la figura de conservación y las tablas de resultados.

Uso:
    ./.venv/bin/python scripts/03_residuos_cataliticos.py
"""

from __future__ import annotations

import subprocess
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from Bio import AlignIO
from scipy.stats import mannwhitneyu

RAIZ = Path(__file__).resolve().parent.parent
DIR_BLASTDB = RAIZ / "data" / "blastdb"
DIR_HOM = RAIZ / "results" / "homologos"
DIR_RES = RAIZ / "results" / "conservacion"
DIR_FIG = RAIZ / "figures"
DIR_SEQ = RAIZ / "data" / "seq"

# --------------------------------------------------------------------------- #
# Residuos funcionales (numeración de P16688), derivados en el análisis
# estructural descrito en el docstring.
# --------------------------------------------------------------------------- #
SITIO_SUSTRATO = {
    45: "Pro", 46: "Tyr", 47: "Gly", 48: "Trp", 49: "Gly", 50: "Thr",
    51: "Gly", 107: "Arg", 108: "His", 124: "Gln", 125: "Val", 126: "Pro",
    187: "Pro", 206: "Gly", 207: "Ala", 208: "Gly", 209: "Arg",
}
CLUSTER_METAL = {241: "Cys", 244: "Cys", 266: "Cys", 272: "Cys"}
SITIO_RADICAL = {32: "Gly"}

CATEGORIAS = [
    ("sitio_sustrato", SITIO_SUSTRATO,
     "contacto <=4.5 A con el producto I9X en 7Z15 cadena D"),
    ("cluster_metalico", CLUSTER_METAL,
     "coordinacion tetraedrica del metal en 4XB6 cadena D"),
    ("sitio_radical", SITIO_RADICAL,
     "glicina del radical glicilo (bibliografia estructural)"),
]

TRES_A_UNA = {
    "Ala": "A", "Arg": "R", "Asn": "N", "Asp": "D", "Cys": "C", "Gln": "Q",
    "Glu": "E", "Gly": "G", "His": "H", "Ile": "I", "Leu": "L", "Lys": "K",
    "Met": "M", "Phe": "F", "Pro": "P", "Ser": "S", "Thr": "T", "Trp": "W",
    "Tyr": "Y", "Val": "V",
}

#: Sustituciones que preservan la propiedad química relevante del sitio.
CONSERVATIVAS = {
    "R": "KH", "K": "RH", "H": "RKNQ", "D": "E", "E": "D", "N": "QDS",
    "Q": "NEK", "S": "TAC", "T": "SAV", "A": "SGTV", "G": "AS",
    "V": "ILTAM", "I": "LVM", "L": "IVMF", "M": "LIVF", "F": "YWLM",
    "Y": "FWH", "W": "FY", "P": "AG", "C": "S",
}


def correr(cmd: list[str], descripcion: str) -> str:
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"ERROR en {descripcion}:\n{res.stderr[:1500]}", file=sys.stderr)
        sys.exit(1)
    return res.stdout


# --------------------------------------------------------------------------- #
def juntar_secuencias() -> tuple[Path, dict[str, str]]:
    """Extrae consulta + candidatos de la base BLAST a un único FASTA."""
    DIR_RES.mkdir(parents=True, exist_ok=True)
    tabla = DIR_HOM / "candidatos.tsv"
    if not tabla.exists():
        print("Falta results/homologos/candidatos.tsv. Corré el paso 02.")
        sys.exit(1)

    filas = [l.split("\t") for l in tabla.read_text().splitlines()[1:] if l.strip()]
    cols = tabla.read_text().splitlines()[0].split("\t")
    idx = {c: i for i, c in enumerate(cols)}

    etiquetas: dict[str, str] = {}
    destino = DIR_RES / "candidatos.fasta"
    partes: list[str] = []

    # La consulta primero, siempre, para que sea la referencia del mapeo.
    partes.append(f">P16688_Ecoli_K12_CONSULTA\n"
                  f"{leer_fasta_simple(DIR_SEQ / 'P16688.fasta')}\n")
    etiquetas["P16688_Ecoli_K12_CONSULTA"] = "Escherichia coli K-12 (consulta)"

    for f in filas:
        if f[idx["rbh"]] != "SI":
            continue
        acc = f[idx["accesion"]]
        if acc == "P16688":            # es la consulta, ya está
            continue
        panel = f[idx["panel_id"]]
        org = f[idx["organismo"]]
        sid = f"{panel}|{acc}"
        salida = correr(["blastdbcmd", "-db", str(DIR_BLASTDB / "panel"),
                         "-entry", sid], f"blastdbcmd {sid}")
        seq = "".join(l.strip() for l in salida.splitlines()
                      if not l.startswith(">"))
        etq = f"{panel}_{acc}".replace(".", "_")
        partes.append(f">{etq}\n{seq}\n")
        etiquetas[etq] = org

    destino.write_text("".join(partes))
    print(f"  {len(etiquetas)} secuencias -> {destino.relative_to(RAIZ)}")
    return destino, etiquetas


def leer_fasta_simple(ruta: Path) -> str:
    return "".join(l.strip() for l in ruta.read_text().splitlines()
                   if not l.startswith(">"))


def alinear(entrada: Path) -> Path:
    """Alineamiento múltiple con MAFFT en modo L-INS-i (máxima exactitud)."""
    salida = DIR_RES / "alineamiento.fasta"
    print("  MAFFT --localpair --maxiterate 1000 (L-INS-i)")
    res = subprocess.run(
        ["mafft", "--localpair", "--maxiterate", "1000", "--quiet",
         "--amino", str(entrada)],
        capture_output=True, text=True)
    if res.returncode != 0:
        print(f"ERROR en MAFFT:\n{res.stderr[:1500]}", file=sys.stderr)
        sys.exit(1)
    salida.write_text(res.stdout)
    # versión legible en Clustal para el informe
    aln = AlignIO.read(salida, "fasta")
    AlignIO.write(aln, DIR_RES / "alineamiento.clustal", "clustal")
    print(f"  {len(aln)} secuencias x {aln.get_alignment_length()} columnas")
    return salida


# --------------------------------------------------------------------------- #
def mapear_posiciones(aln, id_consulta: str) -> dict[int, int]:
    """Devuelve {posición en la consulta (1-based): índice de columna}."""
    fila = next(r for r in aln if r.id == id_consulta)
    mapa, pos = {}, 0
    for col, aa in enumerate(str(fila.seq)):
        if aa != "-":
            pos += 1
            mapa[pos] = col
    return mapa


def conservacion_por_columna(aln) -> np.ndarray:
    """Fracción de secuencias que comparten el residuo más frecuente."""
    n = len(aln)
    vals = []
    for col in range(aln.get_alignment_length()):
        columna = [str(r.seq)[col] for r in aln]
        reales = [a for a in columna if a != "-"]
        if not reales:
            vals.append(0.0)
            continue
        vals.append(Counter(reales).most_common(1)[0][1] / n)
    return np.array(vals)


def clasificar(ref: str, obs: str) -> str:
    if obs == ref:
        return "identico"
    if obs == "-":
        return "GAP"
    if obs in CONSERVATIVAS.get(ref, ""):
        return "conservativo"
    return "NO_CONSERVADO"


# --------------------------------------------------------------------------- #
def figura(cons: np.ndarray, mapa: dict[int, int], ruta: Path) -> None:
    """Perfil de conservación con las posiciones funcionales marcadas."""
    n_cons = len(leer_fasta_simple(DIR_SEQ / "P16688.fasta"))
    xs = np.arange(1, n_cons + 1)
    ys = np.array([cons[mapa[p]] if p in mapa else 0.0 for p in xs])

    fig, ax = plt.subplots(figsize=(13, 4.2))
    ax.fill_between(xs, ys, 0, color="#b8c4d9", lw=0, zorder=1)
    ax.plot(xs, ys, color="#36507d", lw=0.8, zorder=2)

    estilos = {
        "sitio_sustrato": ("#c0392b", "Sitio de sustrato (contacto con I9X)"),
        "cluster_metalico": ("#b8860b", "Clúster metálico (4 Cys)"),
        "sitio_radical": ("#1f7a4d", "Gly32 (radical glicilo)"),
    }
    for nombre, residuos, _ in CATEGORIAS:
        color, etiqueta = estilos[nombre]
        pos = [p for p in residuos if p in mapa]
        ax.scatter(pos, [ys[p - 1] for p in pos], s=46, color=color,
                   edgecolor="white", lw=0.9, zorder=4, label=etiqueta)

    ax.axhline(1.0, color="#777", ls=":", lw=0.8, zorder=0)
    ax.set_xlim(1, n_cons)
    ax.set_ylim(0, 1.06)
    ax.set_xlabel("Posición en PhnJ de E. coli K-12 (P16688)")
    ax.set_ylabel("Conservación\n(fracción de secuencias)")
    ax.set_title("Conservación por posición en los ortólogos de PhnJ "
                 "del panel de suelos argentinos", fontsize=11, pad=10)
    ax.legend(loc="lower right", fontsize=8, framealpha=0.95)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    fig.tight_layout()
    fig.savefig(ruta, dpi=200)
    plt.close(fig)
    print(f"  figura -> {ruta.relative_to(RAIZ)}")


# --------------------------------------------------------------------------- #
def main() -> int:
    DIR_RES.mkdir(parents=True, exist_ok=True)
    DIR_FIG.mkdir(parents=True, exist_ok=True)

    print("=" * 78)
    print("VERIFICACIÓN DE RESIDUOS FUNCIONALES CONSERVADOS")
    print("=" * 78)

    print("\n[1/4] Reuniendo secuencias")
    fasta, etiquetas = juntar_secuencias()

    print("\n[2/4] Alineamiento múltiple")
    aln_path = alinear(fasta)
    aln = AlignIO.read(aln_path, "fasta")

    id_consulta = "P16688_Ecoli_K12_CONSULTA"
    mapa = mapear_posiciones(aln, id_consulta)
    cons = conservacion_por_columna(aln)
    consulta_seq = leer_fasta_simple(DIR_SEQ / "P16688.fasta")

    print("\n[3/4] Proyectando posiciones funcionales")
    filas_out = []
    otros = [r for r in aln if r.id != id_consulta]

    for nombre, residuos, origen in CATEGORIAS:
        print(f"\n  ### {nombre}  ({origen})")
        encabezado = f"  {'pos':>5} {'ref':>4}  " + "  ".join(
            f"{r.id.split('_')[0][:9]:>9}" for r in otros)
        print(encabezado)
        for pos in sorted(residuos):
            col = mapa[pos]
            ref = consulta_seq[pos - 1]
            esperado = TRES_A_UNA[residuos[pos]]
            assert ref == esperado, (
                f"inconsistencia en {pos}: la consulta tiene {ref}, "
                f"se esperaba {esperado}")
            celdas, estados = [], []
            for r in otros:
                obs = str(r.seq)[col]
                est = clasificar(ref, obs)
                estados.append(est)
                marca = {"identico": "", "conservativo": "~",
                         "NO_CONSERVADO": "!", "GAP": "?"}[est]
                celdas.append(f"{obs}{marca}")
                filas_out.append({
                    "categoria": nombre, "pos_consulta": pos,
                    "residuo_consulta": ref, "columna_aln": col + 1,
                    "secuencia": r.id, "organismo": etiquetas.get(r.id, "?"),
                    "residuo_observado": obs, "estado": est,
                    "conservacion_columna": round(float(cons[col]), 4),
                })
            n_id = estados.count("identico")
            print(f"  {pos:>5} {ref:>4}  " +
                  "  ".join(f"{c:>9}" for c in celdas) +
                  f"   [{n_id}/{len(otros)} idénticos]")

    # --- contraste estadístico --------------------------------------------- #
    print("\n[4/4] Contraste estadístico de conservación")
    pos_func = sorted(set(SITIO_SUSTRATO) | set(CLUSTER_METAL) | set(SITIO_RADICAL))
    cols_func = {mapa[p] for p in pos_func if p in mapa}
    c_func = np.array([cons[c] for c in sorted(cols_func)])
    c_resto = np.array([cons[mapa[p]] for p in mapa
                        if mapa[p] not in cols_func])

    u, p_val = mannwhitneyu(c_func, c_resto, alternative="greater")
    print(f"  conservación media — sitios funcionales : "
          f"{c_func.mean():.3f}  (n={len(c_func)})")
    print(f"  conservación media — resto de la proteína: "
          f"{c_resto.mean():.3f}  (n={len(c_resto)})")
    print(f"  U de Mann-Whitney (unilateral 'mayor'): U={u:.1f}  p={p_val:.3e}")
    print(f"  posiciones funcionales 100% conservadas: "
          f"{int((c_func == 1.0).sum())}/{len(c_func)}")

    # --- salidas ------------------------------------------------------------ #
    cols = ["categoria", "pos_consulta", "residuo_consulta", "columna_aln",
            "secuencia", "organismo", "residuo_observado", "estado",
            "conservacion_columna"]
    with (DIR_RES / "residuos_funcionales.tsv").open("w") as fh:
        fh.write("\t".join(cols) + "\n")
        for f in filas_out:
            fh.write("\t".join(str(f[c]) for c in cols) + "\n")

    with (DIR_RES / "resumen_conservacion.tsv").open("w") as fh:
        fh.write("metrica\tvalor\n")
        fh.write(f"conservacion_media_sitios_funcionales\t{c_func.mean():.4f}\n")
        fh.write(f"conservacion_media_resto\t{c_resto.mean():.4f}\n")
        fh.write(f"n_sitios_funcionales\t{len(c_func)}\n")
        fh.write(f"n_sitios_funcionales_100pct\t{int((c_func==1.0).sum())}\n")
        fh.write(f"mannwhitney_U\t{u:.2f}\n")
        fh.write(f"mannwhitney_p\t{p_val:.4e}\n")

    # resumen por organismo
    with (DIR_RES / "integridad_por_organismo.tsv").open("w") as fh:
        fh.write("secuencia\torganismo\tidenticos\tconservativos\t"
                 "no_conservados\tgaps\ttotal\tintegridad_pct\n")
        print("\n" + "=" * 78)
        print("INTEGRIDAD DEL SITIO FUNCIONAL POR ORGANISMO")
        print("=" * 78)
        print(f"{'organismo':<42}{'idént.':>8}{'conserv.':>10}{'fallos':>8}"
              f"{'integridad':>12}")
        print("-" * 78)
        for r in otros:
            sub = [f for f in filas_out if f["secuencia"] == r.id]
            ci = sum(1 for f in sub if f["estado"] == "identico")
            cc = sum(1 for f in sub if f["estado"] == "conservativo")
            cn = sum(1 for f in sub if f["estado"] == "NO_CONSERVADO")
            cg = sum(1 for f in sub if f["estado"] == "GAP")
            integridad = 100.0 * (ci + cc) / len(sub)
            fh.write(f"{r.id}\t{etiquetas.get(r.id,'?')}\t{ci}\t{cc}\t"
                     f"{cn}\t{cg}\t{len(sub)}\t{integridad:.1f}\n")
            print(f"{etiquetas.get(r.id,'?')[:41]:<42}{ci:>8}{cc:>10}"
                  f"{cn+cg:>8}{integridad:>11.1f}%")
        print("=" * 78)

    figura(cons, mapa, DIR_FIG / "fig2_conservacion_residuos.png")
    print(f"\nTablas en {DIR_RES.relative_to(RAIZ)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
