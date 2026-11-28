import json
import os

ARCHIVO_GASTOS = "gastos.json"


def cargar_gastos():
    # Si el archivo todavía no existe, devolvemos una lista vacía
    if not os.path.exists(ARCHIVO_GASTOS):
        return []

    # Abrimos el archivo y cargamos los datos guardados en formato JSON
    with open(ARCHIVO_GASTOS, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_gastos(gastos):
    # Guardamos la lista completa en el JSON con sangría (indent=4) para que sea legible
    with open(ARCHIVO_GASTOS, "w", encoding="utf-8") as archivo:
        json.dump(gastos, archivo, indent=4, ensure_ascii=False)


def pedir_monto():
    # Bucle hasta que el usuario ingrese un número válido y positivo
    while True:
        entrada = input("Monto ($): ").replace(",", ".").strip()
        try:
            monto = float(entrada)
            if monto > 0:
                return monto
            print("El monto tiene que ser mayor que 0.")
        except ValueError:
            print("Ingresá un número válido (ej: 4500 o 1250.50).")


def agregar_gasto(gastos):
    descripcion = input("Descripción (ej. comida, sube, librería): ").strip()
    if not descripcion:
        print("La descripción no puede estar vacía.")
        return

    categoria = input("Categoría (ej. casa, facultad, ocio): ").strip().lower()
    if not categoria:
        categoria = "general"

    monto = pedir_monto()

    # Cada gasto es un diccionario con campos claros
    nuevo_gasto = {
        "descripcion": descripcion,
        "categoria": categoria,
        "monto": monto
    }

    gastos.append(nuevo_gasto)
    guardar_gastos(gastos)
    print("Gasto guardado correctamente.")


def listar_gastos(gastos):
    if not gastos:
        print("Todavía no hay gastos registrados.")
        return

    print("\n--- LISTADO DE GASTOS ---")
    total = 0.0
    for i, gasto in enumerate(gastos, start=1):
        print(f"{i}. [{gasto['categoria']}] {gasto['descripcion']} -> ${gasto['monto']:.2f}")
        total += gasto["monto"]

    print(f"Total acumulado: ${total:.2f}")


def resumen_por_categoria(gastos):
    if not gastos:
        print("No hay datos para resumir.")
        return

    totales = {}
    for gasto in gastos:
        cat = gasto["categoria"]
        # Si la categoría no está en 'totales', arranca en 0 y suma el monto
        totales[cat] = totales.get(cat, 0.0) + gasto["monto"]

    print("\n--- TOTAL POR CATEGORÍA ---")
    for cat, monto in totales.items():
        print(f"- {cat}: ${monto:.2f}")


def mostrar_menu():
    print("\n=== GESTOR DE GASTOS ===")
    print("1. Agregar gasto")
    print("2. Ver todos los gastos y total")
    print("3. Ver resumen por categoría")
    print("4. Salir")


def main():
    gastos = cargar_gastos()

    while True:
        mostrar_menu()
        opcion = input("Elegí una opción: ").strip()

        if opcion == "1":
            agregar_gasto(gastos)
        elif opcion == "2":
            listar_gastos(gastos)
        elif opcion == "3":
            resumen_por_categoria(gastos)
        elif opcion == "4":
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Probá del 1 al 4.")


if __name__ == "__main__":
    main()