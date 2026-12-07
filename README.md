# Búsqueda de candidatos bacterianos para la biorremediación de glifosato en suelos argentinos

### Asignación por homología y análisis estructural del sitio de unión de la C–P liasa PhnJ

**Trabajo Práctico Final — Bioinformática — Universidad Nacional de Quilmes — 2.º cuatrimestre 2026**

**Integrantes:** *(completar: Nombre Apellido — usuario de GitHub)*

**Fecha:** diciembre de 2026 · **Repositorio:** este mismo

---

## Resumen

El glifosato es un fosfonato: su estabilidad ambiental proviene del enlace
carbono–fósforo, que la química del suelo no rompe con facilidad y que sólo
unas pocas maquinarias enzimáticas bacterianas pueden escindir. La principal es
la C–P liasa codificada por el operón *phn*, cuya subunidad catalítica es
**PhnJ**. Partiendo de PhnJ de *Escherichia coli* K-12 (UniProt **P16688**), se
buscaron ortólogos en un panel de proteomas de bacterias documentadas en suelos
agrícolas argentinos, se verificó la conservación de los residuos funcionales,
se construyeron modelos estructurales por homología y se acopló glifosato en el
sitio activo.

De 45.803 secuencias analizadas se recuperaron **cinco ortólogos** (identidad
75,8–89,3 %), todos confirmados por mejor hit recíproco. Las **22 posiciones
funcionales** derivadas de las estructuras experimentales están **100 %
conservadas** en los cinco (frente a 83,9 % en el resto de la proteína;
U de Mann-Whitney, p = 4,5 × 10⁻⁵). Los modelos tienen 96,7–98,2 % de residuos
en región favorecida de Ramachandran, cero atípicos y cero choques estéricos, y
concuerdan con modelos independientes de AlphaFold DB (RMSD 1,26–1,45 Å).

El hallazgo metodológico central es que **el sitio activo de PhnJ no está
completo en la subunidad aislada**: el protocolo de docking sólo reproduce la
pose cristalográfica del producto cuando se incluye la subunidad PhnI
(RMSD **0,54 Å**, frente a 2,24 Å con PhnJ sola). Sobre ese sitio validado, los
cinco candidatos unen glifosato con afinidades de −6,51 a −6,64 kcal/mol,
comparables a la referencia experimental de *E. coli* (−7,15 kcal/mol).

Se concluye que los cinco son candidatos estructuralmente válidos, pero que
**la afinidad calculada no los discrimina entre sí**. El criterio que sí
discrimina es la convergencia entre conservación del sitio y evidencia
experimental previa, y por ese criterio se propone a ***Agrobacterium
tumefaciens* CHLDO** como candidato prioritario.

---

## 1. Introducción

### 1.1. El problema

El glifosato (N-(fosfonometil)glicina) es el herbicida más usado en la
Argentina, y su presencia en suelos agrícolas está documentada de manera
sistemática. Aparicio et al. (2013) reportaron concentraciones de 35 a
1.502 µg kg⁻¹ de glifosato y de 299 a 2.256 µg kg⁻¹ de AMPA en suelos
argentinos. Primost et al. (2017) encontraron máximos de 8.105 µg kg⁻¹ de
glifosato y 38.939 µg kg⁻¹ de AMPA en la región pampeana mesopotámica, y
calificaron a ambos compuestos como contaminantes **"pseudo-persistentes"**:
las tasas de aplicación superan a las de disipación, de modo que el suelo
acumula el herbicida aunque cada molécula individual se degrade.

La contaminación no queda confinada al lote. Aparicio et al. (2013) señalaron
que las concentraciones son mayores en superficie, donde el material queda
expuesto a erosión hídrica y eólica; Mendez et al. (2017) detectaron glifosato
y AMPA en el **polvo respirable** emitido por suelos agrícolas de la región
semiárida central.

Sobre los efectos en salud hay evidencia que motiva la remediación. El
meta-análisis de Zhang et al. (2019) reportó un incremento del 41 % en el
riesgo de linfoma no Hodgkin (meta-RR = 1,41; IC 95 %: 1,13–1,75) en
exposiciones acumuladas altas. Paganelli et al. (2010), en el trabajo de Andrés
Carrasco, describieron malformaciones craneofaciales, microftalmia, microcefalia
y acortamiento del tronco embrionario en embriones de anfibios y pollos a
concentraciones hasta 1.500 veces inferiores a las de uso agrícola, y
propusieron la interferencia con la señalización del ácido retinoico como
mecanismo.

### 1.2. Por qué PhnJ

La estabilidad del glifosato reside en su **enlace C–P**, que es
termodinámicamente fuerte y resistente a hidrólisis química, fotólisis y
degradación térmica. Las bacterias disponen de dos rutas principales:

1. **Ruta del AMPA** — la glifosato oxidorreductasa corta el enlace C–N y
   libera AMPA, que es a su vez un fosfonato persistente. Esta ruta cambia un
   contaminante por otro.
