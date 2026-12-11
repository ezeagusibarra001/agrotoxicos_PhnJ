# GUION — recorrido del README

Solo pantalla compartida con el README en GitHub. **No se abre la terminal.**
Se baja scrolleando, de arriba hacia abajo. Unos 10 minutos.

**Cómo se usa, en dos reglas:**

1. **📍 te dice dónde frenar el scroll.** Buscás ese título en pantalla y parás ahí.
2. **Todo lo que está en bloque de cita se lee tal cual.** No hay que entenderlo
   ni desarrollarlo: está escrito para que suene natural dicho en voz alta.

Los números están escritos en palabras ("veintiún coma siete ángstroms") para que
no trabes al leerlos.

> 💡 Para saltar entre secciones sin scrollear a mano, GitHub tiene un botón de
> índice (☰) arriba a la derecha del README. Te lleva directo a cada título.

Al final hay respuestas preparadas para las preguntas más probables.

*(Si en algún momento querés hacer la demo corriendo comandos en la terminal, ese
guion está en [demo_comandos.md](demo_comandos.md).)*

---

## 0 · Arranque (15 s)

**📍 El título, arriba de todo.**

> "Buenas. El trabajo busca bacterias de suelos argentinos que puedan degradar
> glifosato, partiendo de una enzima concreta: la C–P liasa PhnJ.
>
> Está todo en este informe. Lo vamos a recorrer de arriba a abajo."

*No leas el resumen. Scrolleá.*

---

## 1 · El problema — §1.1 (1 min)

**📍 "1.1. El problema"**

> "El punto de partida es una aclaración que define todo el trabajo: el problema
> no es que el glifosato no se degrade. **Se degrada del lado equivocado.**
>
> Aguanta por un enlace carbono–fósforo. Es una soldadura, no un tornillo: el
> agua y la luz no lo rompen.
>
> Hay dos caminos. Uno lo corta mal y deja AMPA, que todavía tiene esa soldadura:
> cambiás un contaminante por otro. El otro rompe la soldadura y deja fosfato y
> sarcosina, dos metabolitos comunes.
>
> ¿Cuál domina en el campo? En la región pampeana se midieron ocho mil
> microgramos por kilo de glifosato y casi **treinta y nueve mil de AMPA**. El
> suelo no está lleno del herbicida: está lleno del residuo de haberlo degradado
> mal."

---

## 2 · Por qué PhnJ y por qué estas bacterias — §1.2 y §1.3 (1 min)

**📍 "1.2. Por qué PhnJ"**

> "La enzima del camino bueno es la C–P liasa, que no trabaja sola: es un operón
> de catorce genes. De esos catorce, **PhnJ es la que ejecuta la ruptura del
> enlace**. Es el paso irreversible, el que decide si la molécula se mineraliza.
> Por eso es nuestro punto de partida."

**📍 "1.3. Por qué estos organismos"**

> "Y las bacterias no las elegimos nosotros. Un trabajo del CONICET-Rosario fue a
> campos de soja argentinos y aisló bacterias que crecen usando glifosato como
> **única fuente de fósforo**. Nuestro panel son esos géneros, más *E. coli* como
> control. Cada una está ahí porque alguien la sacó de un suelo argentino y midió
> que degrada."

---

## 3 · Metodología — §2 (40 s, rápido)

**📍 "2. Metodología". Scrolleá pasando por los subtítulos sin detenerte.**

> "La metodología son cinco pasos, cada uno con su script. Descarga de datos con
> trazabilidad, búsqueda de homólogos, derivación de los residuos funcionales,
> modelado estructural con su control de calidad, y docking.
>
> No me voy a detener acá: cada decisión está justificada en el texto, con la
> herramienta, la versión y el criterio. Vamos directo a los resultados."

---

## 4 · Los cinco candidatos — §3.1 (1,5 min)

**📍 "3.1. Cinco ortólogos de PhnJ en el panel argentino". Tabla del embudo.**

> "Partimos de la PhnJ de *E. coli* contra nueve proteomas: **cuarenta y cinco mil
> ochocientas secuencias**. Esta tabla es el embudo de filtros.
>
> E-value, para que no entre lo que se parece de casualidad. Cobertura del setenta
> por ciento, para que no se parezcan solo en un pedacito. Identidad del treinta.
>
> Pero el que importa es el último: el **mejor hit recíproco**. Que dos proteínas
> se parezcan no quiere decir que sean la misma. Buscamos de ida y de vuelta: si
> desde el candidato volvemos a caer en PhnJ, es el mismo gen. Los seis pasaron."

