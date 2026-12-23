# Validación y ajuste

## Casos de prueba

He preparado 16 casos con la conclusión que debería salir en cada uno, 8 son meteoritos ya clasificados y 8 son rocas o materiales terrestres. Es una validación retrospectiva, porque se comprueba el sistema con piedras de las que ya se sabe lo que son.

| Caso | De dónde sale el dato |
|---|---|
| Villalbeto de la Peña | [Llorca et al., 2005](https://aquarid.physics.uwo.ca/research/infrasound/infra_pub/villalbeto.pdf): 3,42 g/cm3, corteza negra y un 2 o 3 % de metal |
| Cheliábinsk | [Kohout et al., 2013](https://meetingorganizer.copernicus.org/EPSC2013/EPSC2013-1027.pdf): 3,29 g/cm3 de media |
| Allende | [Flynn et al.](https://ntrs.nasa.gov/api/citations/20230000872/downloads/20230000872.pdf): 2,86 g/cm3 de media en 51 piedras |
| Puerto Lápice | [Universidad Estatal de Arizona](https://meteorites.asu.edu/meteorites/puerto-lapice): eucrita con la corteza muy brillante |
| Sikhote-Alin | F9: regmagliptos y algo de corteza |
| Campo del Cielo | F10: hierro con pátina y sin corteza |
| Esquel | [AMNH](https://www.amnh.org/exhibitions/permanent/meteorites/building-planets/mantle): cristales de olivino en metal |
| PCA 91007 | [NASA](https://astromaterials.jsc.nasa.gov/antmet/hed/pdf/PCA91007-final.pdf): eucrita con burbujas y corteza |
| Terrestres | criterios y densidades de F1, F2 y F3 |

Las fuentes no dan las 14 respuestas de cada piedra. Lo que falta lo he completado con lo que es normal en su tipo, por ejemplo el imán en Villalbeto porque tiene metal, y en los metálicos y la pallasita la densidad es la típica y no una medida.

## Primera pasada: 13 de 16

| Caso | Esperado | Resultado | Por qué falla |
|---|---|---|---|
| Villalbeto de la Peña | meteorito pétreo | sin conclusión | R34 pedía saber si había cóndrulos y el usuario puede no saberlo |
| Campo del Cielo | meteorito metálico | metal fabricado | R30 pedía corteza y los metálicos casi nunca la conservan |
| PCA 91007 | acondrita | roca volcánica | tiene burbujas, que es rarísimo en un meteorito |

## Ajuste de las reglas

| Regla | Cambio | Motivo |
|---|---|---|
| R34 y R35 | se quita la condición de los cóndrulos | sin ese dato no se llegaba a nada |
| R37 | nueva, con certeza 0,4 | un hierro sin corteza puede ser un meteorito |
| R38 | nueva, con certeza 0,7 | los regmagliptos son mejor pista que la corteza en los metálicos |

## Segunda pasada: 14 de 16

Villalbeto ya sale bien. En Campo del Cielo sigue ganando metal fabricado con 0,57 pero ahora aparece también meteorito metálico con 0,38, y creo que es lo correcto porque sin analizar el níquel no se pueden distinguir.

PCA 91007 lo he dejado como está. Para acertar ese caso tendría que bajar R09 y también R18 de 0,8 a menos de 0,4, entonces cualquier basalto con burbujas saldría con muy poca certeza y son mucho más normales que un meteorito así.

## Casos extremos

Sin contestar nada no da ninguna conclusión y con un volumen de 0 avisa del error. Con una densidad de 1 dice roca común y eso es un fallo del planteamiento, porque casi ninguna roca pesa como el agua y el sistema no avisa de que la medida está mal.

## Sensibilidad

He cambiado una a una las respuestas de Cheliábinsk, que da condrita con 0,81. Si no se ven las motas de metal baja a 0,64 y sigue ganando. En cambio si se dice que tiene burbujas, capas, raya o cristales grandes la condrita desaparece, es decir que una sola respuesta equivocada de ese tipo cambia el resultado. Por eso el usuario puede decir lo seguro que está de cada una.