2. **Ruta de la sarcosina** — la **C–P liasa** escinde directamente el enlace
   C–P, liberando fosfato inorgánico y sarcosina, ambos metabolitos comunes.
   Esta ruta **mineraliza** el herbicida.

La segunda es la deseable para biorremediación, y su enzima clave es la C–P
liasa del operón *phn*. Hove-Jensen, Zechel y Jochimsen (2014) revisaron
específicamente la utilización de glifosato como fuente de fósforo por esta vía.

Dentro del complejo, **PhnJ** es la subunidad que ejecuta la ruptura. Kamat,
Williams y Raushel (2011) establecieron la secuencia de reacciones y mostraron
que PhnJ convierte α-D-ribosa-1-metilfosfonato-5-fosfato (PRPn) en
α-D-ribosa-1,2-cíclico-fosfato-5-fosfato (PRcP) más metano, mediante un
mecanismo **radicalario** dependiente de S-adenosil-L-metionina. Seweryn et al.
(2015) resolvieron la estructura cristalográfica del complejo núcleo PhnGHIJ, y
Amstrup et al. (2023) describieron por crio-EM el remodelado del complejo por
las ATPasas PhnK/PhnL, señalando que el sitio activo y de unión a metal se ubica
**en la interfaz entre PhnI y PhnJ** — un dato que, como se verá, resultó
decisivo para el diseño del docking.

### 1.3. Por qué estos organismos

El enunciado pide candidatos "de desarrollo natural en suelos argentinos". Para
que eso sea un criterio verificable y no una impresión, se lo ancló en
evidencia experimental local: **Masotti et al. (2021)**, del IBR-CONICET y la
Universidad Nacional de Rosario, aislaron 13 cepas bacterianas de muestras
ambientales de la región sojera argentina capaces de crecer usando un herbicida
formulado con glifosato como **única fuente de fósforo**. Esas cepas pertenecen
a seis géneros: *Acinetobacter*, *Achromobacter*, *Agrobacterium*,
*Ochrobactrum*, *Pantoea* y *Pseudomonas*. El mejor desempeño degradativo
correspondió a *Achromobacter*, *Agrobacterium* y *Ochrobactrum*.

Ese trabajo además secuenció el genoma de ***Agrobacterium tumefaciens* CHLDO**,
el degradador más eficiente, y encontró en él un clúster *phn* cuyos genes se
expresan fuertemente en presencia del herbicida. Masotti et al. (2024)
profundizaron después en su respuesta regulatoria al glifosato.

### 1.4. Objetivo

Identificar, entre organismos con respaldo experimental de presencia y
actividad en suelos agrícolas argentinos, ortólogos de PhnJ cuyo sitio activo
esté conservado y sea capaz de alojar glifosato, y jerarquizarlos como
candidatos para estrategias de biorremediación.

---

## 2. Metodología

Todo el análisis es reproducible con los scripts de `scripts/`, numerados en
orden de ejecución. Cada dato primario queda registrado en
`data/raw/MANIFEST.tsv` con su URL de origen, fecha de descarga y SHA256.

### 2.1. Datos de entrada (`01_descargar_datos.py`)

| Dato | Origen | Justificación |
|---|---|---|
| Secuencia consulta PhnJ | UniProt **P16688** | La especificada en el enunciado |
| 9 proteomas | UniProt Proteomes / RefSeq | Define el espacio de búsqueda (§2.2) |
| Estructura **4XB6** (rayos X, 1,70 Å) | RCSB PDB | Mayor resolución; define el sitio metálico |
| Estructura **7Z15** (crio-EM, 1,93 Å) | RCSB PDB | **Contiene el producto de la reacción unido**; define el sitio de sustrato y es el molde del modelado |
| Glifosato 3D | PubChem **CID 3496** | Ligando del docking |

**Composición del panel.** Se tomó el proteoma de referencia de una especie de
suelo representativa de cada uno de los seis géneros de Masotti et al. (2021),
más el proteoma del aislamiento argentino **CHLDO** (ensamblado
`GCF_013358225.1`, depositado por el IBR-CONICET), más *E. coli* K-12 como
**control positivo interno**: el pipeline debe recuperar la propia consulta con
100 % de identidad, y si no lo hace, está mal. Total: **45.803 secuencias**.

### 2.2. Búsqueda de homólogos (`02_buscar_homologos.py`)

**Herramienta: BLASTP 2.17.0+ local.** Se eligió BLAST local sobre un panel
definido *a priori* en lugar de una búsqueda global contra `nr`, porque el
objetivo no es describir la familia PhnJ en todo el árbol de la vida sino
responder una pregunta acotada —¿qué organismos de suelos argentinos tienen
este ortólogo?— y porque el panel local hace la búsqueda determinista y
reproducible, sin depender de la versión de una base remota ni de colas de
servidor.

Se aplicó un **embudo de filtros explícitos**:

