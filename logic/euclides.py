def euclides(a, b):
    """Algoritmo de Euclides clásico para verificar el MCD."""
    pasos = []
    while b != 0:
        pasos.append((a, b, a % b))
        a, b = b, a % b
    return a, pasos