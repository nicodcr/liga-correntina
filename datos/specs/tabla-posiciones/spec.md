# Tabla de posiciones

**Módulo:** datos
**Estado:** implementada

## Problema
Se quiere ver la tabla de posiciones del torneo a partir de los partidos de `data/partidos.csv`.

## Decisiones
Lo que salió del grill-me.

- Puntos: 3 por ganar, 1 por empatar, 0 por perder.
- Los partidos sin jugar (goles vacíos) no cuentan.
- Orden: puntos, diferencia de gol, goles a favor y, si sigue el empate, nombre alfabético.
- Columnas: equipo, PJ, GF, GC, DG, Pts.
- Un equipo sin partidos jugados no aparece.
- Los equipos se muestran con el nombre del CSV (`boca-unidos`).
- `python liga.py` sigue mostrando los goles por fecha y agrega la tabla debajo.
- Supuesto: los puntos por victoria y empate son constantes en `liga.py` y se pasan a la consulta como parámetros.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | organizador de la liga | ver la tabla de posiciones al correr `python liga.py` | saber cómo va cada equipo en el torneo |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | el CSV de ejemplo | pido la tabla | el primero es `boca-unidos` con PJ 2, GF 4, GC 1, DG 3, Pts 4 |
| CA-2 | HU-1 | un partido jugado y otro sin goles | pido la tabla | solo cuenta el jugado: cada equipo tiene PJ 1 |
| CA-3 | HU-1 | el CSV de ejemplo, con 4 equipos en 4 puntos | pido la tabla | se ordenan por DG y después por GF: `boca-unidos`, `sportivo`, `camba-cua`, `mandiyu` |
| CA-4 | HU-1 | dos equipos iguales en puntos, DG y GF | pido la tabla | se ordenan alfabéticamente |

## Fuera de alcance
- Tabla hasta una fecha dada y filtros.
- Nombres completos de los equipos.
- Columnas PG, PE y PP.