| Filtro | Umbral | Justificación |
|---|---|---|
| **F1** Significancia | E-value ≤ 1 × 10⁻¹⁰ | Con una consulta de 281 aa contra ~46.000 secuencias, queda varios órdenes por debajo del ruido esperable por azar; mucho más estricto que el 1e-5 de uso general |
| **F2** Cobertura | ≥ 70 % de la consulta | PhnJ es de dominio único (Pfam PF06007). Exigir cobertura alta descarta coincidencias parciales que no reconstituyen el plegamiento ni el sitio activo que después se modela |
| **F3** Identidad | ≥ 30 % | Piso aceptado para transferir anotación funcional, por encima de la *twilight zone* (Rost, 1999), y rango en que el modelado por homología sigue siendo válido |
| **F4** Ortología | Mejor hit recíproco (RBH) contra *E. coli* K-12 | Identidad alta indica homología, **no ortología**. El RBH distingue el ortólogo verdadero de parálogos de la misma familia |

### 2.3. Residuos funcionales (`03_residuos_cataliticos.py`)

**El punto metodológico más importante del trabajo: los residuos catalíticos no
se tomaron de la bibliografía ni de la anotación de UniProt — que para P16688
no incluye ni `ACT_SITE` ni `METAL` — sino que se derivaron de evidencia
estructural primaria.**

- **Sitio de sustrato (17 residuos).** Se identificaron los residuos de PhnJ a
  ≤ 4,5 Å del ligando **I9X** (α-D-ribosa-1,2-cíclico-fosfato-5-fosfato, el
  *producto de la reacción*) tal como está unido en la cadena D de 7Z15. Los
  contactos resultaron **idénticos en las dos copias de PhnJ del complejo**
  (cadenas D y H), lo que da consistencia interna a la asignación.
- **Clúster metálico (4 cisteínas).** En la cadena D de 4XB6, un ion metálico
  está coordinado tetraédricamente por **Cys241, Cys244, Cys266 y Cys272**
  (distancias S–metal de 2,19 a 2,41 Å). En el cristal el metal modelado es Zn,
  en lugar del clúster [4Fe-4S] fisiológico.
- **Sitio del radical.** **Gly32**, descrita en la bibliografía estructural de
  la familia como la glicina que forma el radical glicilo.

Los tres centros están **espacialmente separados**: el ligando queda a 18,3 Å
del Cα de Gly32 y a 25,8 Å del metal, de modo que se evalúan por separado.

**Herramienta: MAFFT en modo L-INS-i** (`--localpair --maxiterate 1000`), el
modo de mayor exactitud, apropiado para un conjunto pequeño de secuencias
homólogas de longitud similar. Cada posición funcional de la consulta se
proyectó sobre la columna correspondiente del alineamiento. Se contrastó
estadísticamente la conservación de las posiciones funcionales contra el resto
de la proteína con la **U de Mann-Whitney** (unilateral).

### 2.4. Modelado estructural (`04_modelado_calidad.py`)

**Decisión y descarte documentado.** Primero se evaluó **ESMFold** (API de ESM
Atlas) como método uniforme aplicable a los seis. Se lo **descartó con
evidencia**: sobre la propia consulta, su modelo se aparta **21,7 Å** (RMSD de
Cα) de la estructura experimental de PhnJ, frente a **0,94 Å** del modelo de
AlphaFold DB. Un modelo con ese error es inservible para analizar un sitio de
unión. El registro de esa comparación está en el historial del repositorio.

Se optó entonces por **modelado comparativo**, que aquí está en su escenario
ideal: existe una estructura experimental de la propia proteína consulta a
1,93 Å y los candidatos tienen 75–89 % de identidad con ella, muy por encima
del ~30 % en que la homología deja de ser confiable.

| Paso | Herramienta | Justificación |
|---|---|---|
| Molde | 7Z15 cadena D (278 residuos) | Estructura experimental de PhnJ **con el producto unido**; único molde para todos, de modo que las métricas sean comparables |
| Correspondencia | Alineamiento MAFFT del paso 03 | Con 75–89 % de identidad la correspondencia es inequívoca |
| Sustitución de residuos | **PDBFixer** | Reemplaza el residuo y reconstruye los átomos faltantes de la cadena lateral desde las plantillas del campo de fuerzas |
| Relajación | **OpenMM 8.6.1**, Amber14 + solvente implícito GBn2 | Resuelve los choques estéricos que introducen las sustituciones; se registra la energía antes y después |

Las extensiones N-terminales de los candidatos sin cobertura del molde **no se
modelaron**: inventar esas coordenadas sería agregar estructura sin respaldo.

**Evaluación de calidad.** Se usaron métricas **independientes del método de
modelado** (un modelo comparativo no tiene pLDDT):

- **Ramachandran**, con umbrales derivados de la densidad de referencia del
  conjunto **Top8000** (8.000 estructuras de alta resolución): se tomaron los
  contornos que encierran el 98 % y el 99,95 % de la masa de densidad, que es
  la definición operativa de "favorecida" y "permitida". *El propio molde
  experimental se evaluó con la misma métrica, como control del criterio.*
