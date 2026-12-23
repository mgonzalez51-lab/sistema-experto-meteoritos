from hechos import validar
from motor import inferir
from reglas import REGLAS


def preparar(respuestas):
    """Valida las respuestas {hecho: (valor, certeza)} y calcula la densidad."""
    hechos = {}
    for nombre, (valor, certeza) in respuestas.items():
        limpio = validar(nombre, valor)
        if limpio is not None:
            hechos[nombre] = (limpio, certeza)
    if "masa" in hechos and "volumen" in hechos:
        masa, fc_masa = hechos["masa"]
        volumen, fc_volumen = hechos["volumen"]
        hechos["densidad"] = (masa / volumen, min(fc_masa, fc_volumen))
    return hechos


def diagnosticar(respuestas):
    memoria, traza = inferir(preparar(respuestas), REGLAS)
    conclusiones = sorted(memoria.get("conclusion", {}).items(), key=lambda c: -c[1])
    return conclusiones, memoria, traza


if __name__ == "__main__":
    condrita = {
        "iman": ("debil", 0.8), "raya": ("ninguna", 1), "burbujas": ("no", 1),
        "corteza": ("si", 1), "motas_metal": ("si", 1), "condrulos": ("si", 1),
        "masa": (170, 1), "volumen": (50, 1)}
    conclusiones, memoria, traza = diagnosticar(condrita)
    for d in traza:
        hecho, valor = d.regla.entonces
        print(f"{d.orden}. {d.regla.id}: {hecho} = {valor} ({d.certeza:.2f})")
    print("Resultado:", [(c, round(fc, 2)) for c, fc in conclusiones])