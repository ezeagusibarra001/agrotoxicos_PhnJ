# Guion de presentación a dos voces — Ezequiel y Franco

**20 minutos: 15 de exposición + 5 de demo.**

---

## Cómo usar este guion

**Lo que está entre comillas, dicelo tal cual.** Son solo los arranques de cada
parte, los traspasos y el cierre — que son los tres lugares donde una
presentación de dos se cae. El resto son puntos para desarrollar con tus
palabras. **No memorices los párrafos largos: entendé la idea y contala.**

**Regla de oro de las presentaciones en pareja:** el que no habla, **maneja el
teclado y el mouse**. Así el que habla mira a la gente y no a la pantalla. Está
marcado en cada parte quién habla y quién maneja.

**Segunda regla:** cuando termina tu parte, **callate y mirá a tu compañero**.
Ese gesto le avisa al público que cambia la voz. No se superpongan.

---

## El reparto en una mirada

| Tiempo | Habla | Maneja | Tema |
|---|---|---|---|
| 0:00–2:30 | **Ezequiel** | Franco | El problema |
| 2:30–4:00 | **Ezequiel** | Franco | Por qué PhnJ y por qué estas bacterias |
| 4:00–6:30 | **Franco** | Ezequiel | Bloque 1: búsqueda de homólogos |
| 6:30–9:00 | **Ezequiel** | Franco | Bloque 2: residuos catalíticos |
| 9:00–11:00 | **Franco** | Ezequiel | Bloque 3: modelado y calidad |
| 11:00–13:30 | **Franco** | Ezequiel | Bloque 4: docking **y el hallazgo** |
| 13:30–15:00 | **Ezequiel** | Franco | Conclusiones y límites |
| 15:00–18:00 | **Franco** | Ezequiel | DEMO parte 1: la estructura en 3D |
| 18:00–20:00 | **Ezequiel** | Franco | DEMO parte 2: el pipeline corriendo |

**Cada uno tiene su momento fuerte:** el de Ezequiel es de dónde salieron los 22
residuos (6:30). El de Franco es el control que falló (11:00). Esos dos son los
que hay que contar despacio y con ganas.

---

# EXPOSICIÓN

## 0:00 — EZEQUIEL abre (2:30)

*(Franco: dejá el README abierto en la pantalla, en el título)*

**Decí esto tal cual:**

> "Argentina es uno de los países que más glifosato aplica por hectárea en el
> mundo, y está medido que queda en el suelo. Pero el problema que investigamos no
> es si el glifosato se degrada. **Se degrada.** El problema es que se degrada del
> lado equivocado."

Y seguí con esto, que es el dato que sostiene todo el trabajo:

> "En la región pampeana mesopotámica, Primost y colaboradores midieron máximos de
> **8.105 microgramos por kilo de glifosato** y **38.939 de AMPA**. Casi cinco
> veces más AMPA que glifosato. O sea: el suelo no está lleno del herbicida, está
> lleno del residuo de haberlo degradado mal."

Después desarrollá, con tus palabras:

- El glifosato aguanta por **un enlace puntual: el carbono–fósforo**. Es una
  soldadura, no un tornillo: el agua y la luz no lo rompen.
- Hay **dos caminos**. Uno corta por el lado equivocado y deja **AMPA**, que
  todavía tiene esa soldadura: cambia un contaminante por otro. El otro rompe
  **justo la soldadura** y deja fosfato y sarcosina, dos metabolitos comunes: eso
  sí **mineraliza** el herbicida.
- Y los datos de campo dicen que el que domina es el primero.

**Cerrá tu primera parte así:**

> "Entonces nuestra pregunta fue: ¿hay bacterias en suelos argentinos que tengan
> la enzima del segundo camino?"

## 2:30 — EZEQUIEL sigue: por qué PhnJ y por qué estas bacterias (1:30)

- La enzima del camino bueno es la **C–P liasa**, y no trabaja sola: es parte de un
  operón de **14 genes** que se encienden juntos.
- De los 14, **PhnJ es la que ejecuta la ruptura**: el paso irreversible, el que
  decide si la molécula se mineraliza o no. Por eso es nuestro punto de partida.
- Las bacterias **no las elegimos nosotros**. Esta parte decila con énfasis:

