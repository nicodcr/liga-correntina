import csv
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).parent
PUNTOS_VICTORIA = 3
PUNTOS_EMPATE = 1


def cargar(ruta_csv=RAIZ / "data" / "partidos.csv"):
    """Carga el CSV en una base SQLite en memoria."""
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    with open(ruta_csv, encoding="utf-8", newline="") as archivo:
        filas = [
            (
                int(f["fecha"]),
                f["local"],
                f["visitante"],
                int(f["goles_local"]) if f["goles_local"] else None,
                int(f["goles_visitante"]) if f["goles_visitante"] else None,
            )
            for f in csv.DictReader(archivo)
        ]
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", filas)
    return base


def consultar(base, nombre, parametros=()):
    """Ejecuta sql/<nombre>.sql y devuelve las filas."""
    sql = (RAIZ / "sql" / f"{nombre}.sql").read_text(encoding="utf-8")
    return base.execute(sql, parametros).fetchall()


def goles_por_fecha(base):
    return consultar(base, "goles_por_fecha")


def posiciones(base: sqlite3.Connection) -> list[tuple]:
    """Devuelve la tabla de posiciones: equipo, pj, gf, gc, dg y pts."""
    return consultar(base, "posiciones", (PUNTOS_VICTORIA, PUNTOS_EMPATE))


if __name__ == "__main__":
    base = cargar()
    for fecha, goles in goles_por_fecha(base):
        print(f"Fecha {fecha}: {goles} goles")
    print("Tabla de posiciones:")
    for puesto, (equipo, pj, gf, gc, dg, pts) in enumerate(posiciones(base), start=1):
        print(f"{puesto}. {equipo}  PJ {pj}  GF {gf}  GC {gc}  DG {dg:+d}  Pts {pts}")
