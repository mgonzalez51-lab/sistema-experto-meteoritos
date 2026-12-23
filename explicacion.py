from hechos import HECHOS

SIGNOS = {"=": "=", "<": "<", ">=": ">=", "en": "=", "no es": "no es"}


def texto_condicion(condicion, memoria):
    hecho, operador, valor, certeza = condicion
    if operador == "en":
        # Se enseña el valor que tiene el hecho y no la lista entera
        valor = next(v for v in memoria[hecho] if v in valor)
    return f"{hecho} {SIGNOS[operador]} {valor} ({certeza:.2f})"


def reglas_usadas(objetivo, traza):
    """Va de la conclusión hacia atrás y devuelve las reglas que han llevado a ella."""
    usadas = {}
    pendientes = [objetivo]
    while pendientes:
        hecho, valor = pendientes.pop()
        for disparo in traza:
            if disparo.regla.entonces != (hecho, valor) or disparo.orden in usadas:
                continue
            usadas[disparo.orden] = disparo
            for h, operador, v, _ in disparo.condiciones:
                valores = v if operador == "en" else (v,)
                pendientes.extend((h, x) for x in valores)
    return [usadas[orden] for orden in sorted(usadas)]


def hechos_relevantes(disparos, memoria):
    """Las respuestas del usuario que se han usado en esas reglas."""
    nombres = []
    for disparo in disparos:
        for hecho, *_ in disparo.condiciones:
            for nombre in (["masa", "volumen"] if hecho == "densidad" else [hecho]):
                if nombre in HECHOS and nombre not in nombres:
                    nombres.append(nombre)
    return [(n, *next(iter(memoria[n].items()))) for n in nombres]


def explicar(conclusion, memoria, traza):
    certeza = memoria["conclusion"][conclusion]
    disparos = reglas_usadas(("conclusion", conclusion), traza)
    lineas = [f"Conclusión: {conclusion} (certeza {certeza:.2f})", "", "Hechos relevantes:"]
    for nombre, valor, fc in hechos_relevantes(disparos, memoria):
        lineas.append(f"- {nombre} = {valor} ({fc:.2f})")
    lineas += ["", "Reglas activadas:"]
    for d in disparos:
        hecho, valor = d.regla.entonces
        condiciones = " Y ".join(texto_condicion(c, memoria) for c in d.condiciones)
        lineas += [f"{d.regla.id} ({d.regla.tipo}, {d.regla.fuentes})",
                   f"  SI {condiciones}",
                   f"  ENTONCES {hecho} = {valor} ({d.certeza:.2f})",
                   f"  Porque {d.regla.porque}"]
    return "\n".join(lineas)


if __name__ == "__main__":
    from consulta import diagnosticar

    piedra = {
        "iman": ("debil", 0.8), "raya": ("ninguna", 1), "burbujas": ("si", 0.5),
        "corteza": ("si", 1), "motas_metal": ("si", 1), "condrulos": ("si", 1),
        "masa": (170, 1), "volumen": (50, 1)}
    conclusiones, memoria, traza = diagnosticar(piedra)
    for conclusion, _ in conclusiones:
        print(explicar(conclusion, memoria, traza), end="\n\n")