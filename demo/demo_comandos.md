# DEMO con terminal — guion corto

*(Alternativa a [demo_en_vivo.md](demo_en_vivo.md), que recorre solo el README.
Este guion corre comandos en vivo.)*

Terminal a la izquierda, esto a la derecha. **Eze ejecuta todo, Franco solo habla.**
Lo que está en cita se lee tal cual. Unos 10 minutos.

Explicación de los gráficos y preguntas probables: [referencia_graficos.md](referencia_graficos.md)

**Antes de empezar:**

```bash
cd ~/Desktop/agrotoxicos_PhnJ && export LC_ALL=en_US.UTF-8 && clear
```

Chequeo rápido (tiene que responder las tres cosas):

```bash
./.venv/bin/python -V && which pymol && ls results/homologos/embudo.tsv
```

Y abrí en el navegador `github.com/ezeagusibarra001/agrotoxicos_PhnJ`

---

## 1 · EZE — el problema

**Pantalla: el README en GitHub.**

> "Buenas. El trabajo es sobre biorremediación de glifosato en suelos argentinos.
>
> El problema no es que el glifosato no se degrade. Se degrada **del lado
> equivocado**. Aguanta por un enlace carbono–fósforo: es una soldadura, no un
> tornillo.
>
> Hay dos caminos. Uno lo corta mal y deja AMPA, que todavía tiene esa soldadura:
> cambia un contaminante por otro. El otro rompe la soldadura y deja fosfato y
> sarcosina. Ese sí lo mineraliza.
>
> ¿Cuál domina? En la región pampeana se midieron ocho mil microgramos por kilo de
> glifosato y casi **treinta y nueve mil de AMPA**. El suelo no está lleno del
> herbicida: está lleno del residuo de haberlo degradado mal.
>
> La enzima del camino bueno es la C–P liasa, un operón de catorce genes. De esos
> catorce, **PhnJ es la que ejecuta la ruptura**. Es el paso irreversible. Por eso
> arrancamos ahí.
>
> Y las bacterias no las elegimos nosotros: el CONICET-Rosario aisló trece
> bacterias de campos de soja argentinos que crecen usando glifosato como **única
> fuente de fósforo**. Nuestro panel son esos géneros, más *E. coli* de control.
>
> Franco cuenta cómo buscamos la enzima."

---

## 2 · FRANCO — la búsqueda

▶ **Eze:**
```bash
column -t -s$'\t' results/homologos/embudo.tsv
```

> "Partimos de la PhnJ de *E. coli* y la buscamos contra nueve proteomas con
> BLASTP: cuarenta y cinco mil ochocientas secuencias. Esto es el embudo de
> filtros.
>
> E-value, para que no entre lo que se parece de casualidad. Cobertura del setenta
> por ciento, para que no se parezcan solo en un pedacito. Identidad del treinta,
> que es el límite por debajo del cual parecerse en la secuencia ya no predice
> parecerse en la estructura.
>
> Pero el que importa es el cuarto: el **mejor hit recíproco**. Que dos proteínas
> se parezcan no quiere decir que sean la misma. Así que buscamos de ida y de
> vuelta: si desde el candidato volvemos a caer en PhnJ, es el mismo gen y no un
> primo lejano. Los seis la pasaron.
>
> Así quedaron **los cinco candidatos**."

▶ **Eze, cuando diga "los cinco candidatos":**
```bash
cut -f3,5,7,11 results/homologos/candidatos.tsv | column -t -s$'\t'
```
*(Son 6 filas: la primera es E. coli, la consulta.)*

> "Identidad de setenta y seis a ochenta y nueve por ciento, muy por encima del
> umbral.
>
> Y lo que quedó afuera informa igual. En *Pantoea agglomerans* el gen está partido
> en tres pedazos; *Pseudomonas putida* y *Acinetobacter* no lo tienen. Esas tres
> son justo las que peor degradaban en los ensayos. **Predijimos la jerarquía
> experimental sin haberla visto.**"

---

## 3 · EZE — los residuos

▶
```bash
open figures/fig2_conservacion_residuos.png
```

> "Tener el gen no alcanza. Una proteína son casi trescientos aminoácidos, pero
> solo un puñado hace el trabajo. Es como una llave: lo único que importa son las
> muescas de la punta.
>
> ¿De dónde sacamos esa lista? No la copiamos de un paper, porque **UniProt, para
> esta proteína, no tiene anotado ni el sitio activo ni el sitio de metal**. Las
> derivamos de la estructura. Son veintidós: diecisiete a menos de cuatro coma
> cinco ángstroms del producto en la 7Z15 —medidas, no supuestas—, cuatro cisteínas
> que agarran el metal, y la glicina treinta y dos del radical.
>
> Las veintidós están **idénticas en los cinco candidatos**. En el resto de la
> proteína, ochenta y cuatro por ciento. El test da p igual a cuatro coma cinco por
> diez a la menos cinco.
>
> La evolución deja cambiar la proteína en todos lados menos donde hace el trabajo."

▶ **Corré esto y seguí hablando (tarda 15 segundos):**
```bash
./.venv/bin/python scripts/03_residuos_cataliticos.py
```

> "Esto es esa verificación. Comprueba que cada residuo sea el esperado **antes** de
> medir nada; si no lo es, aborta. Y acabo de regenerar la figura: queda idéntica,
> bit a bit. El pipeline es determinista.
>
> Franco sigue con la estructura."

---

## 4 · FRANCO — modelado y calidad

▶ **Eze:**
```bash
open figures/fig3_calidad_modelos.png
```

