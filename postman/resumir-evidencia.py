"""Publica solamente los recuentos de Newman; el reporte original queda local."""
import json
import sys
from pathlib import Path


def resumir(reporte):
    estadisticas = reporte["run"]["stats"]
    resumen = {
        grupo: {campo: estadisticas[grupo][campo] for campo in ("total", "pending", "failed")}
        for grupo in ("requests", "assertions")
    }
    if any(type(valor) is not int or valor < 0 for grupo in resumen.values() for valor in grupo.values()):
        raise ValueError("los recuentos de Newman deben ser enteros no negativos")
    return resumen


if __name__ == "__main__":
    fuente, destino = map(Path, sys.argv[1:])
    resumen = resumir(json.loads(fuente.read_text(encoding="utf-8")))
    destino.write_text(json.dumps(resumen, indent=2) + "\n", encoding="utf-8")