- **Choques estéricos**: pares de átomos pesados no enlazados a < 2,2 Å.
- **RMSD de Cα y TM-score** contra el molde.
- **Validación externa** contra AlphaFold DB, donde existe modelo (A9CKM0 y
  A6X105). Que dos métodos independientes coincidan es evidencia de que el
  plegamiento es correcto.

### 2.5. Docking molecular (`05_docking_glifosato.py`)

**Herramienta: AutoDock Vina 1.2.5.** Preparación de receptores y ligandos con
**Open Babel 3.2.1** (receptor rígido `-xr`, protonación a pH 7,4). No se
calcularon cargas de Gasteiger: a diferencia de AutoDock 4, **la función de
puntuación de Vina no usa cargas atómicas parciales**, sino términos estéricos
y de tipo de átomo. Todos los receptores pasaron por exactamente el mismo
procedimiento.

Un valor de afinidad aislado no significa nada —Vina devuelve un número para
cualquier cosa—, así que el docking se montó **como un experimento con
controles**:

- **Caja de búsqueda.** No se eligió a ojo ni con un detector de cavidades: se
  centró en la posición que ocupa el producto I9X en la estructura experimental
  (centro `(209,275, 180,296, 204,934)`, caja de 22 × 22 × 22 Å). Como los
  modelos se construyeron sobre ese mismo molde, comparten su marco de
  coordenadas (sus centroides difieren < 0,2 Å), de modo que la caja es
  directamente transferible y todos los candidatos se evalúan sobre
  estrictamente la misma región del espacio.
- **Control 1 — validación del protocolo (redocking).** Se volvió a acoplar el
  propio ligando cristalográfico y se midió el RMSD contra su pose en la
  estructura. Criterio aceptado: **RMSD < 2,0 Å**.
- **Control 2 — referencia biológica.** Se acopló glifosato sobre la estructura
  **experimental** de PhnJ de *E. coli*, el organismo donde la ruta está
  demostrada bioquímicamente. Los candidatos se interpretan en relación con ese
  valor, no en términos absolutos.
- **Control 3 — completitud del sitio.** Se acopló también sobre el ensamblado
  **PhnJ + PhnI** (con el ion metálico), para cuantificar el efecto de completar
  el sitio en vez de conjeturarlo.
- **Repeticiones.** Vina es estocástico: cada combinación se corrió con
  **5 semillas** y exhaustividad 32, informando media y desvío.

---

## 3. Resultados

### 3.1. Cinco ortólogos de PhnJ en el panel argentino

El embudo de filtros sobre 45.803 secuencias:

| Filtro | Secuencias |
|---|---|
| Hits crudos (E ≤ 1e-3) | 9 |
| F1 · E-value ≤ 1e-10 | 9 |
| F2 · cobertura ≥ 70 % | 6 |
| F3 · identidad ≥ 30 % | 6 |
| F4 · mejor hit recíproco = *phnJ* | **6** |

**El control positivo funcionó**: *E. coli* K-12 recuperó P16688 con 100 % de
identidad y 100 % de cobertura. Los otros cinco son los candidatos:

| Organismo | Accesión | Identidad | Cobertura | E-value | RBH |
|---|---|---|---|---|---|
| *Pantoea ananatis* LMG 5342 | A0ACE3JHC5 | 89,3 % | 97 % | 0,0 | ✓ |
| *Agrobacterium fabrum* C58 | A9CKM0 | 77,3 % | 97 % | 2,2e-163 | ✓ |
| ***Agrobacterium tumefaciens* CHLDO** | WP_003507325.1 | 76,9 % | 97 % | 6,2e-163 | ✓ |
| *Ochrobactrum anthropi* ATCC 49188 | A6X105 | 76,5 % | 97 % | 4,8e-162 | ✓ |
| *Achromobacter xylosoxidans* | A0ACG8AZQ3 | 75,8 % | 98 % | 6,8e-163 | ✓ |

### 3.2. Lo que quedó afuera también informa

**Tres hits descartados por cobertura**, todos de *Pantoea agglomerans*, están
anotados como "Phosphonate metabolism protein PhnJ" pero miden 119, 84 y 68 aa
y corresponden a **ORFs consecutivos** (`NCTC9381_02081`, `_02082`, `_02083`).
Es decir: el gen *phnJ* está presente pero **fragmentado en el ensamblado** de
ese proteoma. El filtro de cobertura hizo exactamente su trabajo. La conclusión
no es que *P. agglomerans* carezca de la enzima, sino que la calidad del
ensamblado condiciona la búsqueda.

**Dos organismos del panel no tienen ortólogo de PhnJ.** Una búsqueda permisiva
(E ≤ 10) sobre *Pseudomonas putida* KT2440 devuelve sólo coincidencias espurias
(mejor caso: 28,7 % de identidad, E = 0,35, 30 % de cobertura) y sobre
*Acinetobacter calcoaceticus* otro tanto. Más informativo aún: el proteoma de
*P. putida* tiene **9 anotaciones** vinculadas a fosfonatos —transporte— pero
ninguna liasa, y el de *A. calcoaceticus* **ninguna**.

