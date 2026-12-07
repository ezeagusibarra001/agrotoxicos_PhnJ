#!/usr/bin/env python3
"""
01_descargar_datos.py — Adquisición reproducible de todos los datos primarios.

Descarga, con trazabilidad completa (URL + fecha + SHA256 en un MANIFEST):

  1. La secuencia consulta: PhnJ de Escherichia coli K-12 (UniProt P16688),
     en FASTA y su registro completo en JSON (anotaciones, features, cross-refs).
  2. Los proteomas blanco: un panel de organismos documentados en suelos
     agrícolas argentinos (ver justificación en README.md, sección Metodología).
  3. Las estructuras experimentales de referencia de PhnJ (PDB) y el modelo
     de AlphaFold de la consulta.
  4. El ligando: glifosato (PubChem CID 3496) en SDF 3D.

Uso:
    ./.venv/bin/python scripts/01_descargar_datos.py [--forzar]

El flag --forzar vuelve a descargar archivos que ya existen.
Sin él, el script es idempotente: saltea lo ya descargado.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import shutil
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

# --------------------------------------------------------------------------- #
# Rutas del proyecto
# --------------------------------------------------------------------------- #
RAIZ = Path(__file__).resolve().parent.parent
DIR_SEQ = RAIZ / "data" / "seq"
DIR_PROTEOMAS = RAIZ / "data" / "proteomas"
DIR_STRUCT = RAIZ / "data" / "struct"
DIR_LIGANDO = RAIZ / "data" / "ligand"
DIR_RAW = RAIZ / "data" / "raw"
MANIFEST = DIR_RAW / "MANIFEST.tsv"

# --------------------------------------------------------------------------- #
# Datos primarios
# --------------------------------------------------------------------------- #

#: Secuencia consulta del enunciado.
CONSULTA = "P16688"

#: Panel de proteomas blanco.
#:
#: Criterio de inclusión (justificado en la Metodología): los seis géneros
#: bacterianos aislados por Masotti et al. (2021, Sci Total Environ 774:145761)
#: de muestras ambientales de la región sojera argentina, capaces de crecer
#: usando glifosato como única fuente de fósforo. Para cada género se tomó el
#: proteoma de referencia de UniProt de una especie representativa de suelo.
#:
#: Se agrega, por su relevancia directa, el proteoma de Agrobacterium
#: tumefaciens CHLDO: el aislamiento argentino concreto de ese trabajo, cuyo
#: genoma fue depositado por el IBR-CONICET y en el que los autores
#: describieron un clúster phn inducible por glifosato.
#:
#: E. coli K-12 se incluye como control positivo interno: debe recuperar la
#: propia consulta con 100 % de identidad.
PROTEOMAS = [
    # (id_corto, tipo, identificador, organismo, genero, nota)
    ("CHLDO", "ncbi", "GCF_013358225.1",
     "Agrobacterium tumefaciens CHLDO", "Agrobacterium",
     "Aislamiento argentino (IBR-CONICET); clúster phn inducible por glifosato"),
    ("AGRO_C58", "uniprot", "UP000000813",
     "Agrobacterium fabrum C58", "Agrobacterium",
     "Cepa de referencia del género, de suelo"),
    ("ACHR_XYL", "uniprot", "UP000595916",
     "Achromobacter xylosoxidans", "Achromobacter",
     "Mejor degradador de glifosato junto a Agrobacterium y Ochrobactrum"),
    ("OCHR_49188", "uniprot", "UP000002301",
     "Ochrobactrum anthropi ATCC 49188", "Ochrobactrum",
     "Género entre los mejores degradadores; hoy Brucella anthropi"),
    ("PSEU_KT2440", "uniprot", "UP000000556",
     "Pseudomonas putida KT2440", "Pseudomonas",
     "Modelo de bacteria de suelo y de biorremediación"),
    ("ACIN_30006", "uniprot", "UP000013024",
     "Acinetobacter calcoaceticus DSM 30006", "Acinetobacter",
     "Género aislado de la zona sojera argentina"),
    ("PANT_LMG5342", "uniprot", "UP000007861",
     "Pantoea ananatis LMG 5342", "Pantoea",
     "Género aislado de la zona sojera argentina"),
    ("PANT_AGGL", "uniprot", "UP000254640",
     "Pantoea agglomerans", "Pantoea",
     "Especie epífita/rizosférica frecuente en suelos agrícolas"),
    ("ECOLI_K12", "uniprot", "UP000000625",
     "Escherichia coli K-12", "Escherichia",
     "CONTROL POSITIVO: organismo de la secuencia consulta"),
]

#: Estructuras experimentales de PhnJ depositadas en el PDB (según los
#: cross-references de UniProt P16688). 4XB6 es la de mayor resolución
#: obtenida por cristalografía de rayos X; las 7Z1* son de crio-EM del
#: complejo PhnGHIJ completo.
ESTRUCTURAS_PDB = [
    ("4XB6", "Rayos X, 1.70 A — complejo núcleo PhnGHIJ"),
    ("7Z15", "Crio-EM, 1.93 A — complejo C-P liasa"),
]

#: Ligando del docking. CID 3496 = glifosato (N-(fosfonometil)glicina).
LIGANDO_CID = 3496
LIGANDO_NOMBRE = "glifosato"


# --------------------------------------------------------------------------- #
# Utilidades
# --------------------------------------------------------------------------- #
def sha256(ruta: Path) -> str:
    """Devuelve el SHA256 de un archivo, para trazabilidad del dato primario."""
    h = hashlib.sha256()
    with ruta.open("rb") as fh:
        for bloque in iter(lambda: fh.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


_manifest: list[tuple[str, ...]] = []


def registrar(destino: Path, url: str, descripcion: str) -> None:
    """Agrega una entrada al MANIFEST de procedencia."""
    _manifest.append((
        str(destino.relative_to(RAIZ)),
        f"{destino.stat().st_size}",
        sha256(destino),
        datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        url,
        descripcion,
    ))


def descargar(url: str, destino: Path, descripcion: str,
              forzar: bool = False, intentos: int = 3) -> bool:
    """Descarga `url` a `destino`. Idempotente salvo que `forzar` sea True."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    if destino.exists() and destino.stat().st_size > 0 and not forzar:
        print(f"  = ya existe  {destino.relative_to(RAIZ)}")
        registrar(destino, url, descripcion)
        return True

    for intento in range(1, intentos + 1):
        try:
            print(f"  > bajando    {destino.relative_to(RAIZ)}", flush=True)
            resp = requests.get(url, timeout=180, stream=True,
                                headers={"User-Agent": "phnJ-homology-pipeline/1.0"})
            resp.raise_for_status()
            tmp = destino.with_suffix(destino.suffix + ".parcial")
            with tmp.open("wb") as fh:
                for trozo in resp.iter_content(1 << 16):
                    fh.write(trozo)
            tmp.replace(destino)
            registrar(destino, url, descripcion)
            return True
        except Exception as exc:                                  # noqa: BLE001
            print(f"    ! intento {intento}/{intentos} falló: {exc}")
            if intento < intentos:
                time.sleep(3 * intento)
    print(f"    X NO SE PUDO DESCARGAR: {url}")
    return False


