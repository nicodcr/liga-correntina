# Revisión: tabla de posiciones (módulo datos)

Revisión del agente `revisor` contra `datos/specs/tabla-posiciones/` (spec, plan y tareas) y los estándares `docs/estandares/general.md` y `docs/estandares/datos.md`.

- **HU-1:** cumplida. La prueba `test_hu1_el_script_muestra_la_tabla_de_posiciones` (E2E nuevo). El E2E `test_el_script_corre_de_punta_a_punta` ya existía y sigue pasando: 7 tests pasan con `python -m pytest -q`.
- **CA-1 a CA-4:** cumplidos. Cada uno con su test: `test_ca1_el_lider_suma_puntos_y_goles_de_sus_partidos`, `test_ca2_los_partidos_sin_jugar_no_cuentan`, `test_ca3_empatados_en_puntos_se_ordenan_por_dg_y_gf` y `test_ca4_empatados_en_todo_se_ordenan_alfabeticamente`. Los valores coinciden con el CSV revisado a mano.
- **T3:** está bien marcada. El OK humano llegó antes de escribir el E2E de HU-1, que es el orden que pide `tasks.md`.
- **tasks.md:** T1 a T5 están marcadas y coinciden con lo hecho: README actualizado y spec en estado `implementada`. El "rojo" de T1 y el resumen final de T5 no se pueden comprobar desde los archivos.
- **Casos borde sin test:**
  - "Un equipo sin partidos jugados no aparece" es una decisión de la spec y no tiene test (en CA-2 los dos equipos juegan).
  - Un partido con un solo gol vacío: `posiciones.sql` filtra solo `goles_local IS NOT NULL`, así que con `goles_visitante` vacío el partido suma PJ con `NULL`.
  - CSV sin partidos jugados.
- **Código solo para que pase un test:** no hay. `escribir_csv` es un helper de test con 2 usos reales y el parámetro nuevo de `consultar` lo usa `posiciones`.
- **Alcance:** no hay cambios fuera de la spec. Son `liga.py` + `sql/posiciones.sql` (los prevé el plan), tests, README y specs.
- **Estándares, detalles menores:**
  - `equipo AS equipo` es un alias redundante.
  - En el SQL, 3 y 1 llegan como parámetros, pero el 0 por derrota queda fijo (`ELSE 0`).
  - El texto "Tabla de posiciones:" está escrito directo en `print`, sin constante.
  - `consultar` sigue sin type hints. No es función nueva, pero la firma cambió.
- **Fuera de esta tarea:** el CSV que ya existía usa nombres de clubes reales (boca-unidos, mandiyu, river…), y `general.md` pide datos inventados.
