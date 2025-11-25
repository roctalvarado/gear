def calcular_mcd(a, b):
    """MCD usando el método iterativo (sin usar funciones built-in)."""
    while b != 0:
        a, b = b, a % b
    return abs(a)
