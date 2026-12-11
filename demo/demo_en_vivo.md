# DEMO EN VIVO — documento de pantalla partida

**Cómo se usa:** terminal a la izquierda, este documento a la derecha. Se lee de
arriba hacia abajo, sin saltar. Los dos tienen este mismo archivo abierto.

| Marca | Qué significa |
|---|---|
| 🎤 **EZE** / 🎤 **FRANCO** | quién habla. El otro no dice nada. |
| Texto en bloque de cita | se lee **tal cual**. No hay que desarrollar nada. |
| ▶ `comando` | lo tipea Ezequiel en la terminal, en ese momento exacto. |
| 🖥 | lo que tiene que aparecer en pantalla. Si no aparece eso, algo falló. |

**Ezequiel comparte pantalla y ejecuta todo.** Franco solo habla.

Duración: unos 10 minutos.

---

# ANTES DE ENTRAR AL AULA

Tres comandos de preparación. **Esto no es parte de la demo**, se hace antes.

▶ Abrí la terminal y pegá esto:

```bash
cd ~/Desktop/agrotoxicos_PhnJ && export LC_ALL=en_US.UTF-8 && clear
```

> ⚠️ El `export LC_ALL` no es decorativo: sin él, las tablas con acentos
> (`recíproco`, `monómero`) salen desalineadas en el proyector. Con él, salen
> derechas.

▶ Chequeo de que todo está en su lugar:

```bash
./.venv/bin/python -V && which pymol && ls results/homologos/embudo.tsv
```

🖥 Tiene que decir `Python 3.13.2`, una ruta a pymol, y el nombre del archivo.
Si alguna de las tres falla, corré `bash scripts/00_instalar_herramientas.sh`.

▶ **Abrí una segunda pestaña de terminal** con `Cmd+T` y dejala ahí sin usar.
Es para PyMOL, que bloquea la terminal mientras está abierto. Volvés a la
primera con `Cmd+1`.

▶ Abrí en el navegador, en una pestaña aparte:

```
https://github.com/ezeagusibarra001/agrotoxicos_PhnJ
```

> El README se muestra **desde GitHub**, no con `open README.md`. En GitHub se ve
> renderizado —títulos, tablas, imágenes—. Con `open` se abre el markdown crudo y
> queda feo en proyector.

Subí el tamaño de letra de la terminal a 16–18 pt antes de compartir pantalla.

---

# 1. INTRO — 🎤 EZE  (unos 2 min)

**Pantalla:** el README en GitHub.

> "Buenas. El trabajo es sobre biorremediación de glifosato en suelos argentinos.
>
> Arrancamos por una aclaración, porque es lo que define todo: el problema no es
> que el glifosato no se degrade. **Se degrada.** El problema es que se degrada del
> lado equivocado.
>
> El glifosato aguanta por un enlace puntual, el carbono–fósforo. Es una soldadura,
> no un tornillo: el agua y la luz no lo rompen.
>
> Hay dos caminos. Uno lo corta por el lado equivocado y deja AMPA, que todavía
> tiene esa soldadura: cambia un contaminante por otro. El otro rompe justo la
> soldadura y deja fosfato y sarcosina, dos metabolitos comunes. Ese sí lo
> mineraliza.
>
> ¿Cuál domina en el campo? En la región pampeana se midieron ocho mil
> microgramos por kilo de glifosato y casi treinta y nueve mil de AMPA. Cinco veces
> más. El suelo no está lleno del herbicida: está lleno del residuo de haberlo
> degradado mal.
>
> La enzima del camino bueno es la C–P liasa. No trabaja sola: es parte de un
> operón de catorce genes. De esos catorce, **PhnJ es la que ejecuta la ruptura**.
> Es el paso irreversible, el que decide si la molécula se mineraliza. Por eso es
> nuestro punto de partida.
>
> Y las bacterias no las elegimos nosotros. Un trabajo del CONICET-Rosario fue a
> campos de soja argentinos y aisló trece bacterias que crecen usando glifosato
> como **única fuente de fósforo**. Nuestro panel son esos seis géneros, más
> *E. coli* como control. Cada una está ahí porque alguien la sacó de un suelo
> argentino y midió que degrada.
>
> Franco les cuenta cómo buscamos la enzima."