> "El enunciado pedía organismos de suelos argentinos, y eso se podía resolver a
> dedo. En vez de eso lo anclamos en un trabajo experimental argentino: **Masotti y
> colaboradores, del CONICET-Rosario**, fueron a campos de soja, tomaron muestras
> de tierra y aislaron 13 bacterias capaces de crecer usando glifosato como
> **única fuente de fósforo**. Nuestro panel son esos seis géneros, más *E. coli*
> como control positivo. Cada bacteria está ahí porque alguien la sacó de un suelo
> argentino y midió que degrada."

**TRASPASO — decilo tal cual y mirá a Franco:**

> "Franco les cuenta cómo buscamos la enzima en esos genomas."

---

## 4:00 — FRANCO: Bloque 1, la búsqueda (2:30)

*(Ezequiel: abrí la sección 3.1 del README)*

**Arrancá así:**

> "Partimos de la PhnJ de *E. coli*, que es la versión mejor descrita, y la
> buscamos contra los nueve proteomas con BLASTP. En total, **45.803
> secuencias**."

Desarrollá los filtros. **No los enumeres como lista: explicá qué agujero tapa
cada uno.**

- **E-value ≤ 1e-10** → cuando comparás contra 45.000 secuencias, algunas se
  parecen por casualidad. Esto deja solo lo que tiene una chance en diez mil
  millones de ser azar.
- **Cobertura ≥ 70 %** → que no se parezcan en un pedacito. No se puede decir que
  dos libros son el mismo porque comparten un párrafo.
- **Identidad ≥ 30 %** → el límite de la **zona de penumbra** de Rost: por debajo,
  parecerse en la secuencia ya no predice parecerse en la estructura.

**Y acá el punto que más conviene lucir:**

> "Pero el filtro que de verdad importa es el cuarto, el **mejor hit recíproco**.
> Un E-value bajo te dice que dos proteínas se parecen. No te dice que sean la
> misma. Podrías estar agarrando un parálogo: una copia que se duplicó dentro de
> la especie y se dedicó a otra cosa.
>
> Entonces hicimos la búsqueda de ida **y de vuelta**. Buscamos PhnJ de *E. coli*
> en el genoma del candidato, y la proteína que encontramos la buscamos de vuelta
> contra todo el proteoma de *E. coli*. Si lo que aparece es otra vez PhnJ,
> entonces son el mismo gen y no primos lejanos. **Los seis la pasaron.**"

**Los resultados:** de 45.803 a **cinco candidatos** (más el control). Identidad
entre **75,8 % y 89,3 %** — muy por encima del umbral de 30 %, así que **ese
filtro no fue el que decidió el resultado**.

**Y cerrá con los negativos, que es lo más lindo del bloque:**

> "Y lo que quedó afuera también informa. En *Pantoea agglomerans* el gen está
> **partido en tres ORFs consecutivos**. Y *Pseudomonas putida* y *Acinetobacter*
> **no lo tienen**. Fíjense que esas son justo las tres que peor degradaban en los
> ensayos de Masotti. **Nuestro análisis predijo la jerarquía experimental sin
> haberla visto.** Si hubiéramos encontrado la enzima en las que no degradan,
> habría que desconfiar del método."

**TRASPASO:**

> "Pero tener el gen no alcanza. Eze."

---

## 6:30 — EZEQUIEL: Bloque 2, los residuos (2:30) ← **TU MOMENTO**

*(Franco: abrí `figures/fig2_conservacion_residuos.png`)*

**Arrancá con la idea, que es lo que la hace entendible:**

> "Una proteína son casi 300 aminoácidos, pero solo un puñado hace el trabajo. Es
> como una llave: podés pintarla, engrosarla, ponerle un llavero — lo único que
> importa son las muescas de la punta. Puede haber una proteína con 89 % de
> identidad que no funcione, porque el 11 % que cambió incluye justo una muesca.
> **Entonces hay que mirar las posiciones que importan, no el promedio.**"

**Y acá va el punto metodológico más fuerte del trabajo. Decilo despacio:**

> "La pregunta es de dónde saqués esa lista de posiciones. Lo fácil era copiarla de
> un paper. No lo hicimos, por un motivo concreto: **UniProt, para esta proteína,
> no tiene anotado ni el sitio activo ni el sitio de metal.** No están cargados. Si
> copiábamos de algún lado, estábamos confiando en la memoria de alguien.
>
> Así que las derivamos de evidencia estructural primaria. Son 22, y salen de tres
> lugares distintos:
>
> **Diecisiete** son los residuos que están a menos de **4,5 ángstroms** del
> producto de la reacción, tal como está unido en la estructura 7Z15. O sea: los
> medimos, no los supusimos. Y hay un control interno: esa estructura tiene **dos
> copias de PhnJ**, y los contactos salieron **idénticos en las dos**.
>
> **Cuatro** son las cisteínas que coordinan el metal en 4XB6, a distancias de 2,19
> a 2,41 ángstroms.
>
> Y **una** es la glicina 32, donde se forma el radical."

