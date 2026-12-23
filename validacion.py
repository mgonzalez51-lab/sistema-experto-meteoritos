from consulta import diagnosticar
from hechos import HECHOS, NO_SE, SI_NO

NADA = {"iman": "no", "raya": "ninguna", **{n: "no" for n, h in HECHOS.items() if h["valores"] == SI_NO}}


def piedra(densidad=None, **cambios):
    """Una piedra sin ninguna señal, salvo lo que se indique."""
    datos = {nombre: (valor, 1.0) for nombre, valor in {**NADA, **cambios}.items()}
    if densidad:
        datos["masa"], datos["volumen"] = (densidad * 100, 1.0), (100, 1.0)
    return datos


# nombre: (respuestas, conclusión esperada)
CASOS = {
    # Meteoritos ya clasificados
    "Villalbeto de la Peña (L6)": (piedra(3.42, corteza="si", motas_metal="si", iman="debil", condrulos=NO_SE), "meteorito pétreo"),
    "Cheliábinsk (LL5)": (piedra(3.29, corteza="si", motas_metal="si", iman="debil", condrulos="si"), "condrita"),
    "Allende (CV3)": (piedra(2.86, corteza="si", iman="debil", condrulos="si"), "condrita"),
    "Puerto Lápice (eucrita)": (piedra(corteza="si"), "acondrita"),
    "Sikhote-Alin (hierro)": (piedra(7.8, corteza="si", regmagliptos="si", aspecto_metalico="si", iman="fuerte"), "meteorito metálico"),
    "Campo del Cielo (hierro)": (piedra(7.8, regmagliptos=NO_SE, aspecto_metalico="si", iman="fuerte"), "meteorito metálico"),
    "Esquel (pallasita)": (piedra(4.8, olivino="si", cristales_grandes="si", colores_vivos="si", iman="fuerte"), "pallasita"),
    "PCA 91007 (eucrita con burbujas)": (piedra(corteza="si", burbujas="si", motas_metal=NO_SE), "acondrita"),
    # Rocas y materiales terrestres
    "Hematita": (piedra(4.8, raya="roja", iman="debil"), "hematita"),
    "Magnetita": (piedra(4.8, raya="negra", iman="fuerte"), "magnetita"),
    "Granito": (piedra(2.7, cristales_grandes="si"), "roca cristalina"),
    "Caliza": (piedra(2.6), "roca común"),
    "Arenisca": (piedra(2.4, capas="si"), "roca sedimentaria"),
    "Basalto con burbujas": (piedra(2.8, burbujas="si"), "roca volcánica"),
    "Basalto compacto": (piedra(3.0, iman="debil"), "roca común"),
    "Escoria": (piedra(3.3, burbujas="si", motas_metal="si", iman="debil"), "escoria"),
}


def pasar_casos():
    aciertos = 0
    for nombre, (respuestas, esperado) in CASOS.items():
        conclusiones, _, _ = diagnosticar(respuestas)
        nombres = [c for c, _ in conclusiones]
        if nombres and nombres[0] == esperado:
            estado, aciertos = "OK", aciertos + 1
        else:
            estado = "PARCIAL" if esperado in nombres else "FALLO"
        salida = ", ".join(f"{c} {fc:.2f}" for c, fc in conclusiones) or "sin conclusión"
        print(f"{estado:8}{nombre:34}{salida}")
    print(f"\nAciertos: {aciertos} de {len(CASOS)}")


def casos_extremos():
    print("\nCasos extremos")
    print("Todo sin contestar:", diagnosticar({n: (NO_SE, 1.0) for n in HECHOS})[0] or "sin conclusión")
    print("Agua (1 g/cm3):", diagnosticar(piedra(1.0))[0])
    try:
        diagnosticar({"masa": (100, 1.0), "volumen": (0, 1.0)})
    except ValueError as error:
        print("Volumen 0:", error)


def sensibilidad(nombre):
    """Cambia una respuesta cada vez y mira cuánto se mueve la conclusión."""
    respuestas, esperado = CASOS[nombre]
    base = dict(diagnosticar(respuestas)[0])[esperado]
    print(f"\nSensibilidad de {nombre}: {esperado} {base:.2f}")
    for hecho, (valor, _) in respuestas.items():
        if HECHOS[hecho]["valores"] is float:
            continue
        for otro in HECHOS[hecho]["valores"]:
            if otro == valor:
                continue
            nuevo = diagnosticar({**respuestas, hecho: (otro, 1.0)})[0]
            certeza = dict(nuevo).get(esperado, 0)
            if abs(certeza - base) > 0.005 or not nuevo or nuevo[0][0] != esperado:
                print(f"  {hecho} = {otro}: {esperado} {certeza:.2f}, gana {nuevo[0][0] if nuevo else 'nada'}")


if __name__ == "__main__":
    pasar_casos()
    casos_extremos()
    sensibilidad("Cheliábinsk (LL5)")