---

# 2. LA BÚSQUEDA — 🎤 FRANCO  (unos 2 min)

▶ **Eze: pasá a la terminal y corré esto apenas Franco arranque.**

```bash
column -t -s$'\t' results/homologos/embudo.tsv
```

🖥 Cinco filas: `hits crudos` 9 → `F1` 9 → `F2` 6 → `F3` 6 → `F4` 6.

> "Partimos de la PhnJ de *E. coli*, que es la versión mejor descrita, y la
> buscamos contra los nueve proteomas con BLASTP. En total, cuarenta y cinco mil
> ochocientas secuencias.
>
> Lo que están viendo es el embudo de filtros. Cada uno tapa un agujero distinto.
>
> El E-value deja solo lo que tiene una chance en diez mil millones de ser
> casualidad: cuando comparás contra cuarenta y cinco mil secuencias, algunas se
> parecen de pura suerte.
>
> La cobertura del setenta por ciento evita que se parezcan en un pedacito. No se
> puede decir que dos libros son el mismo porque comparten un párrafo.
>
> La identidad del treinta por ciento es el límite de la zona de penumbra: por
> debajo de ahí, parecerse en la secuencia ya no predice parecerse en la
> estructura.
>
> Pero el filtro que de verdad importa es el cuarto, el **mejor hit recíproco**. Un
> E-value bajo te dice que dos proteínas se parecen. No te dice que sean la misma.
> Podrías estar agarrando una copia que se duplicó dentro de la especie y se dedicó
> a otra cosa.
>
> Entonces hicimos la búsqueda de ida **y de vuelta**. Buscamos PhnJ de *E. coli*
> en el genoma del candidato, y la proteína que encontramos la buscamos de vuelta
> contra todo el proteoma de *E. coli*. Si aparece otra vez PhnJ, son el mismo gen
> y no primos lejanos. Los seis la pasaron.
>
> Así quedaron **los cinco candidatos**."

▶ **Eze: cuando Franco diga "los cinco candidatos", cambiá la pantalla.**

```bash
cut -f3,5,7,11 results/homologos/candidatos.tsv | column -t -s$'\t'
```

🖥 Seis filas. **La primera es *E. coli* con 100 % — es la consulta, el control.**
Los cinco candidatos son las otras cinco. Si el profesor pregunta por qué seis
cuando dicen cinco, esa es la respuesta.

> "Identidad entre setenta y seis y ochenta y nueve por ciento. Muy por encima del
> umbral de treinta, así que ese filtro no fue el que decidió el resultado.
>
> Y lo que quedó afuera también informa. En *Pantoea agglomerans* el gen está
> partido en tres pedazos. *Pseudomonas putida* y *Acinetobacter* directamente no
> lo tienen. Y fíjense: esas tres son justo las que peor degradaban en los ensayos
> del trabajo argentino. **Nuestro análisis predijo la jerarquía experimental sin
> haberla visto.** Si hubiéramos encontrado la enzima en las que no degradan,
> habría que desconfiar del método."

---

# 3. LOS RESIDUOS — 🎤 EZE  (unos 2 min)

▶

```bash
open figures/fig2_conservacion_residuos.png
```

🖥 **Qué estás viendo:** eje horizontal = las 281 posiciones de la proteína, de
la 1 a la 281. Eje vertical = qué fracción de los candidatos comparte el mismo
aminoácido en esa posición (1,0 = todos iguales). La mancha azul sube y baja
todo el tiempo: ese es el ruido normal de la evolución. **Los puntos de colores
—rojos, dorados y el verde— están todos clavados arriba, en el 1,0.** Ese es el
chiste del gráfico: la proteína cambia en todos lados menos en los puntos de
colores.

