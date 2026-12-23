import base64
import random

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@500;700&display=swap');
h1, h2, h3, .ficha b { font-family: 'Zilla Slab', Rockwell, Georgia, serif !important; }
[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1180px; padding-top: 0; }
.portada { display: flex; align-items: center; gap: 2rem; background: #24323B; color: #E3E8EA;
           margin: 0 calc(50% - 50vw) 1.5rem; padding: 3.5rem max(1.5rem, calc(50vw - 510px)) 2.5rem; }
.portada h1 { color: #FFFFFF; font-size: 3.6rem; line-height: 1; margin: 0 0 1rem; padding: 0; }
.portada p { font-size: 1.15rem; line-height: 1.55; max-width: 34rem; margin: 0; }
.portada > div { flex: 1.2; }
.portada .lamina { flex: 1; height: 270px; background: url("data:image/svg+xml;base64,LAMINA") center / contain no-repeat; }
.ficha { background: #F5F7F7; border-top: 6px solid var(--tono); padding: 1.3rem 1.4rem; }
.ficha b { display: block; font-size: 2.1rem; line-height: 1.1; margin: .2rem 0 .6rem; }
.ficha p { margin: 0 0 .8rem; line-height: 1.5; }
.barra { height: 10px; background: #CBD4D8; margin: .3rem 0 1rem; }
.barra i { display: block; height: 100%; background: var(--tono); }
.pie { color: #4A5A64; font-size: .9rem; }
@media (min-width: 900px) {
  [data-testid="stColumn"]:has(.ficha) { position: sticky; top: 1.5rem; align-self: flex-start; }
}
@media (max-width: 800px) {
  .portada { flex-direction: column; align-items: stretch; }
  .portada > div { flex: none; }
  .portada h1 { font-size: 2.6rem; }
  .portada .lamina { flex: none; height: 190px; }
}
</style>
"""


def lamina():
    """Dibuja un corte de meteorito metálico con las figuras de Widmanstätten."""
    azar = random.Random(7)
    grises = ["#8E9BA1", "#A3AFB4", "#B7C1C5", "#CAD2D5", "#76848B"]
    bandas = []
    for angulo in (8, 68, 128) * 4:
        for _ in range(26):
            x, y = azar.uniform(-330, 330), azar.uniform(-330, 330)
            largo, ancho = azar.uniform(60, 300), azar.uniform(5, 15)
            bandas.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{largo:.0f}" height="{ancho:.0f}" '
                          f'transform="rotate({angulo})" fill="{azar.choice(grises)}" '
                          f'stroke="#E6EBEC" stroke-width="1"/>')
    borde = "M-250 -40 L-205 -125 L-95 -150 L20 -138 L120 -155 L215 -95 L255 5 L212 92 L110 118 L25 150 L-90 128 L-195 105 Z"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-265 -165 530 330">'
            f'<clipPath id="c"><path d="{borde}"/></clipPath>'
            f'<g clip-path="url(#c)"><rect x="-265" y="-165" width="530" height="330" fill="#98A5AB"/>{"".join(bandas)}</g>'
            f'<path d="{borde}" fill="none" stroke="#11181D" stroke-width="9" stroke-linejoin="round"/></svg>')


def portada(titulo, texto):
    css = CSS.replace("LAMINA", base64.b64encode(lamina().encode()).decode())
    return (f'{css}<div class="portada"><div><h1>{titulo}</h1><p>{texto}</p></div>'
            f'<div class="lamina" role="img" aria-label="Corte pulido de un meteorito metálico"></div></div>')


def ficha(nombre, certeza, descripcion, aviso, tono):
    return (f'<div class="ficha" style="--tono:{tono}"><span class="pie">Lo más probable</span>'
            f'<b>{nombre}</b><p>{descripcion}</p>'
            f'<span class="pie">Certeza {certeza:.2f}</span>'
            f'<div class="barra"><i style="width:{certeza * 100:.0f}%"></i></div><p>{aviso}</p></div>')


def ficha_vacia(titulo, texto):
    return f'<div class="ficha" style="--tono:#8E9BA1"><b>{titulo}</b><p>{texto}</p></div>'