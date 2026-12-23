import streamlit as st

import estilo
from consulta import diagnosticar
from explicacion import explicar, hechos_relevantes, reglas_usadas, texto_condicion
from hechos import CERTEZAS, HECHOS, NO_SE, SI_NO

ETIQUETAS = {NO_SE: "No lo sé", "si": "Sí", "no": "No", "debil": "Débil", "fuerte": "Fuerte",
             "ninguna": "Ninguna", "roja": "Roja", "negra": "Negra"}

BLOQUES = {
    "Por fuera": ["corteza", "regmagliptos", "burbujas", "capas", "colores_vivos"],
    "Por dentro": ["aspecto_metalico", "motas_metal", "condrulos", "cristales_grandes", "olivino"],
    "Pruebas en casa": ["iman", "raya"],
}

METEORITOS = {"condrita", "meteorito metálico", "meteorito pétreo", "pallasita", "acondrita"}
VERDE, OCRE, GRIS = "#5E6B14", "#9A6B12", "#5B6B75"

DESCRIPCIONES = {
    "condrita": "El tipo de meteorito más común. Lleva cóndrulos, unas esferas de 1 mm, y motas de metal.",
    "meteorito metálico": "Está hecho de hierro y níquel, por eso pesa tanto.",
    "meteorito pétreo": "Tiene señales de meteorito de roca, pero falta saber de qué tipo es.",
    "pallasita": "Cristales de olivino metidos en metal.",
    "acondrita": "Un meteorito de roca sin cóndrulos y casi sin hierro.",
    "hematita": "Un óxido de hierro que deja raya roja.",
    "magnetita": "Un óxido de hierro que deja raya negra y atrae mucho el imán.",
    "escoria": "Un resto de fundición, con burbujas y algo de hierro.",
    "roca volcánica": "Las burbujas son del gas que llevaba el magma.",
    "roca sedimentaria": "Las capas se forman al ir acumulándose sedimentos.",
    "roca cristalina": "Una roca con cristales a la vista, como el granito.",
    "roca común": "No tiene ninguna señal clara de haber venido de fuera.",
    "metal fabricado": "Parece una pieza de hierro hecha por personas.",
}

BASE = {"iman": "no", "raya": "ninguna",
        **{n: "no" for n, h in HECHOS.items() if h["valores"] == SI_NO}}
EJEMPLOS = {
    "Condrita": {"iman": "debil", "corteza": "si", "motas_metal": "si", "condrulos": "si", "masa": 170.0, "volumen": 50.0},
    "Magnetita": {"iman": "fuerte", "raya": "negra", "masa": 250.0, "volumen": 50.0},
    "Escoria": {"iman": "debil", "burbujas": "si", "masa": 165.0, "volumen": 50.0},
    "Granito": {"cristales_grandes": "si", "masa": 135.0, "volumen": 50.0},
}


def cargar(valores):
    for nombre in HECHOS:
        st.session_state[nombre] = valores.get(nombre, 0.0 if nombre in ("masa", "volumen") else NO_SE)
        st.session_state["fc_" + nombre] = "seguro"


def pregunta(nombre):
    hecho = HECHOS[nombre]
    izquierda, derecha = st.columns([5, 2], vertical_alignment="bottom")
    valor = izquierda.radio(hecho["pregunta"], [NO_SE, *hecho["valores"]], key=nombre, horizontal=True,
                            format_func=ETIQUETAS.get, help=hecho["ayuda"])
    if valor == NO_SE:
        return valor, 1.0
    seguridad = derecha.selectbox("¿Cómo de seguro estás?", CERTEZAS, key="fc_" + nombre)
    return valor, CERTEZAS[seguridad]


def medida(columna, nombre):
    hecho = HECHOS[nombre]
    valor = columna.number_input(hecho["pregunta"], min_value=0.0, step=1.0, key=nombre, help=hecho["ayuda"])
    return (valor if valor > 0 else NO_SE), 1.0


def grafo(disparos, memoria):
    """Dibuja cómo se encadenan las reglas hasta la conclusión."""
    lineas = ["digraph {", "rankdir=LR", 'bgcolor="transparent"',
              'node [fontname="sans-serif" fontsize=11 style=filled fillcolor="#F5F7F7" color="#5B6B75"]']
    for d in disparos:
        lineas.append(f'{d.regla.id} [shape=circle fillcolor="#24323B" fontcolor=white]')
        for c in d.condiciones:
            nombre = texto_condicion(c, memoria).rsplit(" (", 1)[0]
            if c[1] == "no es":
                if c[3] == 1:
                    continue  # no hay ninguna señal en contra
                nombre = f"{c[0]} = {c[2]}"
                lineas.append(f'"{nombre}" -> {d.regla.id} [style=dashed color="#B3261E"]')
            else:
                lineas.append(f'"{nombre}" -> {d.regla.id}')
        hecho, valor = d.regla.entonces
        lineas.append(f'{d.regla.id} -> "{hecho} = {valor}"')
    return "\n".join(lineas + ["}"])