Esto encaja con el resultado experimental de Masotti et al. (2021): los mejores
degradadores fueron *Achromobacter*, *Agrobacterium* y *Ochrobactrum* —los tres
con ortólogo de PhnJ— mientras que *Pseudomonas* y *Acinetobacter* quedaron
rezagados. **La presencia o ausencia de la C–P liasa predice la jerarquía
observada en el laboratorio**, lo que constituye una validación externa
independiente del enfoque.

### 3.3. El sitio funcional está íntegro en los cinco candidatos

![Conservación por posición](figures/fig2_conservacion_residuos.png)

De las 22 posiciones funcionales derivadas estructuralmente, **las 22 son
idénticas en los cinco candidatos**, sin una sola sustitución, ni siquiera
conservativa:

| Categoría | Posiciones | Conservación |
|---|---|---|
| Sitio de sustrato (contacto con I9X) | P45, Y46, G47, W48, G49, T50, G51, R107, H108, Q124, V125, P126, P187, G206, A207, G208, R209 | 17/17 idénticas |
| Clúster metálico | C241, C244, C266, C272 | 4/4 idénticas |
| Sitio del radical | G32 | 1/1 idéntica |

| Métrica | Valor |
|---|---|
| Conservación media — sitios funcionales | **1,000** (n = 22) |
| Conservación media — resto de la proteína | 0,839 (n = 259) |
| U de Mann-Whitney (unilateral) | U = 4125, **p = 4,5 × 10⁻⁵** |
| Integridad del sitio por organismo | **100 %** en los cinco |

El motivo rico en glicinas **G47-W48-G49-T50-G51** forma un nido aniónico que
en 4XB6 aloja un sulfato —mimético clásico de fosfato— y en 7Z15 coordina el
grupo fosfato del producto. Su conservación absoluta es coherente con que sea
el punto de anclaje del fosfonato.

### 3.4. Modelos estructurales de calidad verificada

| Modelo | Identidad con molde | Sustituciones | Rama. favorecida | Atípicos | Choques | RMSD vs molde |
|---|---|---|---|---|---|---|
| *Pantoea ananatis* | 88,5 % | 32 | 98,2 % | 0 % | 0 | 0,40 Å |
| *Agrobacterium fabrum* C58 | 75,9 % | 67 | 97,8 % | 0 % | 0 | 0,47 Å |
| *A. tumefaciens* **CHLDO** | 75,5 % | 68 | 96,7 % | 0 % | 0 | 0,52 Å |
| *Achromobacter xylosoxidans* | 74,8 % | 68 | 97,5 % | 0 % | 0 | 0,46 Å |
| *Ochrobactrum anthropi* | 74,5 % | 71 | 96,7 % | 0 % | 0 | 0,43 Å |
| *(control: molde experimental)* | — | — | *99,3 %* | *0 %* | *0* | — |

![Calidad de los modelos](figures/fig3_calidad_modelos.png)

El RMSD bajo contra el molde es **esperable y no demuestra nada por sí solo**:
el esqueleto *es* el del molde. La validación que sí importa es la externa:

| Modelo | RMSD vs AlphaFold DB | TM-score | pLDDT medio del modelo de AlphaFold |
|---|---|---|---|
| *Agrobacterium fabrum* C58 | 1,45 Å | 0,910 | 92,7 |
| *Ochrobactrum anthropi* | 1,26 Å | 0,921 | 93,5 |

Dos métodos independientes —modelado comparativo sobre molde experimental y
predicción por AlphaFold— convergen en el mismo plegamiento.

![Superposición de los candidatos](figures/fig6_superposicion_candidatos.png)

### 3.5. El sitio activo de PhnJ está incompleto sin PhnI

Este es el resultado metodológico central, y surgió del **control de
validación**, no de una suposición:

| Receptor | ΔG del mejor modo | RMSD del modo 1 | Mejor RMSD | ¿Valida? |
|---|---|---|---|---|
| PhnJ aislado (monómero) | −5,37 | 3,78 Å | 2,24 Å | **no** |
| **PhnJ + PhnI (sitio completo)** | −7,33 | **0,54 Å** | **0,54 Å** | **sí** |

Acoplando el propio ligando cristalográfico sobre PhnJ sola, el protocolo
**no logra** reproducir la pose experimental. Al incluir PhnI —que aporta
Phe325, His328, Leu331, His333 y un ion metálico a 2,18 Å del ligando— el
protocolo reproduce la pose cristalográfica con **0,54 Å de RMSD en el primer
modo**.

La conclusión es doble: el protocolo de docking es confiable, **y** el sitio
activo de PhnJ es una propiedad del complejo, no de la subunidad. Por eso el
ordenamiento principal se hizo sobre el sitio completo.

### 3.6. Los cinco candidatos unen glifosato en el sitio correcto