> "Tener el gen no alcanza. Una proteína son casi trescientos aminoácidos, pero
> solo un puñado hace el trabajo. Es como una llave: podés pintarla, engrosarla,
> ponerle un llavero — lo único que importa son las muescas de la punta. Puede
> haber una proteína con 89 % de identidad que no funcione, porque lo que cambió
> incluye justo una muesca.
>
> Así que la pregunta es de dónde sacás esa lista de posiciones. Lo fácil era
> copiarla de un paper. No lo hicimos, por un motivo concreto: **UniProt, para esta
> proteína, no tiene anotado ni el sitio activo ni el sitio de metal.** No están
> cargados. Si copiábamos, estábamos confiando en la memoria de alguien.
>
> Las derivamos de las estructuras. Son veintidós. Diecisiete son los residuos que
> están a menos de cuatro coma cinco ángstroms del producto de la reacción, tal
> como está unido en la estructura 7Z15 — o sea, los medimos, no los supusimos. Y
> hay un control: esa estructura tiene dos copias de PhnJ, y los contactos salieron
> idénticos en las dos. Cuatro son las cisteínas que agarran el metal. Y una es la
> glicina 32, donde se forma el radical.
>
> El resultado: las veintidós están idénticas en los cinco candidatos. Cien por
> ciento. En el resto de la proteína, ochenta y cuatro. El test estadístico da
> p = 4,5 por diez a la menos cinco: si esas posiciones fueran como cualquier otra,
> una diferencia así pasaría cuatro veces en cien mil por azar.
>
> La evolución deja cambiar la proteína en todos lados menos donde hace el trabajo."

▶ **Volvé a la terminal y corré el script en vivo. Tarda unos 15 segundos.**

```bash
./.venv/bin/python scripts/03_residuos_cataliticos.py
```

🖥 Scrollea bastante y termina con la tabla **INTEGRIDAD DEL SITIO FUNCIONAL POR
ORGANISMO**: los cinco organismos con `22` idénticos, `0` fallos, `100.0%`.
Esa tabla final es la que importa — dejala en pantalla.

**Mientras corre, leé esto** (alcanza justo):

> "Esto que está corriendo es esa verificación. Por cada posición funcional, el
> script comprueba que el residuo de la consulta sea el esperado **antes** de medir
> nada. Si la proteína no tuviera un triptófano en la posición 48, el script
> aborta. No se confía en la memoria de nadie, ni en la nuestra.
>
> Y un detalle: acabo de regenerar la figura que vimos hace un minuto, y el archivo
> queda idéntico, bit a bit. El pipeline es determinista: corre dos veces y da lo
> mismo.
>
> Franco sigue con la parte estructural."

---

# 4. MODELADO Y CALIDAD — 🎤 FRANCO  (unos 2 min)

▶ **Eze: corré esto cuando Franco arranque.**

```bash
open figures/fig3_calidad_modelos.png
```

🖥 **Qué estás viendo:** dos paneles. El **izquierdo** es Ramachandran: cada barra
es un organismo, y el verde es el porcentaje de aminoácidos en ángulos buenos.
Las barras son verdes casi enteras, con una astillita dorada al final. **El rojo
("atípica") está en la leyenda pero no se ve en ninguna barra: porque es cero.**
Si alguien pregunta por qué figura un color que no aparece, esa es la respuesta.
El **panel derecho** es cuánto se desvía cada modelo del molde: barras de 0,40 a
0,52 Å, con el TM-score al lado. Ojo, que es justo el número que Franco va a
decir que **no** valida nada.