def mostrar_ficha(conclusiones, hay_respuestas):
    if not hay_respuestas:
        st.html(estilo.ficha_vacia("Sin analizar", "El resultado aparece aquí según vas contestando."))
        return
    if not conclusiones:
        st.html(estilo.ficha_vacia("Faltan datos", "Con lo que has contestado no se llega a ninguna conclusión. "
                                   "Prueba con el imán, la raya o la densidad."))
        return
    nombre, certeza = conclusiones[0]
    if nombre in METEORITOS:
        tono, aviso = VERDE, "Puede ser un meteorito, pero lo tiene que confirmar un laboratorio."
    elif nombre == "metal fabricado":
        tono, aviso = OCRE, "Solo un análisis del níquel puede descartar que sea un meteorito."
    else:
        tono, aviso = GRIS, "No parece un meteorito."
    st.html(estilo.ficha(nombre.capitalize(), certeza, DESCRIPCIONES[nombre], aviso, tono))
    if len(conclusiones) > 1:
        st.write("También es posible: " + ", ".join(f"{c} ({fc:.2f})" for c, fc in conclusiones[1:]))


def mostrar_explicacion(conclusiones, memoria, traza):
    st.header("Por qué")
    elegida = conclusiones[0][0]
    if len(conclusiones) > 1:
        elegida = st.selectbox("Conclusión que quieres entender", [c for c, _ in conclusiones])
    disparos = reglas_usadas(("conclusion", elegida), traza)
    tab_grafo, tab_reglas, tab_hechos, tab_texto = st.tabs(
        ["Encadenamiento", "Reglas activadas", "Hechos relevantes", "Traza en texto"])
    with tab_grafo:
        st.graphviz_chart(grafo(disparos, memoria))
        st.caption("Los círculos son reglas. La flecha roja es una señal en contra que resta certeza.")
    with tab_reglas:
        for d in disparos:
            hecho, valor = d.regla.entonces
            with st.expander(f"{d.regla.id}: {hecho} = {valor} ({d.certeza:.2f})"):
                st.write("**SI** " + " **Y** ".join(texto_condicion(c, memoria) for c in d.condiciones))
                st.write(f"**Porque** {d.regla.porque}")
                st.caption(f"Regla {d.regla.tipo} con certeza {d.regla.fc}. Fuentes: {d.regla.fuentes}")
    with tab_hechos:
        st.table([{"Pregunta": HECHOS[n]["pregunta"], "Respuesta": ETIQUETAS.get(v, str(v)), "Certeza": f"{fc:.2f}"}
                  for n, v, fc in hechos_relevantes(disparos, memoria)])
    with tab_texto:
        st.code(explicar(elegida, memoria, traza), language=None)


st.set_page_config(page_title="¿Es un meteorito?", page_icon="☄️", layout="wide")
st.html(estilo.portada("¿Es un meteorito?",
                       "Con un imán, un azulejo, una báscula y un vaso medidor puedes saber si la piedra "
                       "que has encontrado tiene posibilidades o si es de aquí."))

st.write("Prueba con una piedra de ejemplo o contesta sobre la tuya.")
columnas = st.columns(5)
for columna, (nombre, valores) in zip(columnas, EJEMPLOS.items()):
    columna.button(nombre, on_click=cargar, args=({**BASE, **valores},), width="stretch")
columnas[4].button("Empezar de cero", on_click=cargar, args=({},), width="stretch", type="tertiary")

respuestas = {}
col_preguntas, col_resultado = st.columns([5, 3], gap="large")
with col_preguntas:
    for titulo, nombres in BLOQUES.items():
        st.header(titulo)
        for nombre in nombres:
            respuestas[nombre] = pregunta(nombre)
    st.header("Densidad")
    col_masa, col_volumen = st.columns(2)
    respuestas["masa"] = medida(col_masa, "masa")
    respuestas["volumen"] = medida(col_volumen, "volumen")

conclusiones, memoria, traza = diagnosticar(respuestas)
with col_resultado:
    mostrar_ficha(conclusiones, any(valor != NO_SE for valor, _ in respuestas.values()))
if conclusiones:
    mostrar_explicacion(conclusiones, memoria, traza)