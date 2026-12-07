# Reparto de trabajo del equipo

El TP pide **commits significativos de todos los integrantes** y que cada uno pueda
defender lo que hizo en la exposición oral. Este documento reparte los cuatro bloques
obligatorios del enunciado y deja, para cada uno, tareas concretas que **todavía no
están hechas** — así cada commit agrega algo real y no es un retoque cosmético.

> **Importante:** cada integrante commitea con su propia identidad de git. No se
> commitea en nombre de otro. Antes del primer commit, cada uno configura:
>
> ```bash
> git config user.name "Nombre Apellido" && git config user.email "mail@ejemplo.com"
> ```

---

## Integrantes y bloques

| Integrante | Usuario de GitHub | Bloque del enunciado | Archivos que le pertenecen |
|---|---|---|---|
| *(completar)* | *(completar)* | **1. Búsqueda de homólogos** | `scripts/02_buscar_homologos.py`, README §2.2 y §3.1–3.2 |
| *(completar)* | *(completar)* | **2. Residuos catalíticos** | `scripts/03_residuos_cataliticos.py`, README §2.3 y §3.3 |
| *(completar)* | *(completar)* | **3. Modelado y calidad** | `scripts/04_modelado_calidad.py`, README §2.4 y §3.4 |
| *(completar)* | *(completar)* | **4. Docking** | `scripts/05_docking_glifosato.py`, README §2.5 y §3.5–3.6 |
| *(completar)* | *(completar)* | **Datos, figuras e informe** | `scripts/01`, `scripts/06`, `scripts/00`, introducción y referencias |

Si el equipo es de menos de cinco personas, el último bloque se reparte entre todos.
Si es de más, el bloque 4 se puede dividir en dos: controles (§3.5) y resultados (§3.6).

---

## Tareas pendientes por bloque

Son tareas acotadas (1–2 h cada una), independientes entre sí, y **cada una da pie a
uno o dos commits propios**. Nadie necesita esperar a que otro termine.

### Bloque 1 — Búsqueda de homólogos

1. **Sensibilidad de los umbrales.** Correr `02_buscar_homologos.py` cambiando
   `MIN_IDENTIDAD` a 25 % y a 40 %, y `MIN_COBERTURA` a 50 % y 85 %. Anotar en una
   tabla nueva (`results/homologos/sensibilidad_umbrales.tsv`) cuántos candidatos
   sobreviven en cada combinación. Si el conjunto de 5 no cambia, eso **refuerza** la
   conclusión y hay que decirlo en el README.
2. **Búsqueda recíproca explícita.** Guardar y versionar la tabla del RBH
   (`candidato → mejor hit en E. coli`) como evidencia, no sólo la columna `rbh`.
3. **Commit sugerido:** `homologos: analisis de sensibilidad de los umbrales de filtrado`

### Bloque 2 — Residuos catalíticos

1. **Entropía de Shannon por columna.** Hoy se mide conservación como fracción de
   identidad. Agregar entropía de Shannon por columna del alineamiento y comparar:
   es la métrica estándar y da el mismo mensaje por otra vía.
2. **Matriz de sustitución.** Para las posiciones *no* funcionales que sí cambian,
   clasificar cada sustitución como conservativa o no según BLOSUM62 y reportar el
   porcentaje. Sirve para mostrar que la deriva ocurre donde no importa.
3. **Commit sugerido:** `conservacion: entropia de Shannon por columna y clasificacion BLOSUM62`

### Bloque 3 — Modelado y calidad

1. **Validación cruzada del molde.** Hoy el molde es 7Z15 cadena D. Repetir el modelado
   de un candidato usando 4XB6 como molde y comparar los dos modelos entre sí. Si
   convergen, el resultado no depende de la elección del molde.
2. **Perfil de energía por residuo.** Exportar de OpenMM la energía por residuo del
   modelo minimizado y marcar los 10 residuos de mayor energía. Verificar que ninguno
   esté en el sitio funcional (si lo estuviera, sería un problema real).
3. **Commit sugerido:** `modelado: validacion cruzada con molde alternativo 4XB6`

### Bloque 4 — Docking

1. **Control de sitio señuelo (decoy).** Correr el docking de glifosato centrado en un
   punto de la superficie **fuera** del sitio activo. La afinidad debería ser
   notablemente peor. Es el control negativo que hoy falta.
2. **Docking de AMPA y de sarcosina.** Acoplar los dos productos posibles de la
   degradación y comparar con el glifosato. Da material para discutir la especificidad
   de la vía.
3. **Convergencia de exhaustividad.** Repetir con `exhaustiveness` 8, 16, 32 y 64 y
   mostrar que a 32 el resultado ya no cambia (justifica el parámetro elegido).
4. **Commit sugerido:** `docking: control negativo con sitio señuelo y curva de exhaustividad`

### Bloque 5 — Datos, figuras e informe

1. **Figura 1.** El README no tiene todavía una figura 1: falta el esquema de las dos
   vías de degradación (C–P liasa → sarcosina vs. C–P oxidorreductasa → AMPA). Se puede
   hacer en Inkscape o con matplotlib y guardar como `figures/fig1_vias_degradacion.png`.
2. **Verificación del manifiesto.** Escribir `scripts/07_verificar_manifiesto.py` que
   recalcule el SHA256 de cada archivo de `data/` y lo compare con `MANIFEST.tsv`.
   Es el chequeo de integridad que cierra la trazabilidad.
3. **Commit sugerido:** `figuras: esquema de las dos vias de degradacion del glifosato`

---

## Cómo commitear

Trabajar en una rama propia y abrir un pull request contra `main`. Así queda
registrado quién hizo qué y hay revisión cruzada, que es lo que el enunciado valora.

```bash
git checkout -b bloque2-conservacion
```

```bash
git add scripts/03_residuos_cataliticos.py results/conservacion/ && git commit
```

```bash
git push -u origin bloque2-conservacion
```

Reglas mínimas para que el historial se lea bien:

- **Un commit = un cambio con sentido.** No "varios arreglos".
- Mensaje en imperativo y en minúscula, con el bloque adelante:
  `conservacion: agregar entropia de Shannon por columna`.
- Si el commit cambia un resultado, **versionar también el `.tsv` o la figura
  regenerada** en el mismo commit. El código y el resultado no deben quedar desfasados.
- Si un cambio invalida algo escrito en el README, corregir el README en el mismo commit.

---

## Antes de entregar (9 de diciembre)

- [ ] Completar la tabla de integrantes de este documento y la línea `**Integrantes:**` del README
- [ ] Todos los integrantes tienen al menos dos commits propios en `main`
- [ ] `bash scripts/correr_todo.sh` corre de punta a punta en una máquina limpia
- [ ] Las figuras del README se ven en GitHub (rutas relativas, sin rutas absolutas)
- [ ] Cada uno repasó el [guion de la demo](../demo/GUION_DEMO.md) y sabe defender su bloque