> "Hasta acá todo era texto: listas de aminoácidos. Pero la función de una proteína
> no depende de la lista, depende de cómo se dobla. Es como un origami: la lista de
> pasos no sostiene nada, la grulla sí. Necesitábamos la forma.
>
> Primero evaluamos ESMFold, que predice la estructura desde cero. Pero no lo
> usamos a ciegas: lo probamos contra un caso cuya respuesta ya conocíamos. Es como
> pedirle a un GPS nuevo que te lleve a tu propia casa antes de confiarle un viaje.
>
> Le pedimos la estructura de la propia PhnJ de *E. coli*, de la que existe
> estructura experimental. **Se desvió veintiún coma siete ángstroms.** AlphaFold,
> con la misma secuencia, cero coma noventa y cuatro. Un enlace químico mide uno
> coma cinco: veintiuno es una proteína desarmada. Lo descartamos con el número en
> la mano, y quedó documentado.
>
> Fuimos entonces a modelado comparativo: usar la estructura experimental de la
> propia proteína como molde y cambiar solo lo que difiere. Acá estaba en su
> escenario ideal, porque existe esa estructura y los candidatos se parecen entre
> un setenta y seis y un ochenta y nueve por ciento.
>
> Los modelos dan entre noventa y seis y noventa y ocho por ciento de Ramachandran
> favorecida, con **cero atípicos y cero choques**. Ramachandran es como el codo:
> una articulación solo dobla para donde puede, y si un modelo la dobla al revés
> está mal sin necesidad de medir nada.
>
> Y acá un punto de honestidad que preferimos decir nosotros. Nuestros modelos se
> parecen muchísimo al molde, medio ángstrom. **Pero eso no valida nada**, porque
> están construidos a partir de ese molde: es copiarle la tarea a alguien y después
> decir qué parecida quedó. La validación que vale es la externa: los comparamos
> contra AlphaFold, que es un método independiente, y coinciden en uno coma tres
> ángstroms. Dos métodos independientes llegando al mismo resultado: eso sí es
> evidencia."

---

# 5. EL DOCKING Y EL HALLAZGO — 🎤 FRANCO  (unos 2 min)

**Esta es la parte más importante de toda la presentación. Franco: bajá el ritmo.**

> "Último bloque: ¿el glifosato entra en el sitio?
>
> El docking prueba miles de posiciones y orientaciones de la molécula dentro del
> hueco y puntúa cada una. Como probar si un auto entra en una cochera: de frente,
> en reversa, en diagonal. Usamos AutoDock Vina, con la caja centrada donde la
> estructura experimental dice que está el sitio, y cinco repeticiones por
> receptor, porque el algoritmo tiene componente aleatorio.
>
> Pero antes de probar con glifosato validamos el método con algo que ya sabíamos.
> Es como poner una pesa de un kilo en la balanza antes de pesar algo que no
> conocés: si marca un kilo, le crees.
>
> La estructura 7Z15 tiene el producto de la reacción unido, y sabemos exactamente
> dónde está. Así que lo sacamos y le pedimos al programa que lo volviera a ubicar.
> El criterio estándar del campo es menos de dos ángstroms.
>
> **Nos dio dos coma veinticuatro. Y no en la primera opción, sino en la tercera.
> El control falló.**"

**Franco: pausá acá. Dejá que caiga.**

▶ **Eze: ahora poné la tabla del control.**

```bash
column -t -s$'\t' results/docking/control1_redocking.tsv
```

🖥 Dos filas, y el contraste se lee de un golpe:
`PhnJ aislado (monómero)` → rmsd `2.24`, modo `3`
`PhnJ+PhnI (sitio completo)` → rmsd `0.54`, modo `1`

> "Cuando un control falla tenés dos opciones: taparlo, o preguntarte por qué. **No
> fallaba el programa: el sitio estaba incompleto.**
>
> El sitio activo de PhnJ no está dentro de PhnJ. Está en la interfaz con PhnI, la
> subunidad vecina. Parte de la pared del hueco la aporta la otra proteína. Es como
> juntar las dos manos ahuecadas para sostener agua: con una sola mano el agua se
> escapa, no porque el agua esté mal, sino porque falta la otra mitad del
> recipiente. Nosotros estábamos estudiando una mano sola.
>
> Ahí lo tienen. Con PhnJ aislada, dos coma veinticuatro. Armando el sitio completo
> con PhnI, **cero coma cincuenta y cuatro, y en el primer modo.** Pasa holgado.
>
> Y acá el orden importa: **primero lo vimos en el control, después fuimos a la
> bibliografía** y encontramos que ya estaba descrito que el sitio está en esa
> interfaz. No lo asumimos de un paper: lo encontramos y después lo confirmamos. Y
> rehicimos todo el docking de los cinco candidatos con los sitios completos.
>
> Con eso, los cinco candidatos recuperan entre el ochenta y dos y el ochenta y
> ocho por ciento de los contactos del sitio experimental. El glifosato no entra en
> cualquier parte: entra donde tiene que entrar."

