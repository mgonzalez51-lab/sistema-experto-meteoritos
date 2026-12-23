SI_NO = ["si", "no"]
NO_SE = "no_se"

# Seguridad del usuario en cada respuesta
CERTEZAS = {"seguro": 1.0, "bastante seguro": 0.8, "no muy seguro": 0.5}

# F1 a F8 son las fuentes de docs/conocimiento.md
HECHOS = {
    "iman": {
        "pregunta": "¿Atrae un imán de nevera?",
        "valores": ["no", "debil", "fuerte"],
        "ayuda": "Si no se pega, cuelga el imán de un hilo y acércalo. Si se mueve es debil",
        "fuentes": ["F1", "F2", "F5"]},
    "raya": {
        "pregunta": "¿Qué raya deja en cerámica sin esmaltar?",
        "valores": ["ninguna", "roja", "negra"],
        "ayuda": "Frótala con fuerza en el reverso de un azulejo",
        "fuentes": ["F1", "F2"]},
    "burbujas": {
        "pregunta": "¿Tiene muchas burbujas de gas?",
        "valores": SI_NO,
        "ayuda": "Huecos como los de una esponja. Si son pocos y muy pequeños pon no",
        "fuentes": ["F1", "F2", "F5"]},
    "corteza": {
        "pregunta": "¿Tiene una corteza fina más oscura que el interior?",
        "valores": SI_NO,
        "ayuda": "Parecida a una cáscara de huevo, de 1 o 2 mm como mucho",
        "fuentes": ["F1", "F2", "F5"]},
    "regmagliptos": {
        "pregunta": "¿Tiene hoyuelos lisos como huellas de dedo?",
        "valores": SI_NO,
        "ayuda": "Son hundimientos suaves de la superficie, no agujeros",
        "fuentes": ["F5"]},
    "aspecto_metalico": {
        "pregunta": "¿Es toda ella de metal?",
        "valores": SI_NO,
        "ayuda": "Mira una zona rota o limada",
        "fuentes": ["F4"]},
    "motas_metal": {
        "pregunta": "¿Se ven motas brillantes en el interior?",
        "valores": SI_NO,
        "ayuda": "Suelen medir menos de 1 mm, usa una lupa en una zona rota",
        "fuentes": ["F5", "F6"]},
    "condrulos": {
        "pregunta": "¿Se ven bolitas de 1 mm en el interior?",
        "valores": SI_NO,
        "ayuda": "Se llaman cóndrulos y son esferas incrustadas en la roca",
        "fuentes": ["F6"]},
    "cristales_grandes": {
        "pregunta": "¿Tiene cristales grandes?",
        "valores": SI_NO,
        "ayuda": "Por ejemplo de cuarzo o amatista",
        "fuentes": ["F1", "F5", "F6"]},
    "olivino": {
        "pregunta": "¿Tiene cristales verdes o amarillos metidos en metal?",
        "valores": SI_NO,
        "ayuda": "Es olivino, típico de los meteoritos llamados pallasitas",
        "fuentes": ["F6"]},
    "capas": {
        "pregunta": "¿Se ven capas en la roca?",
        "valores": SI_NO,
        "ayuda": "Franjas paralelas, como en la arenisca",
        "fuentes": ["F5", "F6"]},
    "colores_vivos": {
        "pregunta": "¿Tiene colores llamativos?",
        "valores": SI_NO,
        "ayuda": "Rojo, morado, verde o azul",
        "fuentes": ["F6"]},
    "masa": {
        "pregunta": "Masa en gramos",
        "valores": float,
        "ayuda": "Pésala en una báscula de cocina",
        "fuentes": ["F3"]},
    "volumen": {
        "pregunta": "Volumen en ml",
        "valores": float,
        "ayuda": "Métela en un vaso medidor con agua y mira cuánto sube",
        "fuentes": ["F3"]},
}


def validar(nombre, valor):
    if nombre not in HECHOS:
        raise ValueError(f"El hecho {nombre} no existe")
    if valor == NO_SE:
        return None
    permitidos = HECHOS[nombre]["valores"]
    if permitidos is float:
        numero = float(str(valor).replace(",", "."))
        if not 0 < numero < 1_000_000:
            raise ValueError(f"{nombre} tiene que ser mayor que 0")
        return numero
    if valor not in permitidos:
        raise ValueError(f"{nombre} solo admite {permitidos}")
    return valor


if __name__ == "__main__":
    print(len(HECHOS), "hechos")
    print(validar("iman", "debil"), validar("masa", "170,5"), validar("raya", NO_SE))