**📍 Bajá a la tabla de los cinco organismos.**

> "El control positivo funcionó: *E. coli* se recuperó a sí misma al cien por
> ciento. Los otros cinco son los candidatos:
>
> ***Pantoea ananatis***, con la identidad más alta, ochenta y nueve coma tres.
> ***Agrobacterium fabrum* C58**, setenta y siete.
> ***Agrobacterium tumefaciens* CHLDO**, setenta y siete.
> ***Ochrobactrum anthropi***, setenta y seis y medio.
> ***Achromobacter xylosoxidans***, setenta y cinco coma ocho.
>
> Los cinco con cobertura del noventa y siete por ciento y mejor hit recíproco
> confirmado."

---

## 5 · Lo que quedó afuera — §3.2 (1 min)

**📍 "3.2. Lo que quedó afuera también informa"**

> "Esta parte es la que más nos convenció de que el método andaba.
>
> En *Pantoea agglomerans* el gen aparece, pero partido en tres pedazos de ciento
> diecinueve, ochenta y cuatro y sesenta y ocho aminoácidos: son ORFs
> consecutivos. El gen está, lo que falla es el ensamblado del genoma. El filtro
> de cobertura hizo su trabajo.
>
> Y dos organismos directamente no tienen la enzima: *Pseudomonas putida* y
> *Acinetobacter*. Es más: *Pseudomonas* tiene nueve anotaciones de fosfonatos,
> pero todas de **transporte**, ninguna liasa. Sabe traer el glifosato adentro,
> no sabe romperlo.
>
> Y acá está el punto: esas tres son justo las que peor degradaban en los ensayos
> de laboratorio. **Nuestro análisis predijo la jerarquía experimental sin haberla
> visto.** Si hubiéramos encontrado la enzima en las que no degradan, habría que
> desconfiar del método."

---

## 6 · El sitio funcional — §3.3 (2 min) ⭐

**📍 "3.3. El sitio funcional está íntegro en los cinco candidatos". El gráfico.**

Primero explicá **qué es el gráfico**, antes de decir el resultado:

> "Tener el gen no alcanza. Una proteína son casi trescientos aminoácidos, pero
> solo un puñado hace el trabajo. Es como una llave: podés pintarla o ponerle un
> llavero, lo único que importa son las muescas de la punta.
>
> Este gráfico es eso. **En el eje horizontal está la proteína entera, desenrollada
> y puesta en fila, de la posición uno a la doscientos ochenta y uno.** En el
> vertical, qué fracción de las secuencias tiene el mismo aminoácido en ese punto:
> uno coma cero significa que todas coinciden.
>
> La mancha azul sube y baja todo el tiempo. Eso es normal: son especies
> distintas, difieren en un montón de lugares.
>
> **Ahora miren los puntos de colores.** Los rojos son los aminoácidos que tocan
> el sustrato. Los dorados, las cuatro cisteínas que sostienen el metal. El verde,
> la glicina donde se forma el radical. **Están todos clavados arriba, en el techo,
> sin una sola excepción.**"

**📍 Bajá a las tablas de abajo del gráfico.**

> "De dónde salieron esas veintidós posiciones es importante. No las copiamos de
> un paper: **UniProt, para esta proteína, no tiene anotado ni el sitio activo ni
> el sitio de metal.** Las derivamos nosotros de la estructura cristalográfica:
> diecisiete son las que están a menos de cuatro coma cinco ángstroms del producto
> de la reacción, cuatro son las cisteínas del metal, y una es la glicina treinta
> y dos.
>
> Las veintidós son idénticas en los cinco candidatos. Ni una sustitución. En el
> resto de la proteína, ochenta y cuatro por ciento. El test estadístico da
> **p = cuatro coma cinco por diez a la menos cinco**.
>
> La evolución deja cambiar la proteína en todos lados menos donde hace el
> trabajo."

---

## 7 · Los modelos — §3.4 (1 min)

**📍 "3.4. Modelos estructurales de calidad verificada"**