def descomprimir_gz(origen: Path, destino: Path) -> None:
    """Descomprime un .gz dejando el original."""
    if destino.exists() and destino.stat().st_size > 0:
        return
    with gzip.open(origen, "rb") as fin, destino.open("wb") as fout:
        shutil.copyfileobj(fin, fout)


# --------------------------------------------------------------------------- #
# Bloques de descarga
# --------------------------------------------------------------------------- #
def bajar_consulta(forzar: bool) -> None:
    """Secuencia consulta PhnJ (P16688): FASTA + registro UniProt completo."""
    print("\n[1/4] Secuencia consulta — PhnJ de E. coli K-12 (P16688)")
    descargar(f"https://rest.uniprot.org/uniprotkb/{CONSULTA}.fasta",
              DIR_SEQ / f"{CONSULTA}.fasta",
              "Secuencia consulta PhnJ E. coli K-12", forzar)
    descargar(f"https://rest.uniprot.org/uniprotkb/{CONSULTA}.json",
              DIR_RAW / f"{CONSULTA}.json",
              "Registro UniProt completo de la consulta", forzar)


def bajar_proteomas(forzar: bool) -> None:
    """Proteomas blanco del panel de organismos de suelos argentinos."""
    print("\n[2/4] Proteomas blanco (panel de suelos agrícolas argentinos)")
    for corto, tipo, ident, organismo, _genero, _nota in PROTEOMAS:
        print(f"  -- {corto}: {organismo}")
        destino = DIR_PROTEOMAS / f"{corto}.fasta"

        if tipo == "uniprot":
            url = ("https://rest.uniprot.org/uniprotkb/stream"
                   f"?query=proteome:{ident}&format=fasta&compressed=false")
            descargar(url, destino, f"Proteoma UniProt {ident} — {organismo}", forzar)

        elif tipo == "ncbi":
            # RefSeq: .../GCF/013/358/225/GCF_..._ASM...v1/GCF_..._protein.faa.gz
            acc = ident
            num = acc.split("_")[1].split(".")[0]
            tramos = "/".join(num[i:i + 3] for i in range(0, 9, 3))
            base = f"https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/{tramos}/"
            # el nombre de carpeta incluye el assembly name: se resuelve listando
            try:
                idx = requests.get(base, timeout=60).text
                carpeta = next(l.split('href="')[1].split('"')[0]
                               for l in idx.splitlines()
                               if acc in l and 'href="' in l)
            except Exception as exc:                              # noqa: BLE001
                print(f"    X no se pudo resolver la carpeta de {acc}: {exc}")
                continue
            url = f"{base}{carpeta}{carpeta.rstrip('/')}_protein.faa.gz"
            gz = DIR_PROTEOMAS / f"{corto}.faa.gz"
            if descargar(url, gz, f"Proteoma RefSeq {acc} — {organismo}", forzar):
                descomprimir_gz(gz, destino)
                print(f"    descomprimido -> {destino.relative_to(RAIZ)}")


