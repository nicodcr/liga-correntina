from pathlib import Path

from liga import cargar, goles_por_fecha, posiciones

ENCABEZADO_CSV = "fecha,local,visitante,goles_local,goles_visitante"


def escribir_csv(carpeta: Path, filas: list[str]) -> Path:
    """Escribe un CSV de partidos de prueba y devuelve su ruta."""
    ruta = carpeta / "partidos.csv"
    ruta.write_text("\n".join([ENCABEZADO_CSV, *filas]) + "\n", encoding="utf-8")
    return ruta


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_el_lider_suma_puntos_y_goles_de_sus_partidos():
    # Dado el CSV de ejemplo
    base = cargar()
    # Cuando pido la tabla
    tabla = posiciones(base)
    # Entonces el primero es boca-unidos con PJ 2, GF 4, GC 1, DG 3, Pts 4
    assert tabla[0] == ("boca-unidos", 2, 4, 1, 3, 4)


def test_ca2_los_partidos_sin_jugar_no_cuentan(tmp_path):
    # Dado un partido jugado y otro sin goles
    ruta = escribir_csv(tmp_path, ["1,alfa,beta,2,0", "2,beta,alfa,,"])
    # Cuando pido la tabla
    tabla = posiciones(cargar(ruta))
    # Entonces solo cuenta el jugado
    assert tabla == [("alfa", 1, 2, 0, 2, 3), ("beta", 1, 0, 2, -2, 0)]


def test_ca3_empatados_en_puntos_se_ordenan_por_dg_y_gf():
    # Dado el CSV de ejemplo, con 4 equipos en 4 puntos
    base = cargar()
    # Cuando pido la tabla
    tabla = posiciones(base)
    # Entonces se ordenan por diferencia de gol y despues por goles a favor
    assert tabla[:4] == [
        ("boca-unidos", 2, 4, 1, 3, 4),
        ("sportivo", 2, 3, 1, 2, 4),
        ("camba-cua", 2, 4, 3, 1, 4),
        ("mandiyu", 2, 2, 1, 1, 4),
    ]


def test_ca4_empatados_en_todo_se_ordenan_alfabeticamente(tmp_path):
    # Dado dos equipos iguales en puntos, DG y GF
    ruta = escribir_csv(tmp_path, ["1,zeta,alfa,1,1"])
    # Cuando pido la tabla
    tabla = posiciones(cargar(ruta))
    # Entonces se ordenan por nombre
    assert tabla == [("alfa", 1, 1, 1, 0, 1), ("zeta", 1, 1, 1, 0, 1)]