> "La función no depende de la lista de aminoácidos sino de cómo se dobla, así que
> necesitábamos la forma.
>
> Primero probamos ESMFold, pero no a ciegas: contra un caso cuya respuesta ya
> conocíamos. Le pedimos la PhnJ de *E. coli*, que tiene estructura experimental.
> **Se desvió veintiún coma siete ángstroms**; AlphaFold, cero coma noventa y
> cuatro. Un enlace químico mide uno coma cinco. Lo descartamos con el número en
> la mano, y quedó documentado.
>
> Fuimos a modelado comparativo. Los modelos dan entre noventa y seis y noventa y
> ocho por ciento de Ramachandran favorecida, **cero atípicos y cero choques**.
>
> Y un punto de honestidad: nuestros modelos se parecen al molde medio ángstrom,
> **pero eso no valida nada**, porque están construidos a partir de ese molde. La
> validación que vale es la externa, contra AlphaFold: uno coma tres ángstroms.
> Dos métodos independientes, mismo resultado."

---

## 8 · El hallazgo — §3.5 (1,5 min) ⭐⭐

**📍 "3.5. El sitio activo de PhnJ está incompleto sin PhnI"**

**Bajá el ritmo. Esta es la parte más importante del trabajo.**

> "Antes de probar con glifosato validamos el método con algo que ya sabíamos. Es
> como poner una pesa de un kilo en la balanza antes de pesar algo que no conocés.
>
> La estructura cristalográfica tiene el producto de la reacción unido, y sabemos
> exactamente dónde está. Lo sacamos y le pedimos al programa que lo volviera a
> ubicar. El criterio estándar del campo es menos de dos ángstroms.
>
> **Nos dio dos coma veinticuatro. Y no en la primera opción, sino en la tercera.
> El control falló.**"

*(Pausá un segundo.)*

> "Cuando un control falla tenés dos opciones: taparlo, o preguntarte por qué. **No
> fallaba el programa: el sitio estaba incompleto.**
>
> El sitio activo de PhnJ no está dentro de PhnJ. Está en la interfaz con PhnI, la
> subunidad vecina. Parte de la pared del hueco la aporta la otra proteína. Es como
> juntar las dos manos para sostener agua: con una sola, el agua se escapa.
>
> Con el sitio completo: **cero coma cincuenta y cuatro, y en el primer modo.**
>
> Y el orden importa: **primero lo vimos en el control, después fuimos a la
> bibliografía** y encontramos que ya estaba descrito. No lo asumimos: lo
> encontramos y después lo confirmamos. Y rehicimos todo el docking con los sitios
> completos."

---

## 9 · El docking — §3.6 (1 min)

**📍 "3.6. Los cinco candidatos unen glifosato en el sitio correcto". El gráfico.**

> "Acá está el docking sobre el sitio ya validado. **Las barras son la afinidad: más
> larga, se une mejor.** La gris de arriba es *E. coli*, la estructura experimental,
> que está como referencia.
>
> Y lo importante de este gráfico es que **las cinco barras azules son casi
> iguales**. Los cinco recuperan entre el ochenta y dos y el ochenta y ocho por
> ciento de los contactos del sitio experimental. El glifosato no entra en
> cualquier parte: entra donde tiene que entrar."

**📍 Bajá a la figura del sitio activo en 3D.**

> "Esto es el sitio completo. El gris es PhnJ, el celeste es PhnI. El rojo es el
> glifosato que acoplamos nosotros; el naranja, el producto cristalográfico, donde
> la estructura dice que va.
>
> El glifosato es más chico, diez átomos pesados contra diecisiete, pero los diez
> caen a menos de dos ángstroms del producto. Ocupa la misma mitad del sitio, la
> del fosfonato, que es justo el enlace que la enzima rompe.
>
> Y fíjense que parte de la bolsa la aporta la cadena celeste, que es otra
> proteína. Ese es el hallazgo del que hablábamos."

---

## 10 · Conclusiones — §4 (1,5 min) ⭐

**📍 "4. Conclusiones"**

> "Primero, lo que **no** podemos afirmar. **No podemos ordenar a los cinco
> candidatos por afinidad.** La diferencia entre el mejor y el peor es de cero coma
> trece kilocalorías por mol, y el error del programa es de dos. Sería medir
> milímetros con una regla marcada en metros. Decirlo es parte del resultado.
>
> Entonces, ¿con cuál nos quedamos? Con ***Agrobacterium tumefaciens* CHLDO**. Y no
> por su afinidad, sino porque **cuatro evidencias independientes apuntan al mismo
> lado**:
>
> uno, es un aislamiento argentino real, de la región sojera, no un proteoma de
> referencia elegido por conveniencia;
> dos, se lo caracterizó creciendo con glifosato como única fuente de fósforo, y
> fue de los que mejor degradó;
> tres, su clúster de genes se expresa fuerte cuando hay herbicida, así que la
> capacidad no solo está, está activa;
> y cuatro, su PhnJ conserva el cien por ciento del sitio funcional.
>
> Como **secundarios** proponemos *Ochrobactrum anthropi* y *Achromobacter
> xylosoxidans*, los otros dos géneros que aparecían entre los mejores
> degradadores, y *Pantoea ananatis*, que es la de mayor identidad de secuencia."

