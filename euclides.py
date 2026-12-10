"""Implementación del algoritmo de Euclides para calcular el máximo común divisor (MCD)."""

from __future__ import annotations

import sys


def mcd(a: int, b: int) -> int:
    """Calcula el máximo común divisor de dos enteros usando el algoritmo de Euclides."""
    x = abs(a)
    y = abs(b)
    while y != 0:
        x, y = y, x % y
    return x


def mcd_con_pasos(a: int, b: int) -> tuple[int, list[tuple[int, int, int, int]]]:
    """Calcula el MCD devolviendo también la lista de pasos (dividendo, divisor, cociente, resto)."""
    x = abs(a)
    y = abs(b)
    pasos: list[tuple[int, int, int, int]] = []
    while y != 0:
        cociente = x // y
        resto = x % y
        pasos.append((x, y, cociente, resto))
        x, y = y, resto
    return x, pasos


def leer_entero(mensaje: str) -> int:
    """Solicita un número entero por consola hasta recibir una entrada válida."""
    while True:
        valor = input(mensaje).strip()
        try:
            return int(valor)
        except ValueError:
            print("Entrada no válida. Por favor, introduce un número entero.")


def main(argv: list[str] | None = None) -> int:
    """Punto de entrada principal del programa."""
    args = sys.argv[1:] if argv is None else argv

    if len(args) == 2:
        try:
            a = int(args[0])
            b = int(args[1])
        except ValueError:
            print("Error: los argumentos deben ser números enteros.", file=sys.stderr)
            return 1
    elif len(args) == 0:
        print("=== Calculadora de MCD - Algoritmo de Euclides paso a paso ===")
        a = leer_entero("Introduce el primer número entero: ")
        b = leer_entero("Introduce el segundo número entero: ")
    else:
        print("Uso: python euclides.py [num1 num2]", file=sys.stderr)
        return 1

    resultado, pasos = mcd_con_pasos(a, b)
    if pasos:
        print(f"\nPasos del algoritmo ({len(pasos)} iteraciones):")
        for idx, (dividendo, divisor, cociente, resto) in enumerate(pasos, start=1):
            print(f"  Paso {idx}: {dividendo} = {divisor} * {cociente} + {resto}")
    print(f"\nEl MCD({a}, {b}) es: {resultado}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