![Docking de glifosato](figures/fig4_docking_glifosato.png)

**Sitio completo PhnJ+PhnI (protocolo validado):**

| Receptor | ΔG (kcal/mol) | Sitio experimental recuperado |
|---|---|---|
| *E. coli* K-12 — **experimental, referencia** | **−7,15 ± 0,02** | 14/17 (82 %) |
| *Ochrobactrum anthropi* ATCC 49188 | −6,64 ± 0,01 | 15/17 (88 %) |
| *Agrobacterium tumefaciens* **CHLDO** | −6,62 ± 0,03 | 15/17 (88 %) |
| *Agrobacterium fabrum* C58 | −6,58 ± 0,01 | 15/17 (88 %) |
| *Pantoea ananatis* LMG 5342 | −6,51 ± 0,01 | 15/17 (88 %) |
| *Achromobacter xylosoxidans* | −6,51 ± 0,01 | 14/17 (82 %) |

Sobre PhnJ aislada el patrón es el mismo desplazado ~0,5 kcal/mol
(−5,88 a −6,10; *E. coli* −6,67), lo que confirma que completar el sitio mejora
la unión de manera sistemática.

![Sitio activo con glifosato acoplado](figures/fig5_sitio_activo.png)

*Glifosato acoplado (carbonos en rojo) superpuesto al producto cristalográfico
I9X (carbonos en amarillo, semitransparente). En verde azulado, los residuos
del sitio de PhnJ; en celeste, los de PhnI; la esfera gris es el ion metálico.
El grupo fosfonato del glifosato ocupa el mismo nido aniónico que el fosfato
del producto.*

**Advertencia de interpretación, explícita.** Los cinco candidatos se reparten
en un rango de **0,13 kcal/mol**, muy por debajo de la incerteza de la función
de puntuación de Vina (del orden de 2 kcal/mol). **Esas diferencias no permiten
ordenar los candidatos entre sí**, y sería incorrecto presentar a *Ochrobactrum*
como "mejor" que *Achromobacter* sobre esa base. Lo que el docking sí sostiene
es un resultado cualitativo y robusto: **los cinco alojan glifosato en el sitio
catalítico correcto, con afinidades del mismo orden que la referencia
experimental y recuperando 14–15 de los 17 contactos del sitio.**

---

## 4. Conclusiones

1. **Hay cinco ortólogos de PhnJ con sitio activo íntegro en bacterias
   documentadas en suelos agrícolas argentinos.** Identidad 75,8–89,3 %, todos
   confirmados por mejor hit recíproco, con las 22 posiciones funcionales
   100 % conservadas (p = 4,5 × 10⁻⁵ contra el resto de la proteína).

2. **La capacidad de unir glifosato está estructuralmente sostenida.** Los
   modelos superan los controles de calidad (96,7–98,2 % Ramachandran
   favorecida, cero atípicos, cero choques) y coinciden con modelos
   independientes de AlphaFold (RMSD 1,26–1,45 Å). El glifosato se acopla en el
   sitio catalítico con afinidades comparables a la referencia experimental.

3. **El sitio activo de PhnJ requiere a PhnI.** El redocking sólo valida
   (0,54 Å) con el sitio completo. Esto tiene una consecuencia práctica:
   cualquier intento de ingeniería o cribado sobre PhnJ aislada parte de un
   sitio incompleto.

4. **El docking no discrimina entre los candidatos, y decirlo es parte del
   resultado.** Un rango de 0,13 kcal/mol no es informativo.

5. **El candidato prioritario es *Agrobacterium tumefaciens* CHLDO**, y no por
   su ΔG sino por convergencia de evidencia independiente:
   - es un **aislamiento argentino real**, de la región sojera, no un proteoma
     de referencia elegido por conveniencia;
   - fue caracterizado como **degradador eficiente** creciendo con glifosato
     como única fuente de fósforo (Masotti et al., 2021);
   - su clúster *phn* **se expresa fuertemente en presencia del herbicida**, de
     modo que la capacidad genética está además regulada y activa;
   - su PhnJ conserva el **100 %** del sitio funcional y rinde un modelo de
     calidad equivalente al de los demás.

   Como candidatos secundarios se proponen *Ochrobactrum anthropi* y
   *Achromobacter xylosoxidans*, los otros dos géneros que Masotti et al.
   señalaron entre los mejores degradadores, y *Pantoea ananatis*, que presenta
   la mayor identidad de secuencia (89,3 %).

6. **Resultado negativo con valor predictivo.** La ausencia de PhnJ en
   *Pseudomonas putida* y *Acinetobacter calcoaceticus* —con transporte de
   fosfonatos pero sin liasa en el primero— explica por qué esos géneros
   mostraron peor desempeño degradativo en los ensayos. La presencia del
   ortólogo predice la jerarquía observada experimentalmente.

### 4.1. Limitaciones

- El **docking es rígido**: no modela la flexibilidad del receptor ni el clúster
  [4Fe-4S] fisiológico, reemplazado por Zn en las estructuras cristalográficas.
