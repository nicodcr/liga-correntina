# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código
- `datos/liga.py` (función `posiciones` y salida en `__main__`), más su consulta `datos/sql/posiciones.sql`.

## Enfoque
- La consulta arma un CTE con una fila por equipo y partido jugado (como local y como visitante, con `UNION ALL`) y filtra los goles `NULL`.
- Después agrupa por equipo y calcula PJ, GF, GC, DG y Pts. Los puntos llegan como parámetros `?`.
- `ORDER BY` puntos, DG, GF (descendente) y equipo (ascendente).
- `consultar` acepta parámetros opcionales; `posiciones(base)` solo llama a `consultar` con las constantes `PUNTOS_VICTORIA` y `PUNTOS_EMPATE`.

## Estándares que aplican
- SQL en `sql/`, palabras clave en mayúscula, alias con `AS`, sin `SELECT *`, máximo 25 líneas, `ORDER BY` con desempate.
- Type hints y docstring de una línea en `posiciones`; constantes en `UPPER_SNAKE_CASE`.
- Tests `test_ca<N>_...` en `tests/test_liga.py`; E2E en `tests/test_e2e.py` con `@pytest.mark.e2e`.

## Riesgos y casos borde
- Partidos sin jugar: se filtran con `IS NOT NULL`, si no suman PJ.
- Un empate en todo depende del orden alfabético, no del orden del CSV.
- No romper el test ni el E2E que ya existen (goles por fecha).