---

# 6. LA ESTRUCTURA EN 3D — 🎤 FRANCO  (1 min)

▶ **Eze: pasate a la SEGUNDA pestaña de terminal (`Cmd+T` ya abierta) y corré
PyMOL ahí.** Si lo corrés en la primera, te bloquea la terminal y después no
podés hacer el cierre.

```bash
pymol demo/demo_sitio_activo.pse
```

🖥 Se abre PyMOL con tres objetos ya cargados: `complejo`, `glifosato`,
`producto_cristal`. Rotá despacio con el mouse mientras Franco habla.
Si te piden acercar, escribí en la línea de PyMOL: `zoom glifosato, 6`

> "Esto es el sitio activo completo. El gris es PhnJ. El celeste es PhnI.
>
> El **rojo** es el glifosato que acoplamos nosotros. El naranja es el producto
> cristalográfico, en la posición donde la estructura experimental dice que tiene
> que estar. El glifosato es más chico: diez átomos pesados contra diecisiete.
> **Los diez caen a menos de dos ángstroms del producto**, y los centros están a
> uno coma cinco. Ocupa la misma mitad del sitio, la del fosfonato, que es justo
> donde está el enlace que la enzima rompe. Lo que sobra del naranja es el azúcar,
> que el glifosato no tiene.
>
> Y fíjense en lo otro: parte de la bolsa la aporta la cadena celeste, que es otra
> proteína. Ese es el hallazgo del que hablábamos: el sitio no es de PhnJ sola."

▶ **Eze: volvé a la primera pestaña con `Cmd+1`.** Dejá PyMOL abierto atrás, por
si lo piden de nuevo en las preguntas.

---

# 7. CIERRE — 🎤 EZE  (1 min)

> "Para terminar, dos cosas sobre cómo está hecho el trabajo."

▶

```bash
cut -f1,4,5 data/raw/MANIFEST.tsv | head -3 | column -t -s$'\t'
```

🖥 Tres columnas: archivo, fecha UTC de descarga, y la URL exacta de origen.

> "Cada archivo que bajamos quedó registrado con su URL, su fecha, su tamaño y su
> SHA256. Diecisiete archivos. Cualquiera puede verificar que los datos de entrada
> son los que decimos que son."

▶

```bash
cat results/homologos/criterios.json
```

🖥 El JSON con `max_evalue`, `min_cobertura_consulta_pct`, `min_identidad_pct`,
`ortologia`, `espacio_busqueda_secuencias: 45803`, `proteomas: 9`.

> "Y los criterios no están escondidos en el texto, están en un archivo: E-value,
> cobertura, identidad, el espacio de búsqueda completo.
>
> Cierro con lo que **no** podemos afirmar. No podemos ordenar a los cinco
> candidatos por afinidad: la diferencia entre el mejor y el peor es de cero coma
> trece kilocalorías por mol, y el error del programa es de dos. Sería como medir
> milímetros con una regla marcada en metros. Lo que sí afirmamos es que los cinco
> unen glifosato en el sitio correcto.
>
> Y entonces, ¿cuál priorizamos? *Agrobacterium tumefaciens* CHLDO. Y no por su
> afinidad, sino por cuatro evidencias independientes que apuntan al mismo lado: es
> un aislamiento argentino real de un campo de soja; creció en laboratorio con
> glifosato como única fuente de fósforo y fue el que mejor degradó; sus genes se
> expresan fuerte cuando hay herbicida, así que la capacidad está activa; y su PhnJ
> conserva el cien por ciento del sitio funcional.
>
> Esto es una priorización computacional: dice a quién conviene probar primero. El
> paso siguiente es el ensayo de crecimiento en laboratorio.
>
> Eso es todo. Gracias."

