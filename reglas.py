from collections import Counter
from dataclasses import dataclass

from hechos import HECHOS

FACTUAL, HEURISTICA = "factual", "heurística"
# Se ejecutan de mayor a menor prioridad
INTERPRETAR, ORIGEN, CONCLUIR = 3, 2, 1


@dataclass(frozen=True)
class Regla:
    id: str
    si: tuple          # condiciones (hecho, operador, valor)
    entonces: tuple    # (hecho, valor)
    fc: float          # certeza de la regla
    tipo: str
    prioridad: int
    fuentes: str
    porque: str


ATRAE = ("iman", "en", ("debil", "fuerte"))
NO_TERRESTRE = ("origen", "no es", "terrestre")

REGLAS = [
    # Interpretar los datos
    Regla("R01", (("densidad", "<", 3),), ("nivel", "baja"), 1.0, FACTUAL, INTERPRETAR, "F3",
          "por debajo de 3 g/cm3 es una densidad baja"),
    Regla("R02", (("densidad", ">=", 3), ("densidad", "<", 4)), ("nivel", "media"), 1.0, FACTUAL, INTERPRETAR, "F3",
          "entre 3 y 4 g/cm3 están la mayoría de los meteoritos pétreos"),
    Regla("R03", (("densidad", ">=", 4), ("densidad", "<", 7)), ("nivel", "alta"), 1.0, FACTUAL, INTERPRETAR, "F3, F7",
          "entre 4 y 7 g/cm3 hay óxidos de hierro y meteoritos con mucho metal"),
    Regla("R04", (("densidad", ">=", 7),), ("nivel", "metalica"), 1.0, FACTUAL, INTERPRETAR, "F3, F6",
          "desde 7 g/cm3 es densidad de metal"),
    Regla("R05", (("motas_metal", "=", "si"), ATRAE), ("metal", "motas"), 0.9, FACTUAL, INTERPRETAR, "F4, F5",
          "si las motas brillan y atrae el imán son de metal"),
    Regla("R06", (("aspecto_metalico", "=", "si"), ("iman", "=", "fuerte")), ("metal", "macizo"), 0.95, FACTUAL, INTERPRETAR, "F4",
          "una pieza de hierro atrae mucho el imán"),
    Regla("R07", (("corteza", "=", "si"),), ("exterior", "fundido"), 0.8, HEURISTICA, INTERPRETAR, "F1, F2, F5, F6",
          "la corteza oscura y fina se forma al cruzar la atmósfera"),
    Regla("R08", (("corteza", "=", "si"), ("regmagliptos", "=", "si")), ("exterior", "fundido"), 0.95, HEURISTICA, INTERPRETAR, "F5",
          "corteza y regmagliptos juntos son una señal más fuerte"),

    # Decidir si el origen es terrestre
    Regla("R09", (("burbujas", "=", "si"),), ("origen", "terrestre"), 0.95, FACTUAL, ORIGEN, "F1, F2, F5, F6",
          "los meteoritos no tienen muchas burbujas de gas"),
    Regla("R10", (("capas", "=", "si"),), ("origen", "terrestre"), 0.95, FACTUAL, ORIGEN, "F5, F6",
          "los meteoritos no tienen capas"),
    Regla("R11", (("cristales_grandes", "=", "si"), ("olivino", "=", "no")), ("origen", "terrestre"), 0.95, FACTUAL, ORIGEN, "F1, F5, F6",
          "el cuarzo a la vista no aparece en meteoritos"),
    Regla("R12", (("colores_vivos", "=", "si"), ("olivino", "=", "no")), ("origen", "terrestre"), 0.8, HEURISTICA, ORIGEN, "F6",
          "salvo las pallasitas, los meteoritos no tienen colores llamativos"),
    Regla("R13", (("raya", "en", ("roja", "negra")),), ("origen", "terrestre"), 0.85, HEURISTICA, ORIGEN, "F1, F2",
          "un meteorito que no esté muy alterado no deja raya"),
    Regla("R14", (("motas_metal", "=", "si"), ("iman", "=", "no")), ("origen", "terrestre"), 0.85, HEURISTICA, ORIGEN, "F4, F5",
          "si brilla y no atrae el imán, lo que brilla no es metal"),
    Regla("R15", (("aspecto_metalico", "=", "si"), ("iman", "=", "no")), ("origen", "terrestre"), 0.95, FACTUAL, ORIGEN, "F4, F5",
          "el metal de los meteoritos siempre atrae el imán"),
    Regla("R16", (("nivel", "=", "alta"), ("aspecto_metalico", "=", "no"), ("motas_metal", "=", "no"), ("olivino", "=", "no")),
          ("origen", "terrestre"), 0.85, FACTUAL, ORIGEN, "F3",
          "por encima de 4 g/cm3 y sin metal no es un meteorito"),
    Regla("R17", (("nivel", "=", "baja"),), ("origen", "terrestre"), 0.6, HEURISTICA, ORIGEN, "F3, F5",
          "los meteoritos de menos de 3 g/cm3 son raros, pero los hay"),

    # Conclusiones terrestres o artificiales
    Regla("R18", (("burbujas", "=", "si"), ("iman", "=", "no")), ("conclusion", "roca volcánica"), 0.8, HEURISTICA, CONCLUIR, "F1, F2",
          "las burbujas son del gas del magma"),
    Regla("R19", (("burbujas", "=", "si"), ATRAE), ("conclusion", "escoria"), 0.7, HEURISTICA, CONCLUIR, "F1, F5",
          "la escoria de fundición suele tener burbujas y atraer el imán"),
    Regla("R20", (("raya", "=", "roja"),), ("conclusion", "hematita"), 0.85, FACTUAL, CONCLUIR, "F1, F2, F7",
          "la hematita deja raya roja"),
    Regla("R21", (("raya", "=", "negra"), ("iman", "=", "fuerte")), ("conclusion", "magnetita"), 0.9, FACTUAL, CONCLUIR, "F1, F2, F7",
          "la magnetita deja raya negra y atrae mucho el imán"),
    Regla("R22", (("raya", "=", "negra"), ("iman", "en", ("no", "debil"))), ("conclusion", "roca común"), 0.5, HEURISTICA, CONCLUIR, "F2",
          "deja raya negra pero atrae poco el imán para ser magnetita"),
    Regla("R23", (("capas", "=", "si"),), ("conclusion", "roca sedimentaria"), 0.85, HEURISTICA, CONCLUIR, "F6",
          "las capas son propias de las rocas sedimentarias"),
    Regla("R24", (("cristales_grandes", "=", "si"), ("olivino", "=", "no")), ("conclusion", "roca cristalina"), 0.85, HEURISTICA, CONCLUIR, "F1, F6",
          "el cuarzo es muy común en la corteza terrestre"),
    Regla("R25", (("nivel", "=", "baja"), ("iman", "=", "no"), ("corteza", "=", "no"), ("burbujas", "=", "no"),
                  ("capas", "=", "no"), ("cristales_grandes", "=", "no")), ("conclusion", "roca común"), 0.8, HEURISTICA, CONCLUIR, "F3, F5",
          "pesa poco y no tiene ninguna señal de meteorito"),
    Regla("R26", (("nivel", "=", "media"), ("iman", "=", "no"), ("corteza", "=", "no"), ("burbujas", "=", "no")),
          ("conclusion", "roca común"), 0.7, HEURISTICA, CONCLUIR, "F5",
          "sin corteza y sin atraer el imán lo más probable es que no sea meteorito"),
    Regla("R27", (("nivel", "en", ("baja", "media")), ATRAE, ("corteza", "=", "no"), ("motas_metal", "=", "no"), ("burbujas", "=", "no")),
          ("conclusion", "roca común"), 0.7, FACTUAL, CONCLUIR, "F5",
          "atrae el imán pero no se ve metal, así que será magnetita dentro de una roca"),
    Regla("R28", (("nivel", "=", "alta"), ("raya", "=", "ninguna"), ("aspecto_metalico", "=", "no"), ("motas_metal", "=", "no"), ("olivino", "=", "no")),
          ("conclusion", "roca común"), 0.5, HEURISTICA, CONCLUIR, "F3",
          "las rocas terrestres tan densas suelen ser menas de metales"),
    Regla("R29", (("metal", "=", "macizo"), ("corteza", "=", "no")), ("conclusion", "metal fabricado"), 0.6, HEURISTICA, CONCLUIR, "F4, F5",
          "sin corteza lo normal es que sea una pieza, aunque hay que analizar el níquel"),

    # Conclusiones de meteorito
    Regla("R30", (("metal", "=", "macizo"), ("nivel", "=", "metalica"), ("exterior", "=", "fundido"), NO_TERRESTRE),
          ("conclusion", "meteorito metálico"), 0.85, HEURISTICA, CONCLUIR, "F3, F4, F6",
          "es de metal, tiene su densidad y el exterior fundido"),
    Regla("R31", (("olivino", "=", "si"), ATRAE, ("nivel", "=", "alta"), NO_TERRESTRE),
          ("conclusion", "pallasita"), 0.85, FACTUAL, CONCLUIR, "F6, F7",
          "solo las pallasitas tienen olivino metido en metal"),
    Regla("R32", (("condrulos", "=", "si"), ("metal", "=", "motas"), ("nivel", "=", "media"), NO_TERRESTRE),
          ("conclusion", "condrita"), 0.9, FACTUAL, CONCLUIR, "F3, F6",
          "cóndrulos, motas de metal y densidad media es lo típico de una condrita"),
    Regla("R33", (("condrulos", "=", "si"), ("exterior", "=", "fundido"), ATRAE, NO_TERRESTRE),
          ("conclusion", "condrita"), 0.8, HEURISTICA, CONCLUIR, "F5, F6",
          "tiene cóndrulos y corteza aunque no se vea el metal"),
    Regla("R34", (("exterior", "=", "fundido"), ("metal", "=", "motas"), NO_TERRESTRE),
          ("conclusion", "meteorito pétreo"), 0.7, HEURISTICA, CONCLUIR, "F5, F6",
          "tiene corteza y motas de metal, que es lo que se ve en los meteoritos de roca"),
    Regla("R35", (("metal", "=", "motas"), ("corteza", "=", "no"), ("nivel", "=", "media"), NO_TERRESTRE),
          ("conclusion", "meteorito pétreo"), 0.4, HEURISTICA, CONCLUIR, "F5",
          "los que llevan miles de años en el desierto pueden haber perdido la corteza"),
    Regla("R36", (("exterior", "=", "fundido"), ("iman", "=", "no"), ("motas_metal", "=", "no"), ("condrulos", "=", "no"), NO_TERRESTRE),
          ("conclusion", "acondrita"), 0.5, HEURISTICA, CONCLUIR, "F5, F8",
          "la mayoría de las acondritas casi no tienen hierro"),
    Regla("R37", (("metal", "=", "macizo"), ("nivel", "=", "metalica"), NO_TERRESTRE),
          ("conclusion", "meteorito metálico"), 0.4, HEURISTICA, CONCLUIR, "F9, F10",
          "los metálicos casi nunca conservan la corteza, así que no se puede descartar"),
    Regla("R38", (("metal", "=", "macizo"), ("nivel", "=", "metalica"), ("regmagliptos", "=", "si"), NO_TERRESTRE),
          ("conclusion", "meteorito metálico"), 0.7, HEURISTICA, CONCLUIR, "F9",
          "los regmagliptos aguantan aunque se haya perdido la corteza"),      
]

CONCLUSIONES = sorted({r.entonces[1] for r in REGLAS if r.entonces[0] == "conclusion"})


def revisar():
    errores = []
    deducidos = {r.entonces for r in REGLAS}
    nombres = {hecho for hecho, _ in deducidos}
    if len({r.id for r in REGLAS}) != len(REGLAS):
        errores.append("hay ids repetidos")
    if len({(r.si, r.entonces) for r in REGLAS}) != len(REGLAS):
        errores.append("hay reglas duplicadas")
    for r in REGLAS:
        for hecho, operador, valor in r.si:
            valores = valor if operador == "en" else (valor,)
            if hecho == "densidad":
                continue
            if hecho in HECHOS:
                malos = [v for v in valores if v not in HECHOS[hecho]["valores"]]
            elif hecho in nombres:
                malos = [v for v in valores if (hecho, v) not in deducidos]
            else:
                malos = [hecho]
            if malos:
                errores.append(f"{r.id}: {malos} no existe")
    return errores


if __name__ == "__main__":
    print(len(REGLAS), "reglas", dict(Counter(r.tipo for r in REGLAS)))
    print(len(CONCLUSIONES), "conclusiones:", ", ".join(CONCLUSIONES))
    print("Errores:", revisar() or "ninguno")