**Remate, que habla de cómo está hecho el código:**

> "Y el script no se cree su propia lista: antes de medir cualquier cosa,
> **verifica que en cada una de esas 22 posiciones esté el aminoácido esperado, y
> si no coincide, aborta**. Si la lista estuviera mal, el programa no corre."

**El resultado:**

- **22 de 22 posiciones, 100 % idénticas** en los cinco candidatos.
- En el resto de la proteína, **83,9 %**.
- **Mann-Whitney, p = 4,5 × 10⁻⁵**: si esas posiciones fueran como cualquier otra,
  una diferencia así de grande pasaría **4 veces en 100.000** por azar.

> "La frase que resume el bloque: **la evolución deja cambiar la proteína en todos
> lados menos donde hace el trabajo.**"

**TRASPASO:**

> "Hasta acá todo es texto. Para ver si el glifosato entra en algún lado hacía
> falta la forma en tres dimensiones. Franco."

---

## 9:00 — FRANCO: Bloque 3, modelado y calidad (2:00)

*(Ezequiel: abrí `figures/fig3_calidad_modelos.png`)*

- La secuencia es la lista de instrucciones; **la función depende de la forma
  final**, como un origami: la lista de pasos no sostiene nada, la grulla sí.
- Dos caminos: **predecir de cero** con redes neuronales, o **modelado
  comparativo** — usar la estructura experimental de una proteína casi idéntica
  como molde y cambiar solo lo que difiere.

**Contá el descarte de ESMFold así, que es un punto a favor:**

> "Primero evaluamos ESMFold. Pero **no lo usamos a ciegas**: lo probamos contra un
> caso cuya respuesta ya conocíamos. Es como pedirle a un GPS nuevo que te lleve a
> tu propia casa antes de confiarle un viaje.
>
> Le pedimos la estructura de la propia PhnJ de *E. coli*, de la que existe
> estructura experimental. **Se desvió 21,7 ángstroms.** AlphaFold, con la misma
> secuencia, **0,94**. Un enlace químico mide 1,5 ángstroms: 21,7 es una proteína
> desarmada, inservible para analizar un sitio de unión. **Lo descartamos con el
> número en la mano, y quedó documentado en el informe y en el historial de git.**"

- Fuimos entonces a **modelado comparativo**, que acá está en su escenario ideal:
  existe estructura experimental de la propia consulta a 1,93 Å **y con el producto
  unido**, y los candidatos tienen 75–89 % de identidad.
- Sustitución con **PDBFixer**, relajación con **OpenMM**. Y una decisión de
  honestidad: **las extensiones que el molde no cubre no las modelamos**. Inventar
  esas coordenadas sería agregar estructura sin respaldo.

**Validación:**

- **Ramachandran** 96,7–98,2 % favorecida, **cero atípicos**. Es como el codo: una
  articulación solo dobla para donde puede, y si un modelo la dobla al revés está
  mal sin necesidad de medir nada. Los umbrales los derivamos de la densidad del
  conjunto **Top8000**, y **evaluamos el molde experimental con la misma vara**,
  como control del criterio.
- **Cero choques** estéricos.

**Y el punto de honestidad — decilo vos antes de que lo pregunten:**

> "Nuestros modelos se parecen muchísimo al molde, medio ángstrom. **Pero eso no
> valida nada**, porque están construidos a partir de ese molde: es copiarle la
> tarea a alguien y después decir qué parecida quedó. **La validación que vale es
> la externa**: los comparamos contra AlphaFold, que es un método independiente, y
> coinciden en **1,26 a 1,45 ángstroms**. Dos métodos independientes llegando al
> mismo resultado: eso sí es evidencia."

## 11:00 — FRANCO sigue: Bloque 4, el docking (2:30) ← **TU MOMENTO**

*(Ezequiel: abrí `figures/fig4_docking_glifosato.png` y tené la terminal lista)*

