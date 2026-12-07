# Guion de la exposición y la DEMO

**Fecha:** 9 de diciembre de 2026 · **Duración objetivo:** 15 min de exposición + 5 min de DEMO

---

## 1. Antes de entrar al aula (checklist)

```bash
cd agrotoxicos_PhnJ && bash scripts/00_instalar_herramientas.sh
```

- [ ] El entorno arranca: `./.venv/bin/python -c "import Bio, openmm; print('ok')"`
- [ ] PyMOL abre la sesión: `pymol demo/demo_sitio_activo.pse`
- [ ] Las cinco figuras están en `figures/`
- [ ] El repositorio está pusheado y el README se ve bien renderizado en GitHub
- [ ] Terminal con la fuente grande (Cmd+ en iTerm/Terminal) y tema claro para el proyector
- [ ] **Plan B sin internet:** todo lo que se muestra ya está en `results/` y `figures/`; nada de la DEMO necesita red

---

## 2. Exposición (15 min)

### Diapositiva / momento 1 — El problema (2 min)

Argentina aplica ~200 millones de litros de glifosato por año. Se detecta glifosato
y AMPA en el 100 % de los suelos agrícolas muestreados en la pampa húmeda
(Aparicio et al. 2013, Primost et al. 2017). **No es un problema de si se degrada,
sino de por qué vía.**

> Punto clave para decir en voz alta: la vía más común (C–P oxidorreductasa) produce
> **AMPA**, que es más persistente que el glifosato mismo. La vía C–P liasa produce
> **sarcosina**, que entra al metabolismo central y se mineraliza. Buscamos la segunda.

### Momento 2 — Por qué PhnJ (2 min)

El operón *phn* de *E. coli* K-12 tiene 14 genes. PhnJ (P16688) es **la** enzima que
rompe el enlace C–P: es el paso irreversible y el que define si la molécula se
mineraliza. Por eso la consulta es PhnJ y no otra.

Mostrar en pantalla: `figures/fig5_sitio_activo.png`.

### Momento 3 — Los cuatro bloques del trabajo (6 min)

Abrir el README en GitHub y recorrer las secciones 3.1 a 3.6. Números para tener a mano:

| Bloque | Resultado | Dónde está |
|---|---|---|
| Búsqueda de homólogos | 45 803 secuencias → **5 ortólogos**, todos confirmados por mejor hit recíproco | §3.1, `results/homologos/embudo.tsv` |
| Residuos catalíticos | **22/22 posiciones funcionales 100 % idénticas** (p = 4,5 × 10⁻⁵) | §3.3, `figures/fig2_conservacion_residuos.png` |
| Modelado y calidad | 96,7–98,2 % Ramachandran favorecido, **0 atípicos, 0 choques** | §3.4, `figures/fig3_calidad_modelos.png` |
| Docking | glifosato en el sitio correcto, **82–88 % del sitio experimental recuperado** | §3.6, `figures/fig4_docking_glifosato.png` |

Los cinco candidatos, de mayor a menor identidad:

1. *Pantoea ananatis* LMG 5342 — 89,3 %
2. *Agrobacterium fabrum* C58 — 77,3 %
3. *Agrobacterium tumefaciens* CHLDO — 76,9 %
4. *Ochrobactrum anthropi* ATCC 49188 — 76,5 %
5. *Achromobacter xylosoxidans* — 75,8 %

### Momento 4 — Las dos cosas que salieron mal y qué enseñaron (3 min)

Esta es la parte que distingue el trabajo. **No esconderla: contarla.**

**(a) ESMFold nos dio basura y lo descartamos con evidencia, no por intuición.**
El modelo *de novo* daba RMSD 21,71 Å contra la estructura experimental y un radio
de giro de 22,9 Å (proteína desplegada). El modelo AlphaFold de la misma secuencia
daba 0,94 Å. Comparamos, documentamos y cambiamos a modelado comparativo sobre el
molde 7Z15. Está escrito en el README §2.4 como descarte justificado.

**(b) El sitio activo de PhnJ no existe sin PhnI — y lo descubrimos con un control.**
El redocking del producto cristalográfico sobre PhnJ aislado dio **2,24 Å** en el
mejor modo (falla el criterio de < 2,0 Å). Al armar el sitio completo PhnJ+PhnI,
el mismo redocking dio **0,54 Å en el modo 1**. El control nos avisó de que el
sitio estaba incompleto; recién después confirmamos en Amstrup et al. 2023 que el
sitio está en la interfaz PhnI/PhnJ. **Rehicimos todo el docking con sitios completos.**

> Si alguien pregunta "¿y si el control hubiera dado bien?": entonces habríamos
> publicado un ranking construido sobre un sitio incompleto. Por eso el control va
> antes de los resultados, no después.

### Momento 5 — Lo que NO podemos afirmar (2 min)

Honestidad explícita, está en §4.1:

- La diferencia de afinidad entre candidatos es de **0,13 kcal/mol**, muy por debajo
  de la resolución de Vina (~2 kcal/mol). **No se pueden rankear por ΔG.** Lo que sí
  se afirma es que los cinco unen glifosato en el sitio correcto.
- El RMSD bajo contra el molde es trivial: el esqueleto *es* el molde. La validación
  que vale es la externa contra AlphaFold (1,26–1,45 Å, TM 0,91–0,92).