---

# CÓMO SE LEE CADA GRÁFICO

Esta parte **no se lee en voz alta**. Es para que los dos sepan qué están
mostrando y puedan contestar si el profesor señala la pantalla y pregunta.

---

## fig2 — Conservación por posición *(la que abrís en el punto 3)*

**Qué hay en cada eje**
- **Horizontal:** la posición dentro de la proteína, de la 1 a la 281. Es la
  proteína "desenrollada y puesta en fila".
- **Vertical:** conservación, de 0 a 1. Es la fracción de las **seis** secuencias
  alineadas (los cinco candidatos **más** *E. coli*) que comparten el aminoácido
  más frecuente en esa posición. 1,0 = las seis tienen el mismo.

**Qué es cada cosa**
- **Mancha azul con borde:** el perfil de conservación de toda la proteína.
  Sube y baja constantemente, entre 0,33 y 1,0, en escalones.
- **Línea punteada gris arriba:** el techo, el 1,0.
- **Puntos rojos (17):** los aminoácidos que tocan el sustrato, medidos a menos
  de 4,5 Å del producto en la estructura 7Z15.
- **Puntos dorados (4):** las cuatro cisteínas que sostienen el metal.
- **Punto verde (1):** la glicina 32, donde se forma el radical.

**La frase que resume el gráfico**
> "La mancha sube y baja por toda la proteína. Los veintidós puntos de colores
> están todos en el techo, sin una sola excepción."

**Si preguntan:**
- *"¿Por qué el fondo baja tanto en algunos lados?"* → Porque son posiciones
  donde los organismos difieren, y es lo esperable: son especies distintas. Lo
  llamativo no es que baje, es que **nunca baje donde hay un punto de color**.
- *"¿Sobre cuántas secuencias está calculado?"* → Seis: los cinco candidatos y
  *E. coli*. Por eso los valores van de a saltos: 6/6 = 1,0 · 5/6 = 0,83 ·
  4/6 = 0,67 · 3/6 = 0,5 · 2/6 = 0,33. No hay valores intermedios, y por eso el
  gráfico tiene esa forma de escalones.
- *"¿Por qué nunca llega a 0?"* → Porque siempre existe un aminoácido más
  frecuente. El piso real es 0,33, que es 2 de 6.
- *"¿Qué es I9X?"* → Es el código del producto de la reacción tal como está
  depositado en la estructura cristalográfica 7Z15.

---

## fig3 — Calidad de los modelos *(la del punto 4)*

Son **dos gráficos en una imagen**. Hay que tratarlos por separado.

### Panel izquierdo — Ramachandran
- **Horizontal:** porcentaje de aminoácidos, de 0 a 100.
- Cada fila es uno de los cinco candidatos.
- **Verde = favorecida** (ángulos normales), **dorado = permitida** (raros pero
  válidos), **rojo = atípica** (mal).
- Las barras están verdes casi enteras, con un hilito dorado al final.
  **No hay rojo en ninguna.**

> ⚠️ El rojo aparece en la leyenda pero no en las barras **porque vale cero**.
> Es el punto fuerte del panel, no un error del gráfico.

**Qué es Ramachandran, en una frase:** cada aminoácido se dobla en dos ángulos,
y no todas las combinaciones son físicamente posibles. Como el codo: dobla para
un lado y no para el otro. El gráfico cuenta cuántos quedaron en posiciones que
un codo real puede hacer.

### Panel derecho — Desvío contra el molde
- **Horizontal:** RMSD en ángstroms. **Más corto es más parecido al molde.**
- Los cinco dan entre **0,40 y 0,52 Å**. Al lado de cada barra está el TM-score
  (0,993 a 0,996; 1,0 sería idéntico).

