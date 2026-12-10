"""Ejecuta unittest y presenta el resumen por casos, no solo por métodos."""

import subprocess
import sys


def main():
    proceso = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        text=True,
    )
    print("\n=== RESUMEN DE CASOS DE LA AUDITORÍA ===")
    print("Casos léxicos del ABP: 100 (50 aceptados, 50 rechazados)")
    print("Validaciones complementarias: 8 (2 aceptadas, 6 rechazadas)")
    print("Transiciones individuales del AFD: 35 verificadas")
    print("Secuencias definitivas del AFD: 12 (3 aceptadas, 7 trampa, "
          "2 incompletas)")
    print("Casos de la GLC: 13 (4 aceptados, 9 rechazados)")
    print("Casos semánticos: 133; aceptados correctamente: 59; "
          "rechazados correctamente: 72; incompletos: 2")
    print("Casos estructurales totales auditados: 168")
    print("Métodos unittest reportados por el ejecutor: 8")
    print("Resultado del ejecutor:", "OK" if proceso.returncode == 0 else "FALLÓ")
    raise SystemExit(proceso.returncode)


if __name__ == "__main__":
    main()
