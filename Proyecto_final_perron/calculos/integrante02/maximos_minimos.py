
import sympy as sp


def calcular_puntos_criticos(funcion, variables):
    """
    Encuentra los puntos criticos de una funcion.
    """
    derivadas = [sp.diff(funcion, variable) for variable in variables]

    puntos = sp.solve(derivadas, variables, dict=True)

    return puntos


def clasificar_punto(funcion, variables, punto):
    """
    Clasifica un punto critico usando la matriz Hessiana.
    """
    hessiana = sp.hessian(funcion, variables)
    hessiana_punto = hessiana.subs(punto)

    valores_propios = list(hessiana_punto.eigenvals().keys())

    positivos = all(valor.is_positive for valor in valores_propios)
    negativos = all(valor.is_negative for valor in valores_propios)

    if positivos:
        clasificacion = "Minimo local"
    elif negativos:
        clasificacion = "Maximo local"
    elif any(valor.is_positive for valor in valores_propios) and any(
        valor.is_negative for valor in valores_propios
    ):
        clasificacion = "Punto silla"
    else:
        clasificacion = "No se pudo determinar"

    return {
        "punto": punto,
        "hessiana": hessiana_punto,
        "valores_propios": valores_propios,
        "clasificacion": clasificacion
    }


def calcular_maximos_minimos(funcion, variables):
    """
    Encuentra y clasifica los puntos criticos de una funcion.
    """
    puntos = calcular_puntos_criticos(funcion, variables)

    resultados = []

    for punto in puntos:
        resultado = clasificar_punto(funcion, variables, punto)
        resultados.append(resultado)

    return resultados