> ⚠️ **Cuidado con este panel.** Parece el número más impresionante de la
> lámina, pero Franco va a decir en voz alta que **no valida nada**, porque los
> modelos están construidos a partir de ese mismo molde. Es circular. Si el
> profesor señala este panel y dice "qué buen resultado", la respuesta correcta
> es: *"Ese número no es evidencia, es consecuencia de cómo lo construimos. La
> evidencia es la comparación contra AlphaFold, que es un método independiente:
> 1,26 a 1,45 Å."*
>
> Y un dato que hay que tener a mano: **esa comparación externa existe para dos
> de los cinco candidatos**, no para los cinco, porque AlphaFold DB solo tiene
> modelo para dos de ellos. El README lo dice así ("donde existe modelo") y la
> tabla tiene dos filas. Si lo decís vos antes de que lo note el profesor, suma.

---

## fig4 — Docking de glifosato *(está en el README, no en la demo)*

- **Horizontal:** |ΔG| en kcal/mol. Está en valor absoluto, así que **barra más
  larga = se une mejor**.
- **Barra gris clara arriba:** *E. coli*, la estructura experimental. Es la
  referencia, no un candidato. Da −7,15.
- **Barras azules:** los cinco candidatos, de −6,51 a −6,64.

**Lo importante de este gráfico es que las cinco barras azules son casi iguales.**
Esa es la evidencia visual de que no se pueden ordenar: 0,13 kcal/mol de
diferencia, contra un error del programa de unas 2.

**Si preguntan:**
- *"Entonces el mejor es Ochrobactrum, que da −6,64"* → **Esta es la pregunta
  trampa.** No. La diferencia con el último es 0,13 y la resolución del método
  es ~2. Decir que uno es mejor que otro con esos números es medir milímetros
  con una regla marcada en metros. Por eso priorizamos CHLDO por otra vía, no
  por afinidad.
- *"¿Por qué E. coli da más que todos?"* → Porque es la estructura experimental
  real, no un modelo. Está ahí como referencia de cuánto da un sitio que sabemos
  que funciona.

---

## fig5 — El sitio activo en 3D *(lo que se ve en PyMOL, punto 6)*

**Los colores, de memoria:**

| Color | Qué es |
|---|---|
| Gris | PhnJ — nuestra proteína |
| Celeste pálido | **PhnI** — la proteína vecina |
| Verde azulado (sticks) | los aminoácidos del sitio que aporta **PhnJ** |
| Celeste claro (sticks) | los aminoácidos del sitio que aporta **PhnI** |
| Esfera gris oscura | el zinc |
| **Rojo** | el glifosato que acoplamos nosotros |
| **Naranja** | el producto cristalográfico (la respuesta conocida) |

> ⚠️ **A primera vista el rojo y el naranja parecen estar al lado, no encima.**
> Hay que saber por qué, porque salta a la vista: el producto cristalográfico es
> una molécula **más grande** (17 átomos pesados contra 10 del glifosato) e
> incluye un azúcar que el glifosato no tiene. Esa parte de más es la que se ve
> sobresalir. Lo medimos: **los 10 átomos del glifosato están a menos de 2 Å de
> algún átomo del producto**, y los centros a 1,49 Å. Se superponen donde
> importa: en el extremo del fosfonato, que es el enlace que la enzima rompe.

**El argumento visual del gráfico:** parte de la pared del hueco es celeste. Es
decir, la aporta **otra proteína**. Por eso el sitio no es de PhnJ sola, y por
eso el control de redocking fallaba con PhnJ aislada.

---

## fig6 — Los cinco modelos superpuestos *(está en el README)*

- Seis estructuras encimadas: **gris = la experimental**, y los cinco candidatos
  en celeste, salmón, verde claro, beige y violeta.
- Los sticks rojo oscuro del centro son los aminoácidos del sitio activo.

**Qué hay que ver:** que no se distinguen. Las cintas de colores recorren
exactamente el mismo camino y se entremezclan como si fueran una sola. Si los
modelos estuvieran mal plegados, verías una cinta suelta yéndose para otro lado.

**La frase:** *"Son seis proteínas distintas dibujadas una encima de la otra.
Que no puedas separarlas con la vista es el resultado."*

