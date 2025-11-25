from logic.mcd import calcular_mcd

def calcular_mcm(a, b):
    """MCM implementado sin librerías."""
    mcd = calcular_mcd(a, b)
    return abs(a * b) // mcd