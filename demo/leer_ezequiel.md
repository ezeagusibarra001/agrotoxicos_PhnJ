# LIBRETO — EZEQUIEL

**Todo lo que está en bloque de cita se lee tal cual.** No hay que desarrollar nada.

**Vos compartís pantalla y ejecutás todos los comandos**, también durante las
partes de Franco. Él solo habla.

Cuando dice `⏸ FRANCO HABLA`, vos no decís nada: ejecutás lo que esté indicado y
esperás. Al lado está la última frase de Franco, que es tu señal de entrada.

Antes de empezar, tené abierta una terminal acá:

```bash
cd ~/Desktop/agrotoxicos_PhnJ && export LC_ALL=en_US.UTF-8 && clear
```

Sin el `export LC_ALL`, las tablas con acentos salen desalineadas en el proyector.

Abrí además una **segunda pestaña** con `Cmd+T`: es para PyMOL, que bloquea la
terminal. Volvés a la primera con `Cmd+1`.

---

## 1. ABRÍS VOS

**Mostrá el README desde GitHub** (se ve renderizado; con `open` sale el
markdown crudo):

```
https://github.com/ezeagusibarra001/agrotoxicos_PhnJ
```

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
> degradado mal."

---

## 2. SEGUÍS VOS

> "La enzima del camino bueno es la C–P liasa. No trabaja sola: es parte de un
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

## 3. ⏸ FRANCO HABLA — la búsqueda

**Ejecutá esto apenas Franco empiece:**

```bash
column -t -s$'\t' results/homologos/embudo.tsv
```

**Y cuando él lo pida (va a decir "los cinco candidatos"):**

```bash
cut -f3,5,7,11 results/homologos/candidatos.tsv | column -t -s$'\t'
```

**Tu señal de entrada:** Franco termina diciendo *"...habría que desconfiar del
método."*

---

## 4. ENTRÁS VOS — los residuos

**Ejecutá:**

```bash
open figures/fig2_conservacion_residuos.png
```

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

**Ahora ejecutá esto y seguí hablando mientras corre (tarda unos 15 segundos):**

```bash
./.venv/bin/python scripts/03_residuos_cataliticos.py
```

> "Esto que está corriendo es esa verificación. Por cada posición funcional, el
> script comprueba que el residuo de la consulta sea el esperado **antes** de medir
> nada. Si la proteína no tuviera un triptófano en la posición 48, el script
> aborta. No se confía en la memoria de nadie, ni en la nuestra.
>
> Franco sigue con la parte estructural."

---

## 5. ⏸ FRANCO HABLA — modelado, calidad y el hallazgo

**Ejecutá cuando arranque:**

```bash
open figures/fig3_calidad_modelos.png
```

**Cuando diga "el control falló" — este es el momento importante:**

```bash
column -t -s$'\t' results/docking/control1_redocking.tsv
```

**Y cuando pase a la estructura en 3D:**

**Corré PyMOL en la SEGUNDA pestaña** (`Cmd+T`), porque bloquea la terminal y
después necesitás la primera para el cierre:

```bash
pymol demo/demo_sitio_activo.pse
```

*(Rotá despacio con el mouse mientras Franco habla. Si te pide acercar,
escribí en PyMOL: `zoom glifosato, 6`. Al terminar volvé con `Cmd+1`.)*

**Tu señal de entrada:** Franco termina diciendo *"...el sitio no es de PhnJ
sola."*

---

## 6. CERRÁS VOS

> "Para terminar, dos cosas sobre cómo está hecho el trabajo."

**Ejecutá:**

```bash
cut -f1,4,5 data/raw/MANIFEST.tsv | head -3 | column -t -s$'\t'
```

> "Cada archivo que bajamos quedó registrado con su URL, su fecha, su tamaño y su
> SHA256. Cualquiera puede verificar que los datos de entrada son los que decimos
> que son."

**Ejecutá:**

```bash
cat results/homologos/criterios.json
```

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

## Si algo falla

- **PyMOL no abre** → `open figures/fig5_sitio_activo.png`
- **El script 03 falla** → `cat results/conservacion/integridad_por_organismo.tsv`
- **Se va el tiempo** → saltá el punto 5 de Franco pero **nunca** el control de
  redocking.