- **Docking**: el programa prueba miles de posiciones y orientaciones del ligando
  en el hueco y puntúa cada una. Como probar si un auto entra en una cochera:
  de frente, en reversa, en diagonal.
- **AutoDock Vina 1.2.5**, caja centrada en el **centroide del ligando
  cristalográfico** —no a ojo, en el lugar donde la estructura dice que está el
  sitio— y **5 semillas por receptor**, porque el algoritmo tiene componente
  aleatorio y correrlo una vez no te dice si el resultado se repite.
- Detalle técnico que vale la pena: **no calculamos cargas de Gasteiger**. A
  diferencia de AutoDock 4, la función de scoring de Vina es empírica por tipos de
  átomo y **no usa cargas parciales**. Y además rompía la conversión del zinc.

**Ahora EL HALLAZGO. Bajá el ritmo, esto es lo mejor que tiene el trabajo:**

> "Antes de probar con glifosato validamos el método con algo que ya sabíamos. Es
> como poner una pesa de un kilo en la balanza antes de pesar algo que no conocés:
> si marca un kilo, le crees.
>
> La estructura 7Z15 tiene el producto de la reacción unido, y sabemos exactamente
> dónde está. Así que lo sacamos y le pedimos al programa que lo volviera a ubicar.
> El criterio estándar del campo es **menos de 2 ángstroms**.
>
> **Nos dio 2,24. Y no en el primer modo, sino en el tercero. El control falló.**"

*(Pausá un segundo. Dejá que caiga.)*

> "Cuando un control falla tenés dos opciones: taparlo, o preguntarte por qué. **No
> fallaba el programa: el sitio estaba incompleto.**
>
> El sitio activo de PhnJ **no está dentro de PhnJ**: está en la **interfaz con
> PhnI**, la subunidad vecina. Parte de la pared del hueco la aporta la otra
> proteína. Es como juntar las dos manos ahuecadas para sostener agua: **con una
> sola mano el agua se escapa, no porque el agua esté mal, sino porque falta la
> otra mitad del recipiente.** Nosotros estábamos estudiando una mano sola."

**Mostralo en la terminal.** *(Ezequiel ejecuta)*

```bash
column -t -s$'\t' results/docking/control1_redocking.tsv
```

> "Ahí está. Con PhnJ aislada, **2,24**. Armando el sitio completo con PhnI,
> **0,54 ángstroms, y en el primer modo**. Pasa holgado.
>
> Y acá el orden importa: **primero lo vimos en el control, después fuimos a la
> bibliografía** y encontramos que Amstrup y colaboradores, en 2023, ya habían
> descrito el sitio en esa interfaz. No lo asumimos de un paper: lo encontramos y
> después lo confirmamos. **Y rehicimos todo el docking de los cinco candidatos con
> los sitios completos ensamblados.** Los números del informe son esos."

**Resultado final:** los cinco recuperan **82–88 % de los contactos del sitio
experimental**. El glifosato no entra en cualquier parte: entra donde tiene que
entrar.

**TRASPASO:**

> "Eze cierra con lo que esto permite afirmar, y con lo que no."

---

## 13:30 — EZEQUIEL cierra (1:30)

*(Franco: volvé a la sección 4 del README)*

**Empezá por lo que NO se puede decir. Es contraintuitivo pero funciona mejor:**

> "Lo primero que hay que decir es lo que este trabajo **no** puede afirmar.
>
> **No podemos ordenar a los cinco candidatos por afinidad.** La diferencia entre
> el mejor y el peor es de **0,13 kilocalorías por mol**, y el margen de error de
> Vina es de alrededor de **2**. Sería como medir la altura de cinco personas con
> una regla marcada solo en metros y afirmar que una es más alta por un milímetro.
> **El instrumento no ve esa diferencia.**
>
> Lo que sí afirmamos es que los cinco unen glifosato en el sitio correcto.
>
> Y el docking mide **afinidad, no catálisis**: que entre no demuestra que se
> procese. De hecho la C–P liasa actúa sobre el intermediario ribosilado, no sobre
> glifosato libre. Esto evalúa **compatibilidad del sitio**."

**Y ahora la conclusión, que es fuerte justamente porque no se apoya en el
número del docking:**

