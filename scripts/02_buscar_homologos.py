#!/usr/bin/env python3
"""
02_buscar_homologos.py — Búsqueda de homólogos de PhnJ con criterios explícitos.

ESTRATEGIA
----------
El enunciado pide homólogos en "organismos de desarrollo natural en suelos
argentinos". Para que eso sea un criterio verificable y no una impresión, el
espacio de búsqueda se define *a priori* (script 01) como los proteomas de los
seis géneros que Masotti et al. (2021) aislaron de la región sojera argentina
creciendo con glifosato como única fuente de fósforo, más el aislamiento
argentino concreto Agrobacterium tumefaciens CHLDO, más E. coli K-12 como
control positivo.

Sobre ese espacio se corre BLASTP y se aplica un embudo de filtros explícitos:

  F1. Significancia estadística ....... E-value <= 1e-10
  F2. Homología de dominio completo ... cobertura de la consulta >= 70 %
  F3. Fuera de la "twilight zone" ..... identidad >= 30 %
  F4. Ortología por mejor hit recíproco (RBH) contra el proteoma de E. coli K-12

JUSTIFICACIÓN DE LOS UMBRALES
-----------------------------
F1: con una consulta de 281 aa contra ~46.000 secuencias, 1e-10 deja el
    E-value varios órdenes de magnitud por debajo del ruido esperable por azar;
    es el umbral habitual para asignación funcional por homología y es mucho
    más estricto que el 1e-5 de uso general.
F2: PhnJ es una proteína de dominio único (Pfam PF06007, InterPro IPR010306).
    Exigir 70 % de cobertura evita arrastrar coincidencias locales o parciales
    que no reconstituyen el plegamiento completo ni, por lo tanto, el sitio
    activo que después se va a modelar y usar en docking.
F3: por debajo de ~25-30 % de identidad la relación evolutiva deja de ser
    confiablemente deducible de la secuencia ("twilight zone", Rost 1999).
    30 % es el piso aceptado para transferir anotación funcional y, a la vez,
    el rango en que el modelado por homología sigue siendo válido.
F4: E-value e identidad altos indican homología, no necesariamente *ortología*.
    El mejor hit recíproco distingue el ortólogo verdadero (misma función,
    heredada por descendencia vertical) de parálogos de la misma familia. Es el
    criterio operativo estándar para asignación funcional entre genomas.

Uso:
    ./.venv/bin/python scripts/02_buscar_homologos.py
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIR_PROTEOMAS = RAIZ / "data" / "proteomas"
DIR_SEQ = RAIZ / "data" / "seq"
DIR_BLAST = RAIZ / "data" / "blastdb"
DIR_RES = RAIZ / "results" / "homologos"

CONSULTA_FASTA = DIR_SEQ / "P16688.fasta"

# --------------------------------------------------------------------------- #
# Umbrales del embudo (ver justificación en el docstring)
# --------------------------------------------------------------------------- #
MAX_EVALUE = 1e-10
MIN_COBERTURA = 70.0
MIN_IDENTIDAD = 30.0

#: Metadatos del panel. Debe coincidir con PROTEOMAS de 01_descargar_datos.py.
PANEL = {
    "CHLDO":        ("Agrobacterium tumefaciens CHLDO", "Agrobacterium"),
    "AGRO_C58":     ("Agrobacterium fabrum C58", "Agrobacterium"),
    "ACHR_XYL":     ("Achromobacter xylosoxidans", "Achromobacter"),
    "OCHR_49188":   ("Ochrobactrum anthropi ATCC 49188", "Ochrobactrum"),
    "PSEU_KT2440":  ("Pseudomonas putida KT2440", "Pseudomonas"),
    "ACIN_30006":   ("Acinetobacter calcoaceticus DSM 30006", "Acinetobacter"),
    "PANT_LMG5342": ("Pantoea ananatis LMG 5342", "Pantoea"),
    "PANT_AGGL":    ("Pantoea agglomerans", "Pantoea"),
    "ECOLI_K12":    ("Escherichia coli K-12", "Escherichia"),
}

CAMPOS = ("qseqid sseqid pident length mismatch gapopen qstart qend "
          "sstart send evalue bitscore qcovs qlen slen")
COLS = CAMPOS.split()


def correr(cmd: list[str], descripcion: str) -> str:
    """Ejecuta un comando externo y aborta con mensaje claro si falla."""
    print(f"  $ {' '.join(cmd[:3])} ...", flush=True)
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"ERROR en {descripcion}:\n{res.stderr[:2000]}", file=sys.stderr)
        sys.exit(1)
    return res.stdout


# --------------------------------------------------------------------------- #
# 1. Construcción de la base de datos
# --------------------------------------------------------------------------- #
def construir_bases() -> tuple[Path, Path]:
    """Concatena el panel en una sola base BLAST y arma otra sólo con E. coli.

    Cada identificador se reescribe como `IDPANEL|accesion` para poder
    rastrear, en cualquier hit, de qué organismo del panel proviene.
    La base de E. coli se usa aparte para el test de mejor hit recíproco.
    """
    DIR_BLAST.mkdir(parents=True, exist_ok=True)
    combinado = DIR_BLAST / "panel_argentino.fasta"
    ecoli = DIR_BLAST / "ecoli_k12.fasta"

    n_total = 0
    with combinado.open("w") as out:
        for corto in PANEL:
            ruta = DIR_PROTEOMAS / f"{corto}.fasta"
            if not ruta.exists():
                print(f"  ! falta {ruta.name}, se omite")
                continue
            n_org = 0
            with ruta.open() as fh:
                for linea in fh:
                    if linea.startswith(">"):
                        crudo = linea[1:].strip()
                        # UniProt: sp|ACC|NAME desc  /  RefSeq: WP_xxx.1 desc
                        partes = crudo.split("|")
                        acc = partes[1] if len(partes) >= 3 else crudo.split()[0]
                        desc = crudo.split(" ", 1)[1] if " " in crudo else ""
                        out.write(f">{corto}|{acc} {desc}\n")
                        n_org += 1
                    else:
                        out.write(linea)
            n_total += n_org
            print(f"  + {corto:<14} {n_org:>6,} secuencias")

    print(f"  = total {n_total:,} secuencias en la base del panel")
    shutil_copy(DIR_PROTEOMAS / "ECOLI_K12.fasta", ecoli)

    correr(["makeblastdb", "-in", str(combinado), "-dbtype", "prot",
            "-out", str(DIR_BLAST / "panel"), "-title", "panel_argentino",
            "-parse_seqids"], "makeblastdb panel")
    correr(["makeblastdb", "-in", str(ecoli), "-dbtype", "prot",
            "-out", str(DIR_BLAST / "ecoli"), "-title", "ecoli_k12"],
           "makeblastdb ecoli")
    return DIR_BLAST / "panel", DIR_BLAST / "ecoli"


def shutil_copy(origen: Path, destino: Path) -> None:
    destino.write_bytes(origen.read_bytes())


# --------------------------------------------------------------------------- #
# 2. BLASTP directo
# --------------------------------------------------------------------------- #
def blastp(consulta: Path, base: Path, salida: Path,
           evalue: float = 1e-3, max_hits: int = 500) -> list[dict]:
    """Corre blastp y devuelve los hits como lista de diccionarios."""
    correr(["blastp", "-query", str(consulta), "-db", str(base),
            "-evalue", str(evalue), "-max_target_seqs", str(max_hits),
            "-outfmt", f"6 {CAMPOS}", "-out", str(salida),
            "-num_threads", "8"], f"blastp vs {base.name}")
    hits = []
    if salida.exists():
        for linea in salida.read_text().splitlines():
            if not linea.strip():
                continue
            vals = linea.split("\t")
            d = dict(zip(COLS, vals))
            for k in ("pident", "evalue", "bitscore", "qcovs"):
                d[k] = float(d[k])
            for k in ("length", "qlen", "slen"):
                d[k] = int(d[k])
            hits.append(d)
    return hits


def mejor_por_sujeto(hits: list[dict]) -> list[dict]:
    """Conserva, para cada secuencia sujeto, su mejor HSP (mayor bitscore)."""
    mejores: dict[str, dict] = {}
    for h in hits:
        prev = mejores.get(h["sseqid"])
        if prev is None or h["bitscore"] > prev["bitscore"]:
            mejores[h["sseqid"]] = h
    return sorted(mejores.values(), key=lambda h: -h["bitscore"])


# --------------------------------------------------------------------------- #
# 3. Embudo de filtros
# --------------------------------------------------------------------------- #
def aplicar_embudo(hits: list[dict]) -> tuple[list[dict], list[tuple[str, int]]]:
    """Aplica F1-F3 y devuelve (sobrevivientes, traza del embudo)."""
    traza = [("hits crudos (E<=1e-3)", len(hits))]

    f1 = [h for h in hits if h["evalue"] <= MAX_EVALUE]
    traza.append((f"F1 E-value <= {MAX_EVALUE:g}", len(f1)))

    f2 = [h for h in f1 if h["qcovs"] >= MIN_COBERTURA]
    traza.append((f"F2 cobertura >= {MIN_COBERTURA:g}%", len(f2)))

    f3 = [h for h in f2 if h["pident"] >= MIN_IDENTIDAD]
    traza.append((f"F3 identidad >= {MIN_IDENTIDAD:g}%", len(f3)))

    return f3, traza


def test_rbh(candidatos: list[dict], base_panel: Path,
             base_ecoli: Path) -> list[dict]:
    """Test de mejor hit recíproco (F4) contra el proteoma de E. coli K-12.

    Para cada candidato se extrae su secuencia de la base del panel y se la
    usa como consulta contra E. coli. El candidato es ortólogo si su mejor hit
    en E. coli es la propia consulta P16688 (phnJ).
    """
    DIR_RES.mkdir(parents=True, exist_ok=True)
    tmp_dir = DIR_RES / "rbh"
    tmp_dir.mkdir(exist_ok=True)

    aprobados = []
    for cand in candidatos:
        sid = cand["sseqid"]
        seguro = sid.replace("|", "_").replace(".", "_")
        fa = tmp_dir / f"{seguro}.fasta"

        res = subprocess.run(
            ["blastdbcmd", "-db", str(base_panel), "-entry", sid],
            capture_output=True, text=True)
        if res.returncode != 0 or not res.stdout.startswith(">"):
            cand["rbh"] = "ERROR_EXTRACCION"
            cand["rbh_mejor_hit"] = "-"
            continue
        fa.write_text(res.stdout)

        atras = blastp(fa, base_ecoli, tmp_dir / f"{seguro}_vs_ecoli.tsv",
                       evalue=1e-3, max_hits=20)
        if not atras:
            cand["rbh"] = "NO"
            cand["rbh_mejor_hit"] = "sin hits"
            continue

        mejor = mejor_por_sujeto(atras)[0]
        acc_mejor = mejor["sseqid"].split("|")[1] if "|" in mejor["sseqid"] \
            else mejor["sseqid"]
        cand["rbh_mejor_hit"] = acc_mejor
        cand["rbh_identidad"] = mejor["pident"]
        if acc_mejor == "P16688":
            cand["rbh"] = "SI"
            aprobados.append(cand)
        else:
            cand["rbh"] = "NO"

    return aprobados


# --------------------------------------------------------------------------- #
# 4. Salida
# --------------------------------------------------------------------------- #
def anotar(cand: dict) -> dict:
    """Agrega organismo y género a partir del prefijo del identificador."""
    corto = cand["sseqid"].split("|")[0]
    org, genero = PANEL.get(corto, ("desconocido", "desconocido"))
    cand["panel_id"] = corto
    cand["organismo"] = org
    cand["genero"] = genero
    cand["accesion"] = cand["sseqid"].split("|")[1] if "|" in cand["sseqid"] \
        else cand["sseqid"]
    return cand


def main() -> int:
    DIR_RES.mkdir(parents=True, exist_ok=True)
    if not CONSULTA_FASTA.exists():
        print("Falta la consulta. Corré primero scripts/01_descargar_datos.py")
        return 1

    print("=" * 74)
    print("BÚSQUEDA DE HOMÓLOGOS DE PhnJ (P16688) EN EL PANEL ARGENTINO")
    print("=" * 74)

    print("\n[1/4] Construyendo bases BLAST")
    base_panel, base_ecoli = construir_bases()

    print("\n[2/4] BLASTP de la consulta contra el panel")
    crudos = blastp(CONSULTA_FASTA, base_panel,
                    DIR_RES / "blastp_panel_crudo.tsv")
    hits = mejor_por_sujeto(crudos)
    print(f"  {len(crudos)} HSPs -> {len(hits)} secuencias sujeto distintas")

    print("\n[3/4] Aplicando embudo de filtros")
    sobrevivientes, traza = aplicar_embudo(hits)
    for etiqueta, n in traza:
        print(f"  {etiqueta:<34} {n:>5}")

    print("\n[4/4] Test de mejor hit recíproco (F4) contra E. coli K-12")
    sobrevivientes = [anotar(c) for c in sobrevivientes]
    aprobados = test_rbh(sobrevivientes, base_panel, base_ecoli)
    traza.append(("F4 mejor hit recíproco = phnJ", len(aprobados)))
    print(f"  ortólogos confirmados: {len(aprobados)}")

    # --- tabla de candidatos ------------------------------------------------ #
    cols = ["panel_id", "accesion", "organismo", "genero", "pident", "qcovs",
            "evalue", "bitscore", "length", "slen", "rbh", "rbh_mejor_hit"]
    salida = DIR_RES / "candidatos.tsv"
    with salida.open("w") as fh:
        fh.write("\t".join(cols) + "\n")
        for c in sorted(sobrevivientes, key=lambda x: -x["bitscore"]):
            fh.write("\t".join(str(c.get(k, "")) for k in cols) + "\n")

    with (DIR_RES / "embudo.tsv").open("w") as fh:
        fh.write("filtro\tsecuencias\n")
        for etiqueta, n in traza:
            fh.write(f"{etiqueta}\t{n}\n")

    (DIR_RES / "criterios.json").write_text(json.dumps({
        "max_evalue": MAX_EVALUE,
        "min_cobertura_consulta_pct": MIN_COBERTURA,
        "min_identidad_pct": MIN_IDENTIDAD,
        "ortologia": "mejor hit recíproco contra proteoma de E. coli K-12",
        "espacio_busqueda_secuencias": sum(
            1 for l in (DIR_BLAST / "panel_argentino.fasta").read_text()
            .splitlines() if l.startswith(">")),
        "proteomas": len(PANEL),
    }, indent=2, ensure_ascii=False))

    # --- resumen en pantalla ------------------------------------------------ #
    print("\n" + "=" * 74)
    print("CANDIDATOS QUE PASAN TODOS LOS FILTROS")
    print("=" * 74)
    print(f"{'organismo':<40}{'accesión':<12}{'id%':>7}{'cob%':>7}"
          f"{'E-value':>11}  RBH")
    print("-" * 74)
    for c in sorted(sobrevivientes, key=lambda x: -x["bitscore"]):
        print(f"{c['organismo'][:39]:<40}{c['accesion']:<12}"
              f"{c['pident']:>7.1f}{c['qcovs']:>7.0f}"
              f"{c['evalue']:>11.1e}  {c['rbh']}")
    print("=" * 74)
    print(f"\nTablas escritas en {DIR_RES.relative_to(RAIZ)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