---

## Las dos palabras que más se repiten

**RMSD** — cuánto se desvían dos estructuras, en ángstroms. **Más chico es
mejor.** Referencia para tener en la cabeza: un enlace químico mide 1,5 Å. Así
que 0,5 Å es "prácticamente lo mismo", 2 Å es "el límite de aceptable", y 21 Å
(el ESMFold) es "esto es otra cosa".

**ΔG / afinidad** — cuánta energía gana el sistema cuando la molécula se mete en
el hueco. Es **negativo**, y cuanto más negativo, más fuerte se une. En fig4 está
graficado en valor absoluto para que la barra más larga sea la mejor.

---

# SI ALGO FALLA

| Falla | Qué hacés |
|---|---|
| Las tablas salen desalineadas | te olvidaste el `export LC_ALL=en_US.UTF-8`. Corrélo y repetí el comando. |
| PyMOL no abre | `open figures/fig5_sitio_activo.png` — es la misma imagen, estática. |
| PyMOL te bloqueó la terminal | `Cmd+Q` sobre PyMOL y vuelve el prompt. |
| El script 03 falla | `cat results/conservacion/integridad_por_organismo.tsv` — muestra el mismo resultado ya calculado. |
| No anda internet | no importa: todo está en el repo local, ningún comando de la demo descarga nada. |
| Se va el tiempo | saltá el punto 4 (modelado) pero **nunca** el punto 5, el control de redocking. Es el corazón del trabajo. |

---

# PREGUNTAS — QUIÉN CONTESTA QUÉ

**Para FRANCO** (búsqueda, modelado, docking):

**¿Por qué no usaron AlphaFold directamente para modelar?**
> "Lo usamos, pero como validación independiente. Para modelar elegimos el camino
> comparativo porque existe estructura experimental de la propia proteína, a uno
> coma nueve ángstroms y con el producto unido. Usar el molde real es mejor que
> predecir cuando el molde real existe."

**¿El docking rígido no es una limitación?**
> "Sí, y está declarada en el informe. No modela flexibilidad del receptor, y el
> clúster de hierro y azufre fisiológico está reemplazado por zinc en los
> cristales."

**¿Y si el control de redocking hubiera dado bien por casualidad?**
> "Habríamos publicado un ranking construido sobre un sitio incompleto. Por eso el
> control va antes de los resultados y no después."

**La validación contra AlphaFold, ¿es para los cinco candidatos?**
> "No, para dos: *Agrobacterium fabrum* C58 y *Ochrobactrum anthropi*. Son los
> únicos que tienen modelo en AlphaFold DB. Está declarado así en el informe, en
> la sección de calidad: validación externa *donde existe modelo*. Para los otros
> tres tenemos los controles internos —Ramachandran, atípicos, choques—, que los
> cinco pasan igual."

**Para EZE** (biología, residuos, trazabilidad, conclusión):

**¿Cuál es el mejor candidato?**
> "Por afinidad no podemos ordenarlos: cero coma trece kilocalorías por mol está
> muy por debajo de la resolución del programa. Priorizamos CHLDO por convergencia
> de evidencia independiente."

**¿Por qué PhnJ y no otra enzima del operón?**
> "Porque es la que ejecuta la ruptura del enlace carbono–fósforo. Es el paso
> irreversible: el que decide si la molécula se mineraliza o queda como AMPA."

**¿El glifosato es el sustrato real de PhnJ?**
> "No, y lo decimos en el informe. El sustrato fisiológico es el intermediario
> ribosilado. Nosotros modelamos glifosato en el sitio porque la pregunta del
> trabajo es si el sitio lo admite, no si es su sustrato natural."

**¿Cómo sabemos que los veintidós residuos son los correctos si UniProt no los tiene?**
> "Los medimos sobre la estructura experimental: los que están a menos de cuatro
> coma cinco ángstroms del producto unido. Y el control es que la estructura tiene
> dos copias de PhnJ y dieron la misma lista en las dos."
