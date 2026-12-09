# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Probar a mano: `python liga.py`

## Tabla de posiciones

`posiciones(base)` en `liga.py` devuelve la tabla (equipo, PJ, GF, GC, DG, Pts) usando `sql/posiciones.sql`.
Victoria 3 puntos, empate 1; los partidos sin jugar no cuentan. Orden: Pts, DG, GF y nombre.
`python liga.py` la muestra debajo de los goles por fecha. Spec: `specs/tabla-posiciones/`.