- Esto es una priorización computacional. El siguiente paso es ensayo de crecimiento
  en glifosato como única fuente de fósforo.

---

## 3. DEMO (5 min)

### Paso 1 — El sitio activo en 3D (2 min)

```bash
pymol demo/demo_sitio_activo.pse
```

Qué se ve en pantalla:

| Color | Qué es |
|---|---|
| gris (cartoon) | PhnJ del candidato, cadena D |
| celeste pálido (cartoon) | PhnI, cadena C — **la que completa el sitio** |
| varillas verde azulado | residuos del sitio aportados por PhnJ |
| varillas celestes | His328 y vecinos, aportados por PhnI |
| esfera gris | el Zn²⁺ |
| **rojo ladrillo** | **glifosato acoplado por nosotros** |
| naranja translúcido | el producto cristalográfico (I9X) en su posición experimental |

Qué decir mientras se rota con el mouse: *"el glifosato rojo cae sobre el naranja,
que es dónde la estructura experimental dice que tiene que caer. Y fíjense que
parte de la bolsa la aporta la cadena celeste, que es otra proteína."*

Comandos útiles durante la demo:

```bash
# ocultar el producto cristalográfico para ver sólo el glifosato
hide everything, producto_cristal
```

```bash
# volver a mostrarlo
show sticks, producto_cristal
```

```bash
# acercar al sitio
zoom glifosato, 6
```

### Paso 2 — El pipeline corre de verdad (2 min)

El paso más rápido y el más vistoso es el de residuos funcionales: corre en ~1 minuto,
alinea, verifica cada posición contra la estructura y hace el test estadístico.

```bash
./.venv/bin/python scripts/03_residuos_cataliticos.py
```

Mientras corre, señalar en la salida: por cada posición funcional el script
**verifica que el residuo de la consulta sea el esperado** antes de medir conservación.
Si P16688 no tuviera Trp en 48, el script aborta. No se confía en la memoria.

### Paso 3 — La trazabilidad (1 min)

```bash
head -3 data/raw/MANIFEST.tsv
```

Cada archivo descargado queda con URL, fecha UTC, tamaño y SHA256. Cualquiera puede
verificar que los datos de entrada son los que decimos que son.

```bash
cat results/homologos/criterios.json
```

Los umbrales están en un archivo, no hardcodeados en el texto: E ≤ 1e-10,
cobertura ≥ 70 %, identidad ≥ 30 %, más mejor hit recíproco.

---

## 4. Preguntas que pueden caer, con respuesta corta

**¿Por qué un panel de 9 proteomas y no todo el NCBI?**
Porque la pregunta no es "¿quién tiene phnJ en el planeta?" sino "¿quién lo tiene
entre los géneros que efectivamente habitan suelos agrícolas argentinos y ya mostraron
capacidad de degradar glifosato?" (Masotti et al. 2021). El panel incluye el control
positivo (*E. coli* K-12) y controles negativos que salieron negativos de verdad.

**¿Por qué identidad ≥ 30 %?**
Es el límite de la "zona de penumbra" de Rost (1999): por debajo, la identidad de
secuencia deja de predecir homología estructural confiable. Nuestros candidatos están
en 75–89 %, muy por encima, así que el umbral no fue el que decidió nada.

**¿Por qué mejor hit recíproco y no sólo E-value?**
Para distinguir ortólogos de parálogos. Un E-value bajo dice "se parecen"; el RBH dice
"son el mismo gen en dos genomas". Los 6 candidatos pasaron el RBH apuntando a P16688.

**¿Vina no usa cargas parciales?**
No: la función de scoring de Vina es empírica y basada en tipos de átomo, a diferencia
de AutoDock 4. Por eso preparamos los receptores con `obabel -xr -p 7.4` y sin cargas
Gasteiger — que además rompían la conversión del Zn²⁺. Está documentado en
`results/docking/parametros.tsv`.

**¿Por qué RMSD y TM-score calculados en Python y no con TM-align?**
Con 75–89 % de identidad y el mismo esqueleto, la correspondencia residuo a residuo
viene del alineamiento, así que una superposición de Kabsch sobre Cα (Biopython
`Superimposer`) es la medida directa. TM-align resuelve el caso en que *no* se conoce
la correspondencia, que no es el nuestro.

**¿Y los resultados negativos?**
Tienen valor predictivo: en *Pantoea agglomerans* el gen aparece fragmentado en 3 ORFs
consecutivos, y *Pseudomonas putida* KT2440 y *Acinetobacter calcoaceticus* no tienen
phnJ. Eso coincide con la jerarquía de degradación que Masotti midió experimentalmente.

**¿Cuál elegirían para el ensayo de laboratorio?**
*Pantoea ananatis* LMG 5342 por identidad (89,3 %), pero el criterio de decisión real
sería la bioseguridad: *A. tumefaciens* y *O. anthropi* son los más documentados como
habitantes de suelo pampeano. Y hay que decirlo: el docking no los separa.

---

## 5. Reparto de la voz

El reparto de trabajo está en [docs/reparto_equipo.md](../docs/reparto_equipo.md).
Para la exposición conviene que **cada quien cuente el bloque que commiteó**: así la
defensa oral coincide con el historial de git, que es lo que se evalúa.