> "Entonces, ¿cuál priorizamos? **Agrobacterium tumefaciens CHLDO.** Y no por su
> afinidad, sino por **convergencia de cuatro evidencias independientes**:
>
> es un **aislamiento argentino real**, de un campo de soja, no un proteoma de
> referencia elegido por conveniencia; **creció en laboratorio con glifosato como
> única fuente de fósforo** y fue el que mejor degradó; su clúster *phn* **se
> expresa fuertemente en presencia del herbicida**, así que la capacidad no solo
> está escrita, está activa y regulada; y su PhnJ conserva el **100 %** del sitio
> funcional.
>
> Cuatro líneas de evidencia distintas apuntando al mismo organismo es más fuerte
> que un número grande. Como secundarios proponemos *Ochrobactrum anthropi* y
> *Achromobacter xylosoxidans*, y *Pantoea ananatis*, que es la de mayor identidad.
>
> Esto es una **priorización computacional**: dice a quién conviene probar primero.
> El paso siguiente concreto es el **ensayo de crecimiento con glifosato como única
> fuente de fósforo**."

**Y abrí la demo:**

> "Les mostramos el sitio activo y el pipeline corriendo. Franco."

---

# DEMO (5 minutos)

## Antes de entrar al aula

```bash
cd ~/Desktop/agrotoxicos_PhnJ && pymol demo/demo_sitio_activo.pse
```

- [ ] PyMOL abre y se puede rotar con el mouse
- [ ] Terminal con fuente grande (Cmd + varias veces) y fondo claro
- [ ] `open figures/` para tener las cinco figuras listas por si falla algo
- [ ] **Nada de la demo necesita internet.** Si no hay wifi, funciona igual.

## 15:00 — FRANCO narra la estructura en 3D (3:00)

*(Ezequiel: abrí PyMOL y rotá despacio cuando Franco lo pida)*

**Lo que se ve en pantalla:**

| Color | Qué es |
|---|---|
| Gris | PhnJ del candidato |
| Celeste pálido | **PhnI** — la que completa el sitio |
| Varillas verde azulado | residuos del sitio que aporta PhnJ |
| Varillas celestes | los que aporta PhnI |
| Esfera gris | el zinc |
| **Rojo** | **el glifosato que acoplamos nosotros** |
| Naranja translúcido | el producto cristalográfico, en su posición experimental |

**Decí esto mientras Eze rota:**

> "El rojo es el glifosato que acoplamos. El naranja es dónde la estructura
> experimental dice que tiene que caer. **Están uno encima del otro.**
>
> Y fíjense en lo otro: parte de la bolsa la aporta la cadena celeste, que es
> **otra proteína**. Ese es el hallazgo del que hablábamos: el sitio no es de PhnJ
> sola."

Comandos para pedirle a Eze, si querés mostrar más:

```bash
hide everything, producto_cristal
```

```bash
show sticks, producto_cristal
```

```bash
zoom glifosato, 6
```

## 18:00 — EZEQUIEL muestra el pipeline (2:00)

*(Franco: maneja la terminal; Eze habla)*

**Primero, que el código corre de verdad.** Este paso tarda ~1 minuto, es el ideal
para mostrar en vivo:

```bash
./.venv/bin/python scripts/03_residuos_cataliticos.py
```

**Mientras corre, decí:**

> "Lo que están viendo es la verificación de la que hablé: por cada posición
> funcional, el script comprueba que el residuo de la consulta sea el esperado antes
> de medir conservación. Si P16688 no tuviera un triptófano en la 48, **el script
> aborta**. No se confía en la memoria de nadie, ni en la nuestra."

**Segundo, la trazabilidad:**

```bash
head -3 data/raw/MANIFEST.tsv
```

> "Cada archivo que bajamos quedó con su URL, su fecha en UTC, su tamaño y su
> **SHA256**. Cualquiera puede verificar que los datos de entrada son los que
> decimos que son."

**Tercero, que los umbrales no están escondidos en el texto:**

```bash
cat results/homologos/criterios.json
```

> "Y los criterios están en un archivo, no hardcodeados en el informe: E-value,
> cobertura, identidad, el espacio de búsqueda completo. **El trabajo es
> reproducible: un solo comando lo corre de punta a punta.**"

**Cierre, Ezequiel:**

> "Eso es todo. Gracias."

---

# Preguntas: quién contesta qué

**Acuerden esto antes de entrar.** Si los dos arrancan a la vez queda mal, y si
ninguno arranca, peor. **El que no le toca puede sumar al final con "y agrego una
cosa".**

### Contesta EZEQUIEL