> "La función de una proteína no depende de la lista de aminoácidos, sino de cómo
> se dobla. Necesitábamos la forma.
>
> Primero probamos ESMFold, pero no a ciegas: contra un caso cuya respuesta ya
> conocíamos. Le pedimos la PhnJ de *E. coli*, que tiene estructura experimental.
> **Se desvió veintiún coma siete ángstroms.** AlphaFold, cero coma noventa y
> cuatro. Un enlace químico mide uno coma cinco. Lo descartamos con el número en la
> mano.
>
> Fuimos a modelado comparativo: la estructura experimental como molde, cambiando
> solo lo que difiere. Los modelos dan entre noventa y seis y noventa y ocho por
> ciento de Ramachandran favorecida, **cero atípicos y cero choques**.
>
> Y un punto de honestidad: nuestros modelos se parecen al molde medio ángstrom,
> **pero eso no valida nada**, porque están construidos a partir de ese molde. La
> validación que vale es la externa, contra AlphaFold, que es independiente: uno
> coma tres ángstroms. Dos métodos distintos llegando al mismo resultado."

---

## 5 · FRANCO — el docking y el hallazgo

**Lo más importante de la presentación. Bajá el ritmo.**

> "¿El glifosato entra en el sitio? El docking prueba miles de posiciones dentro
> del hueco, como ver si un auto entra en una cochera: de frente, en reversa, en
> diagonal. Usamos AutoDock Vina, cinco repeticiones por receptor.
>
> Pero antes validamos el método con algo que ya sabíamos, como poner una pesa de
> un kilo en la balanza. La 7Z15 tiene el producto unido y sabemos exactamente
> dónde está: lo sacamos y le pedimos al programa que lo volviera a ubicar. El
> criterio del campo es menos de dos ángstroms.
>
> **Nos dio dos coma veinticuatro. Y en la tercera opción, no la primera. El
> control falló.**"

**Pausá. Dejá que caiga.**

▶ **Eze:**
```bash
column -t -s$'\t' results/docking/control1_redocking.tsv
```

> "No fallaba el programa: **el sitio estaba incompleto**. El sitio activo de PhnJ
> no está dentro de PhnJ, está en la interfaz con PhnI. Es como juntar las dos
> manos para sostener agua: con una sola se escapa.
>
> Ahí lo tienen. Con PhnJ aislada, dos coma veinticuatro. Con el sitio completo,
> **cero coma cincuenta y cuatro, y en el primer modo**.
>
> Y el orden importa: **primero lo vimos en el control, después fuimos a la
> bibliografía** y encontramos que ya estaba descrito. Rehicimos todo el docking con
> los sitios completos. Los cinco recuperan entre el ochenta y dos y el ochenta y
> ocho por ciento de los contactos experimentales."

---

## 6 · FRANCO — la estructura en 3D

▶ **Eze** *(si lo corrés acá te bloquea la terminal: al terminar hacé `Cmd+Q`)*
```bash
pymol demo/demo_sitio_activo.pse
```

> "El gris es PhnJ, el celeste es PhnI. El **rojo** es el glifosato que acoplamos
> nosotros; el **naranja**, el producto cristalográfico, donde la estructura
> experimental dice que va.
>
> El glifosato es más chico: diez átomos pesados contra diecisiete. Pero **los diez
> caen a menos de dos ángstroms del producto**. Ocupa la misma mitad del sitio, la
> del fosfonato, que es justo el enlace que la enzima rompe. Lo que sobra del
> naranja es el azúcar, que el glifosato no tiene.
>
> Y fíjense: parte de la bolsa la aporta la cadena celeste, que es otra proteína.
> **El sitio no es de PhnJ sola.**"

---

## 7 · EZE — el cierre

▶
```bash
cut -f1,4,5 data/raw/MANIFEST.tsv | head -3 | column -t -s$'\t'
```

> "Cada archivo que bajamos quedó registrado con su URL, su fecha, su tamaño y su
> SHA256. Diecisiete archivos. Cualquiera puede verificar que los datos de entrada
> son los que decimos."

▶
```bash
cat results/homologos/criterios.json
```

> "Y los criterios no están escondidos en el texto, están en un archivo.
>
> Cierro con lo que **no** podemos afirmar. No podemos ordenar a los cinco por
> afinidad: la diferencia es de cero coma trece kilocalorías por mol y el error del
> programa es de dos. Sería medir milímetros con una regla marcada en metros. Lo
> que sí afirmamos es que los cinco unen glifosato en el sitio correcto.
>
> ¿Cuál priorizamos entonces? ***Agrobacterium tumefaciens* CHLDO**. Y no por
> afinidad, sino por cuatro evidencias independientes: es un aislamiento argentino
> de un campo de soja; creció con glifosato como única fuente de fósforo y fue el
> que mejor degradó; sus genes se expresan con herbicida; y su PhnJ conserva el
> cien por ciento del sitio funcional.
>
> Es una priorización computacional: dice a quién conviene probar primero. El paso
> siguiente es el ensayo en laboratorio.
>
> Eso es todo. Gracias."

---

## Si algo falla

| Falla | Qué hacés |
|---|---|
| Tablas desalineadas | faltó el `export LC_ALL=en_US.UTF-8` |
| PyMOL no abre | `open figures/fig5_sitio_activo.png` |
| PyMOL te trabó la terminal | `Cmd+Q` y vuelve el prompt |
| El script 03 falla | `cat results/conservacion/integridad_por_organismo.tsv` |
| Sin internet | no importa, nada de la demo descarga nada |
| Se va el tiempo | saltá el punto 4, **nunca** el 5 |
