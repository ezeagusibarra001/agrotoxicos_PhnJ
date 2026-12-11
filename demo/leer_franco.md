# LIBRETO — FRANCO

**Todo lo que está en bloque de cita se lee tal cual.** No hay que desarrollar nada.

**Vos no tocás la computadora.** Ezequiel comparte pantalla y ejecuta todos los
comandos. Vos solo hablás.

Cuando dice `⏸ EZE HABLA`, esperás. Al lado está la última frase de Ezequiel, que
es tu señal de entrada.

---

## 1. ⏸ EZE HABLA — el problema y por qué PhnJ (unos 2 minutos)

Abre el README, cuenta que el glifosato se degrada por el lado equivocado, el dato
del AMPA, y de dónde salieron las bacterias.

**Tu señal de entrada:** termina diciendo *"Franco les cuenta cómo buscamos la
enzima."*

---

## 2. ENTRÁS VOS — la búsqueda

*(Eze ya puso el embudo de filtros en pantalla)*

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

*(Eze cambia la pantalla a la tabla de candidatos)*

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

## 3. ⏸ EZE HABLA — los residuos catalíticos (unos 2 minutos)

Cuenta lo de la llave y las muescas, que UniProt no los tiene anotados, y pone a
correr un script en vivo.

**Tu señal de entrada:** termina diciendo *"Franco sigue con la parte
estructural."*

---

## 4. ENTRÁS VOS — modelado y calidad

*(Eze pone la figura de calidad en pantalla)*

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

## 5. SEGUÍS VOS — el docking y el hallazgo

**Esta es la parte más importante. Bajá el ritmo.**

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

*(Pausá. Dejá que caiga. Eze pone la tabla del control en pantalla.)*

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

## 6. SEGUÍS VOS — la estructura en 3D

*(Eze abre PyMOL y rota con el mouse)*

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

**Tu parte terminó. Eze cierra.**

---

## 7. ⏸ EZE CIERRA

Muestra la trazabilidad, dice las limitaciones y la conclusión.

---

## Si te preguntan a vos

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

**¿Cuál es el mejor candidato?**
> "Por afinidad no podemos ordenarlos: cero coma trece kilocalorías por mol está
> muy por debajo de la resolución del programa. Priorizamos CHLDO por convergencia
> de evidencia independiente."