**¿Por qué solo nueve proteomas y no todo el NCBI?**
Porque la pregunta no era "quién tiene phnJ en el planeta", sino quién lo tiene
entre los géneros que habitan suelos agrícolas argentinos y ya mostraron capacidad
degradativa medida. Con control positivo y negativos que salieron negativos.

**¿Por qué identidad ≥ 30 %?**
Zona de penumbra de Rost 1999. Y nuestros candidatos están en 75–89 %, así que no
fue el filtro que decidió.

**¿Por qué mejor hit recíproco y no solo E-value?**
Para separar ortólogos de parálogos. El E-value dice "se parecen"; el recíproco
dice "son el mismo gen en dos genomas".

**¿De dónde sacaron los residuos catalíticos?**
De las estructuras, midiendo contactos. UniProt no los tiene anotados para esta
proteína. 17 a menos de 4,5 Å del producto en 7Z15, 4 coordinando el metal en
4XB6, y Gly32.

**¿Y los resultados negativos?**
Tienen valor predictivo: predicen la jerarquía de degradación que Masotti midió
experimentalmente.

### Contesta FRANCO

**¿Por qué no usaron AlphaFold directamente para modelar?**
Lo usamos, pero como **validación independiente**. Para modelar elegimos el camino
comparativo porque existe estructura experimental de la propia consulta, a 1,93 Å
y con el producto unido. Usar el molde real es mejor que predecir cuando el molde
real existe.

**¿Vina no usa cargas parciales?**
No: su función de scoring es empírica por tipos de átomo, a diferencia de AutoDock
4. Está documentado en `results/docking/parametros.tsv`.

**¿Por qué RMSD y TM-score en Python y no con TM-align?**
Con 75–89 % de identidad y el mismo esqueleto, la correspondencia residuo a
residuo ya la da el alineamiento, así que una superposición de Kabsch sobre Cα es
la medida directa. TM-align resuelve el caso en que la correspondencia **no** se
conoce, que no es el nuestro.

**¿El docking rígido no es una limitación?**
Sí, y está declarada. No modela flexibilidad del receptor, y el clúster [4Fe-4S]
fisiológico está reemplazado por zinc en los cristales.

**¿Y si el control de redocking hubiera dado bien por casualidad?**
Habríamos publicado un ranking construido sobre un sitio incompleto. **Por eso el
control va antes de los resultados y no después.**

### La pregunta trampa, para cualquiera de los dos

**"¿Entonces cuál es el mejor candidato?"**

No contesten con un nombre y nada más. Contesten:

> "Por afinidad no podemos ordenarlos: 0,13 kcal/mol está muy por debajo de la
> resolución de Vina. Priorizamos CHLDO por convergencia de evidencia
> independiente: aislamiento argentino, degradación medida en laboratorio, genes
> activos frente al herbicida y sitio 100 % conservado."

---

# Números de memoria (una mirada antes de entrar)

- **45.803** secuencias buscadas → **5** ortólogos
- Identidad: **75,8 %** a **89,3 %**
- **22 de 22** posiciones funcionales idénticas · **p = 4,5 × 10⁻⁵**
- Resto de la proteína: **83,9 %** de conservación
- Ramachandran favorecida: **96,7–98,2 %** · atípicos: **0** · choques: **0**
- Validación externa vs AlphaFold: **1,26–1,45 Å**
- ESMFold descartado: **21,7 Å** contra **0,94 Å** de AlphaFold
- Redocking: **2,24 Å** sin PhnI → **0,54 Å** con el sitio completo
- Contactos del sitio recuperados: **82–88 %**
- Diferencia entre candidatos: **0,13 kcal/mol** (error de Vina: **~2**)
- AMPA vs glifosato en campo: **38.939** contra **8.105 µg/kg**

---

# Si algo falla

- **PyMOL no abre** → usá `figures/fig5_sitio_activo.png`, que es la misma imagen
  renderizada. Decí "tenemos la sesión interactiva, les muestro el render".
- **El script falla en vivo** → `cat results/conservacion/integridad_por_organismo.tsv`
  muestra el resultado ya calculado. Decí "está corrido, les muestro la salida".
- **No hay proyector** → el README en el celular. Toda la exposición se sostiene
  sin pantalla; la demo es lo único que la necesita.
- **Se va el tiempo** → saltate el Bloque 3 (modelado) y andá directo al control de
  redocking. **El hallazgo de PhnI no se negocia: es lo mejor que tienen.**
