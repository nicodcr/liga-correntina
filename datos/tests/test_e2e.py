import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "liga.py"


@pytest.mark.e2e
def test_el_script_corre_de_punta_a_punta():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Fecha 1: 10 goles" in salida.stdout


@pytest.mark.e2e
def test_hu1_el_script_muestra_la_tabla_de_posiciones():
    # Dado el CSV de ejemplo
    # Cuando corro el script
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)
    # Entonces muestra la tabla con el lider primero
    assert "1. boca-unidos  PJ 2  GF 4  GC 1  DG +3  Pts 4" in salida.stdout