**📍 "4.1. Limitaciones"**

> "Y las limitaciones las decimos nosotros. El docking es rígido. Vina estima
> afinidad, no actividad: que el glifosato entre no demuestra que se procese. De
> hecho el sustrato real de la enzima es un intermediario ribosilado, no glifosato
> libre, así que lo que evaluamos es compatibilidad del sitio. Y el panel son seis
> géneros, no agota el suelo argentino."

---

## 11 · Cierre — §5 (30 s)

**📍 "5. Reproducibilidad". Scrolleá mostrando la estructura del repositorio.**

> "Por último: todo esto se reproduce con un comando. Cada archivo que bajamos
> quedó registrado con su URL, su fecha y su SHA256, y los criterios de filtrado
> están en un archivo aparte, no escondidos en el texto.
>
> Esto es una priorización computacional: dice a quién conviene probar primero. El
> paso siguiente es el ensayo de crecimiento en laboratorio.
>
> Eso es todo. Gracias."

---

## "¿Qué usaste para modelar, y cómo sabés que está bien?"

Son dos preguntas distintas. Contestá primero una y después la otra.

### Qué usé para modelar

> "Modelado comparativo. La idea es simple: existe la estructura experimental de
> la propia PhnJ, resuelta a uno coma nueve ángstroms y con el producto de la
> reacción adentro. Entonces no hay que adivinar la forma: se usa esa estructura
> como molde y se cambia solo lo que difiere en cada candidato.
>
> Concretamente, el molde es la cadena D de la estructura **7Z15**, doscientos
> setenta y ocho residuos. La correspondencia la da el alineamiento del paso
> anterior. Los cambios de aminoácido los hace **PDBFixer**, que reemplaza el
> residuo y reconstruye la cadena lateral. Y después se relaja con **OpenMM**,
> para resolver los choques que esos cambios introducen.
>
> Usamos **el mismo molde para los cinco**, a propósito, para que las métricas
> sean comparables entre ellos.
>
> Una cosa que **no** hicimos: las puntas N-terminales que el molde no cubre
> quedaron sin modelar. Inventar esas coordenadas sería agregar estructura sin
> respaldo."

**Si preguntan por qué no AlphaFold o ESMFold:**

> "Evaluamos ESMFold primero, y lo descartamos con un número. Le pedimos que
> predijera la PhnJ de *E. coli*, de la que ya existe estructura experimental, así
> que sabíamos la respuesta. **Se desvió veintiún coma siete ángstroms.** AlphaFold,
> con la misma secuencia, cero coma noventa y cuatro. Un enlace químico mide uno
> coma cinco ángstroms, así que veintiuno es una proteína desarmada.
>
> Y a AlphaFold lo usamos, pero del otro lado: como validación independiente, no
> para modelar. Cuando existe la estructura experimental de la propia proteína,
> usar el molde real es mejor que predecir."

### Cómo evalué que está bien

> "Con métricas que **no dependen del método de modelado**. Esto es importante:
> un modelo comparativo no tiene pLDDT, que es el puntaje de confianza que da
> AlphaFold. Así que usamos cuatro controles.
>
> **Uno, Ramachandran.** Cada aminoácido se dobla en dos ángulos y no todas las
> combinaciones son físicamente posibles: es como el codo, que dobla para un lado
> y no para el otro. Los umbrales los sacamos del conjunto **Top8000**, ocho mil
> estructuras de alta resolución. Resultado: entre noventa y seis y noventa y ocho
> por ciento en región favorecida, y **cero atípicos**.
>
> **Dos, choques estéricos**: pares de átomos que quedan a menos de dos coma dos
> ángstroms sin estar enlazados, o sea, átomos encimados. **Cero en los cinco.**
>
> **Tres, RMSD y TM-score contra el molde.** Acá va el punto de honestidad: dan
> medio ángstrom, pero **eso no valida nada**, porque los modelos están construidos
> a partir de ese molde. Es copiarle la tarea a alguien y después decir qué
> parecida quedó.
>
> **Cuatro, y esta es la que vale: validación externa contra AlphaFold DB.**
> Comparamos nuestros modelos con los de AlphaFold, que es un método
> completamente independiente, y coinciden en uno coma tres ángstroms. Dos
> caminos distintos llegando a la misma forma: eso sí es evidencia."

