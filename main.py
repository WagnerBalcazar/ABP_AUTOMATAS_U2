"""Menú de consola del prototipo de facturación electrónica."""

from automata import clasificar, formato_traza, simular
from gramatica import arbol_texto, derivar
from validador import PATRONES, validar


def demostracion():
    print("\n=== DEMOSTRACIÓN DE LOS TRES NIVELES ===")
    print("\n[Nivel léxico]")
    lexicos = (
        ("RUC", "1790012345001"),
        ("Fecha de emisión", "31/02/2026"),
        ("Valor monetario", "45,50"),
        ("Número de comprobante", "001-001-000000123"),
        ("Número de comprobante", "001/001/000000123"),
        ("Clave de acceso", "0912202601179001234500110010010000001231234567811"),
        ("Fecha de emisión", "09/12/2026"),
    )
    for tipo, cadena in lexicos:
        print(f"{tipo}: {cadena!r} -> "
              f"{'ACEPTADA' if validar(tipo, cadena) else 'RECHAZADA'}")

    print("\n[Nivel de estados]")
    for cadena in ("gfea", "gfedgfea", "gfedgfedgfea", "fg", "gfa",
                   "gfe", "gfed", "gfe!"):
        estado, traza, _ = simular(cadena)
        print(f"{cadena!r}: {formato_traza(traza)} -> {estado}, "
              f"{clasificar(estado)}")

    print("\n[Nivel sintáctico]")
    gramatica = (
        "acxdeyfgizjhb", "acxdeyfgizjizjhb",
        "acxdeyfgizjizjizjhb", "acxdeyfgizjizjizjizjhb",
        "acxdeyfghb", "aeyfcxdgizjhb",
        "acxdeyfgizjh", "acxdeyfgizxjhb",
    )
    for cadena in gramatica:
        aceptada, pasos, arbol = derivar(cadena)
        print(f"{cadena!r} -> {'ACEPTADA' if aceptada else 'RECHAZADA'}")
        if aceptada:
            print("  derivación final:", pasos[-1])
            print("  árbol:", " / ".join(arbol_texto(arbol)))


def menu():
    while True:
        print("\n=== Facturación electrónica: Fase 6 ===")
        print("1. Validador de datos\n2. Simulador del AFD")
        print("3. Motor de derivación\n4. Demostración de los tres niveles\n0. Salir")
        opcion = input("Opción: ").strip()
        if opcion == "0":
            return
        if opcion == "1":
            tipos = list(PATRONES)
            for i, tipo in enumerate(tipos, 1):
                print(f"{i}. {tipo}")
            try:
                tipo = tipos[int(input("Tipo: ")) - 1]
            except (ValueError, IndexError):
                print("Tipo inválido.")
                continue
            valor = input("Cadena: ")
            print("Aceptada" if validar(tipo, valor) else "Rechazada")
        elif opcion == "2":
            cadena = input("Eventos (g, f, e, a, d): ").strip()
            estado, traza, aceptada = simular(cadena)
            print(formato_traza(traza))
            print(f"Estado final: {estado} — {'Aceptada' if aceptada else 'Rechazada'}")
        elif opcion == "3":
            cadena = input("Cadena: ").strip()
            aceptada, pasos, arbol = derivar(cadena)
            print("\n".join(f"{i}. {paso}" for i, paso in enumerate(pasos)))
            print("Resultado:", "Aceptada" if aceptada else "Rechazada")
            if arbol:
                print("\nÁrbol de derivación:")
                print("\n".join(arbol_texto(arbol)))
        elif opcion == "4":
            demostracion()
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    menu()
