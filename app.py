"""Petite calculatrice en ligne de commande."""

import argparse
import operator

OPERATIONS = {
    "add": operator.add,
    "sub": operator.sub,
    "mul": operator.mul,
    "div": operator.truediv,
    "mod": operator.mod,
}


def calculer(operation: str, a: float, b: float) -> float:
    """Applique l'opération demandée à a et b."""
    if operation not in OPERATIONS:
        raise ValueError(f"Opération inconnue : {operation}")
    if operation == "div" and b == 0:
        raise ValueError("Division par zéro impossible")
    if operation == "mod" and b == 0:
        raise ValueError("Modulo par zéro impossible")
    return OPERATIONS[operation](a, b)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=OPERATIONS)
    parser.add_argument("a", type=float)
    parser.add_argument("b", type=float)
    args = parser.parse_args(argv)

    try:
        resultat = calculer(args.operation, args.a, args.b)
    except ValueError as erreur:
        parser.error(str(erreur))
    print(resultat)


if __name__ == "__main__":
    main()
