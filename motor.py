import operator
from dataclasses import dataclass

UMBRAL = 0.2  # por debajo de esta certeza la regla no se dispara

COMPARAR = {
    "=": operator.eq,
    "<": operator.lt,
    ">=": operator.ge,
    "en": lambda valor, lista: valor in lista,
}


@dataclass
class Disparo:
    orden: int
    regla: object
    condiciones: list   # (hecho, operador, valor, certeza)
    certeza: float


def certeza_condicion(condicion, memoria):
    hecho, operador, valor = condicion
    conocidos = memoria.get(hecho, {})
    if operador == "no es":
        return 1 - conocidos.get(valor, 0)
    comparar = COMPARAR[operador]
    return max((fc for v, fc in conocidos.items() if comparar(v, valor)), default=0)


def evaluar(regla, memoria):
    # FC(X) = min(FC(A), FC(B)) * FC(R)
    condiciones = [(*c, certeza_condicion(c, memoria)) for c in regla.si]
    return condiciones, min(c[3] for c in condiciones) * regla.fc


def inferir(hechos, reglas):
    """Encadenamiento hacia delante. hechos es {nombre: (valor, certeza)}"""
    memoria = {nombre: {valor: fc} for nombre, (valor, fc) in hechos.items()}
    pendientes = list(reglas)
    traza = []

    while True:
        # Conjunto conflicto: las reglas que se pueden disparar ahora
        conflicto = []
        for regla in pendientes:
            condiciones, certeza = evaluar(regla, memoria)
            if certeza >= UMBRAL:
                conflicto.append((regla, condiciones, certeza))
        if not conflicto:
            break

        # Gana la de más prioridad, después más certeza y después más condiciones
        regla, condiciones, certeza = max(
            conflicto, key=lambda c: (c[0].prioridad, c[2], len(c[0].si)))
        pendientes.remove(regla)

        hecho, valor = regla.entonces
        valores = memoria.setdefault(hecho, {})
        valores[valor] = max(valores.get(valor, 0), certeza)
        traza.append(Disparo(len(traza) + 1, regla, condiciones, certeza))

    return memoria, traza