def bajar_estructuras(forzar: bool) -> None:
    """Estructuras experimentales de PhnJ + modelo AlphaFold de la consulta."""
    print("\n[3/4] Estructuras de referencia")
    for pdb_id, desc in ESTRUCTURAS_PDB:
        descargar(f"https://files.rcsb.org/download/{pdb_id}.pdb",
                  DIR_STRUCT / f"{pdb_id}.pdb",
                  f"PDB {pdb_id} — {desc}", forzar)
    # La versión del modelo de AlphaFold DB cambia con cada release (hoy v6),
    # así que se resuelve la URL por API en lugar de fijarla a mano.
    url_af, version_af = resolver_alphafold(CONSULTA)
    if url_af:
        descargar(url_af, DIR_STRUCT / f"AF-{CONSULTA}-F1.pdb",
                  f"Modelo AlphaFold DB v{version_af} de la consulta "
                  "(referencia de calidad del modelado)", forzar)


def resolver_alphafold(accesion: str) -> tuple[str | None, str | None]:
    """Devuelve (url_pdb, version) del modelo vigente en AlphaFold DB.

    Se consulta la API en vez de construir la URL a mano porque el sufijo de
    versión (`_v4`, `_v6`, ...) cambia en cada release de la base y una URL
    fija deja de resolver.
    """
    try:
        resp = requests.get(
            f"https://alphafold.ebi.ac.uk/api/prediction/{accesion}",
            timeout=60, headers={"User-Agent": "phnJ-homology-pipeline/1.0"})
        resp.raise_for_status()
        reg = resp.json()[0]
        return reg["pdbUrl"], str(reg.get("latestVersion", "?"))
    except Exception as exc:                                      # noqa: BLE001
        print(f"    ! no se pudo resolver AlphaFold para {accesion}: {exc}")
        return None, None


def bajar_ligando(forzar: bool) -> None:
    """Glifosato en 3D desde PubChem."""
    print(f"\n[4/4] Ligando — {LIGANDO_NOMBRE} (PubChem CID {LIGANDO_CID})")
    base = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{LIGANDO_CID}"
    descargar(f"{base}/SDF?record_type=3d",
              DIR_LIGANDO / f"{LIGANDO_NOMBRE}_3d.sdf",
              f"{LIGANDO_NOMBRE} conformero 3D (PubChem)", forzar)
    descargar(f"{base}/property/"
              "MolecularFormula,MolecularWeight,CanonicalSMILES,IsomericSMILES,"
              "InChIKey,XLogP,TPSA,HBondDonorCount,HBondAcceptorCount,"
              "RotatableBondCount/JSON",
              DIR_RAW / f"{LIGANDO_NOMBRE}_propiedades.json",
              f"Propiedades fisicoquímicas de {LIGANDO_NOMBRE}", forzar)


def escribir_manifest() -> None:
    """Deja constancia de qué se bajó, de dónde y cuándo."""
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST.open("w") as fh:
        fh.write("archivo\tbytes\tsha256\tdescargado_utc\turl\tdescripcion\n")
        for fila in _manifest:
            fh.write("\t".join(fila) + "\n")
    print(f"\nMANIFEST con {len(_manifest)} archivos -> "
          f"{MANIFEST.relative_to(RAIZ)}")


def resumen() -> None:
    """Imprime el tamaño de cada proteoma descargado."""
    print("\n" + "=" * 72)
    print(f"{'ID':<14}{'organismo':<42}{'proteínas':>10}")
    print("=" * 72)
    total = 0
    for corto, _t, _i, organismo, _g, _n in PROTEOMAS:
        ruta = DIR_PROTEOMAS / f"{corto}.fasta"
        n = 0
        if ruta.exists():
            with ruta.open() as fh:
                n = sum(1 for l in fh if l.startswith(">"))
        total += n
        print(f"{corto:<14}{organismo[:41]:<42}{n:>10,}")
    print("=" * 72)
    print(f"{'TOTAL':<56}{total:>10,} secuencias en el espacio de búsqueda")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--forzar", action="store_true",
                    help="re-descargar archivos que ya existen")
    args = ap.parse_args()

    for d in (DIR_SEQ, DIR_PROTEOMAS, DIR_STRUCT, DIR_LIGANDO, DIR_RAW):
        d.mkdir(parents=True, exist_ok=True)

    bajar_consulta(args.forzar)
    bajar_proteomas(args.forzar)
    bajar_estructuras(args.forzar)
    bajar_ligando(args.forzar)
    escribir_manifest()
    resumen()
    return 0


if __name__ == "__main__":
    sys.exit(main())