- Vina estima **afinidad de unión, no actividad catalítica**. Que el glifosato
  entre en el sitio no demuestra que sea procesado: la C–P liasa actúa sobre el
  intermediario ribosilado PRPn, no sobre glifosato libre, de modo que este
  trabajo evalúa compatibilidad del sitio, no turnover.
- La extensión N-terminal de los candidatos **no fue modelada** por falta de
  molde.
- El panel cubre **seis géneros**; no agota la diversidad microbiana del suelo
  argentino.
- La verificación experimental (expresión heteróloga, ensayos de degradación)
  queda fuera del alcance.

---

## 5. Reproducibilidad

### Requisitos

- Python 3.13, BLAST+ 2.17, MAFFT, Open Babel 3.2.1, PyMOL 3.1, AutoDock Vina 1.2.5
- En Apple Silicon, Vina corre vía Rosetta (`arch -x86_64`)

Un solo comando deja el entorno listo (instala las herramientas, arma el entorno
virtual con las versiones fijadas en `requirements.txt` y baja el binario de Vina):

```bash
bash scripts/00_instalar_herramientas.sh
```

### Ejecución completa

Todo el pipeline de una sola vez (~30 min):

```bash
bash scripts/correr_todo.sh
```

O paso por paso, que es como conviene seguirlo la primera vez:

```bash
./.venv/bin/python scripts/01_descargar_datos.py
```

```bash
./.venv/bin/python scripts/02_buscar_homologos.py
```

```bash
./.venv/bin/python scripts/03_residuos_cataliticos.py
```

```bash
./.venv/bin/python scripts/04_modelado_calidad.py
```

```bash
./.venv/bin/python scripts/05_docking_glifosato.py --semillas 5
```

```bash
./.venv/bin/python scripts/06_figuras_estructurales.py
```

### Estructura del repositorio

```
.
├── scripts/          pipeline numerado, documentado paso a paso
├── data/
│   ├── raw/          MANIFEST.tsv con URL, fecha y SHA256 de cada descarga
│   ├── seq/          secuencia consulta
│   ├── proteomas/    los 9 proteomas del panel
│   ├── struct/       4XB6, 7Z15, modelo AlphaFold de la consulta
│   └── ligand/       glifosato y ligando cristalográfico I9X
├── results/
│   ├── homologos/    embudo de filtros, candidatos, test RBH
│   ├── conservacion/ alineamiento, residuos funcionales, estadística
│   ├── modelos/      modelos, molde y ensamblados PhnJ+PhnI
│   ├── calidad/      Ramachandran, choques, RMSD, validación externa
│   └── docking/      afinidades, controles, poses
├── figures/          figuras del informe
├── docs/             reparto de trabajo del equipo
└── demo/             guion y sesión de PyMOL para la exposición oral
```

Dos documentos complementan este informe:

- [`demo/GUION_DEMO.md`](demo/GUION_DEMO.md) — guion de la exposición y de la DEMO,
  con los comandos que se corren en vivo y las preguntas previstas.
- [`docs/reparto_equipo.md`](docs/reparto_equipo.md) — reparto de los bloques entre
  los integrantes y las tareas pendientes de cada uno.

---

## 6. Referencias

Amstrup, S. K., Ong, S. C., Sofos, N., Karlsen, J. L., Skjerning, R. B., Boesen, T., Enghild, J. J., Hove-Jensen, B., & Brodersen, D. E. (2023). Structural remodelling of the carbon-phosphorus lyase machinery by a dual ABC ATPase. *Nature Communications, 14*(1), 1001. https://doi.org/10.1038/s41467-023-36604-y

Aparicio, V. C., De Gerónimo, E., Marino, D., Primost, J., Carriquiriborde, P., & Costa, J. L. (2013). Environmental fate of glyphosate and aminomethylphosphonic acid in surface waters and soil of agricultural basins. *Chemosphere, 93*(9), 1866–1873. https://doi.org/10.1016/j.chemosphere.2013.06.041

Doolotkeldieva, T., Bobusheva, S., & Konurbaeva, M. (2025). The bacterial species' degradation activities at maximum threshold doses of glyphosate across different pH levels and temperature. *Frontiers in Microbiology, 16*, 1668968. https://doi.org/10.3389/fmicb.2025.1668968

Eberhardt, J., Santos-Martins, D., Tillack, A. F., & Forli, S. (2021). AutoDock Vina 1.2.0: New docking methods, expanded force field, and Python bindings. *Journal of Chemical Information and Modeling, 61*(8), 3891–3898. https://doi.org/10.1021/acs.jcim.1c00203

Eastman, P., Swails, J., Chodera, J. D., McGibbon, R. T., Zhao, Y., Beauchamp, K. A., Wang, L.-P., Simmonett, A. C., Harrigan, M. P., Stern, C. D., Wiewiora, R. P., Brooks, B. R., & Pande, V. S. (2017). OpenMM 7: Rapid development of high performance algorithms for molecular dynamics. *PLOS Computational Biology, 13*(7), e1005659. https://doi.org/10.1371/journal.pcbi.1005659