**Dos detalles por si aprietan:**

- *"¿Validaron el criterio de Ramachandran?"* → "Sí. Evaluamos el propio molde
  experimental con la misma métrica, como control de que el criterio no fuera
  demasiado laxo ni demasiado estricto."
- *"¿La comparación con AlphaFold es para los cinco?"* → "Para dos: *Agrobacterium
  fabrum* y *Ochrobactrum*. Son los únicos que tienen modelo en AlphaFold DB, y
  está declarado así en el informe. Para los otros tres quedan los controles
  internos, que los cinco pasan igual."

---

## "¿Y una vez que encontraste estas bacterias, qué sigue?"

Es **la pregunta más probable de todas**. Tenés dos versiones según cuánto
quieras arriesgar.

### Versión corta — la segura (30 s)

> "Lo que entregamos es una lista priorizada, no una solución. El trabajo dice a
> quién conviene probar primero, y eso ahorra tiempo y plata de laboratorio: en
> vez de ensayar seis géneros a ciegas, se arranca por uno con cuatro razones
> independientes para esperar que funcione.
>
> El paso siguiente es experimental y tiene tres etapas. Primero, crecer CHLDO con
> glifosato como única fuente de fósforo y medir cuánto degrada y cuánto AMPA
> deja. Segundo, expresar su PhnJ en un sistema heterólogo para confirmar que la
> enzima procesa el sustrato, porque nosotros mostramos que el sitio es compatible,
> no que haya actividad. Y tercero, recién ahí, pensar en el suelo."

### Versión larga — la que impresiona (1 min)

Agregá esto **después** de la corta:

> "Y hay un obstáculo que conviene decir antes de que nos lo señalen. En *E. coli*,
> el operón *phn* está bajo el control del regulón Pho: se reprime cuando hay
> fosfato disponible. La bacteria rompe el enlace carbono–fósforo porque está
> buscando fósforo, no porque quiera limpiar el campo.
>
> Fíjense en la consecuencia: los ensayos donde estas bacterias degradaron bien
> fueron con glifosato como **única** fuente de fósforo, que es justo la condición
> que desreprime el operón. Un lote fertilizado con fosfato no cumple esa
> condición.
>
> Así que el camino realista no es tirar la bacteria en el campo y esperar. Es
> entender bajo qué condiciones la vía se activa, y ahí se abren dos opciones: o
> se trabaja sobre la regulación, o se usa el sistema en un entorno controlado —un
> biorreactor para efluentes, agua de lavado de equipos de aplicación— donde esas
> condiciones se pueden fijar."

> ⚠️ Lo del regulón Pho **no está en el README**. Es biología conocida y encaja
> con nuestros datos, pero si el profesor pregunta "¿dónde está eso en el
> informe?", la respuesta honesta es: "no está, es una consideración para el
> trabajo siguiente". Si no te querés meter ahí, quedate con la versión corta.

### Si insisten: "¿entonces esto sirve para algo?"

> "Sirve para lo que dice que sirve. Descartamos dos géneros que no tienen la
> enzima, y eso es tiempo de laboratorio que ya no se gasta. Ordenamos los cinco
> que quedan con un criterio explícito. Y encontramos algo que no buscábamos: que
> el sitio activo necesita a PhnI, lo que significa que cualquier intento de
> ingeniería sobre PhnJ aislada arranca de un sitio incompleto. Eso vale para
> quien siga después de nosotros."

---

## Chuleta de números

| Qué | Cuánto |
|---|---|
| Secuencias buscadas | 45.803 |
| Candidatos | 5 (+ *E. coli* control) |
| Identidad | 75,8 % – 89,3 % |
| Posiciones funcionales conservadas | 22/22 — 100 % |
| p-valor | 4,5 × 10⁻⁵ |
| Ramachandran favorecida | 96,7 – 98,2 %, cero atípicos |
| ESMFold descartado | 21,71 Å (AlphaFold: 0,94) |
| Redocking PhnJ sola | 2,24 Å ❌ |
| Redocking PhnJ+PhnI | **0,54 Å** ✅ |
| Rango de afinidad | 0,13 kcal/mol (no discrimina) |
| Candidato prioritario | *A. tumefaciens* CHLDO |

Detalle de cada gráfico y preguntas probables: [referencia_graficos.md](referencia_graficos.md)
