# REFERENCIA — gráficos y preguntas

No se lee en voz alta. Es para consultar antes de la demo y durante las
preguntas. El guion que se sigue en vivo es [demo_en_vivo.md](demo_en_vivo.md).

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