Hove-Jensen, B., Zechel, D. L., & Jochimsen, B. (2014). Utilization of glyphosate as phosphate source: Biochemistry and genetics of bacterial carbon-phosphorus lyase. *Microbiology and Molecular Biology Reviews, 78*(1), 176–197. https://doi.org/10.1128/MMBR.00040-13

Jumper, J., Evans, R., Pritzel, A., Green, T., Figurnov, M., Ronneberger, O., Tunyasuvunakool, K., Bates, R., Žídek, A., Potapenko, A., et al. (2021). Highly accurate protein structure prediction with AlphaFold. *Nature, 596*(7873), 583–589. https://doi.org/10.1038/s41586-021-03819-2

Kamat, S. S., Williams, H. J., & Raushel, F. M. (2011). Intermediates in the transformation of phosphonates to phosphate by bacteria. *Nature, 480*(7378), 570–573. https://doi.org/10.1038/nature10622

Katoh, K., & Standley, D. M. (2013). MAFFT multiple sequence alignment software version 7: Improvements in performance and usability. *Molecular Biology and Evolution, 30*(4), 772–780. https://doi.org/10.1093/molbev/mst010

Masotti, F., Garavaglia, B. S., Piazza, A., Burdisso, P., Altabe, S., Gottig, N., & Ottado, J. (2021). Bacterial isolates from Argentine Pampas and their ability to degrade glyphosate. *Science of the Total Environment, 774*, 145761. https://doi.org/10.1016/j.scitotenv.2021.145761

Masotti, F., Krink, N., Lencina, N., Gottig, N., Ottado, J., & Nikel, P. I. (2024). Disentangling the regulatory response of *Agrobacterium tumefaciens* CHLDO to glyphosate for engineering whole-cell phosphonate biosensors. *ACS Synthetic Biology, 13*(10), 3430–3445. https://doi.org/10.1021/acssynbio.4c00497

Mendez, M. J., Aimar, S. B., Aparicio, V. C., Ramirez Haberkon, N. B., Buschiazzo, D. E., De Gerónimo, E., & Costa, J. L. (2017). Glyphosate and aminomethylphosphonic acid (AMPA) contents in the respirable dust emitted by an agricultural soil of the central semiarid region of Argentina. *Aeolian Research, 29*, 23–29. https://doi.org/10.1016/j.aeolia.2017.09.004

O'Boyle, N. M., Banck, M., James, C. A., Morley, C., Vandermeersch, T., & Hutchison, G. R. (2011). Open Babel: An open chemical toolbox. *Journal of Cheminformatics, 3*, 33. https://doi.org/10.1186/1758-2946-3-33

Paganelli, A., Gnazzo, V., Acosta, H., López, S. L., & Carrasco, A. E. (2010). Glyphosate-based herbicides produce teratogenic effects on vertebrates by impairing retinoic acid signaling. *Chemical Research in Toxicology, 23*(10), 1586–1595. https://doi.org/10.1021/tx1001749

Primost, J. E., Marino, D. J. G., Aparicio, V. C., Costa, J. L., & Carriquiriborde, P. (2017). Glyphosate and AMPA, "pseudo-persistent" pollutants under real-world agricultural management practices in the Mesopotamic Pampas agroecosystem, Argentina. *Environmental Pollution, 229*, 771–779. https://doi.org/10.1016/j.envpol.2017.06.006

Rost, B. (1999). Twilight zone of protein sequence alignments. *Protein Engineering, 12*(2), 85–94. https://doi.org/10.1093/protein/12.2.85

Seweryn, P., Van, L. B., Kjeldgaard, M., Russo, C. J., Passmore, L. A., Hove-Jensen, B., Jochimsen, B., & Brodersen, D. E. (2015). Structural insights into the bacterial carbon-phosphorus lyase machinery. *Nature, 525*(7567), 68–72. https://doi.org/10.1038/nature14683

Zhang, L., Rana, I., Shaffer, R. M., Taioli, E., & Sheppard, L. (2019). Exposure to glyphosate-based herbicides and risk for non-Hodgkin lymphoma: A meta-analysis and supporting evidence. *Mutation Research/Reviews in Mutation Research, 781*, 186–206. https://doi.org/10.1016/j.mrrev.2019.02.001

### Bases de datos y recursos

- **UniProt Consortium** (2025). UniProt: the Universal Protein Knowledgebase. https://www.uniprot.org
- **RCSB PDB** — estructuras 4XB6 y 7Z15. https://www.rcsb.org
- **AlphaFold Protein Structure Database** — EMBL-EBI. https://alphafold.ebi.ac.uk
- **PubChem** — CID 3496 (glifosato). https://pubchem.ncbi.nlm.nih.gov
- **NCBI RefSeq** — ensamblado GCF_013358225.1 (*A. tumefaciens* CHLDO, IBR-CONICET)
