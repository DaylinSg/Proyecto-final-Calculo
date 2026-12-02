
import sympy as sp


def crear_curva_parametrica(x_t, y_t, z_t, parametro):
    """
    Construye una curva parametrica tridimensional.
    """
    curva = (
        sp.sympify(x_t),
        sp.sympify(y_t),
        sp.sympify(z_t)
    )

    return curva


def evaluar_curva_parametrica(curva, parametro, valor):
    """
    Evalua las coordenadas de una curva parametrica
    para un valor del parametro.
    """
    punto = tuple(
        coordenada.subs(parametro, valor)
        for coordenada in curva
    )

    return punto
