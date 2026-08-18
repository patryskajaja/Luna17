# Luna17 · Manifiesto de producción del mazo

Este manifiesto es la fuente operativa del mazo original. Se ha creado sin acceso a los activos existentes ni a la aplicación web fuente; por tanto, los estados de disponibilidad deben cotejarse antes de generar o integrar archivos. No contiene textos públicos de interpretación ni nombres de autores. Cada ilustración será original, sin reproducir composiciones, anatomías ni elementos distintivos de barajas históricas.

## Regla de producción

Toda carta final tendrá formato vertical **2:3**, marco ornamental propio, soporte de papel envejecido, tinta dibujada a mano, textura de grabado y una paleta coherente de morado, dorado, negro, blanco marfil, rojo apagado y azul profundo. Se generará sin texto, letras, números, logotipos ni marca. Tras la aprobación visual se aplicará de forma determinista la marca **Luna17** en la esquina inferior derecha de la versión derecha. La versión invertida se obtendrá al rotar la carta final completa; la interfaz deberá indicar accesiblemente su orientación.

Antes de extender una serie se genera un único piloto. La primera carta piloto propuesta es **El Sol**, porque es una de las cartas señaladas como pendiente y permite validar marco, pareja de figuras, luz, paleta y legibilidad sin depender de referencias privadas.

## Convención de activos

Hasta disponer del repositorio web fuente, esta nomenclatura es provisional y no modifica rutas de producción. Los originales aprobados se conservarán en `luna17-assets/deck/{grupo}/{orden}-{slug}.webp`; las versiones personalizadas se ubicarán en `luna17-assets/deck/personalizadas/{personaje}/{orden}-{slug}.webp`; y los archivos finales con marca emplearán el sufijo `-luna17`.

| Campo | Norma |
| --- | --- |
| Identificador | Minúsculas, guiones, sin caracteres especiales. |
| Formato de trabajo | PNG o WEBP sin marca; mantener el original maestro. |
| Formato de distribución | WEBP optimizado con marca determinista. |
| Metadatos mínimos | Carta, grupo, palo si corresponde, estado, autoría original, hash, fecha, ruta y revisión visual. |
| Estado permitido | `pendiente`, `piloto`, `validada`, `marcada`, `integrada`, `bloqueada`. |
| Causa de bloqueo | Debe registrarse cuando falte referencia, fuente, permiso o validación. |

## Inventario de Arcanos Mayores

Los 22 mayores deben existir una sola vez como carta normal. El estado actual del material no puede verificarse desde el repositorio móvil; solo consta que se declararon 15 ya generadas y 7 pendientes. Ningún mayor se marcará como existente hasta recibir su archivo y metadato.

| Orden | Carta | Archivo provisional | Escena original y códigos visuales | Estado verificable |
| ---: | --- | --- | --- | --- |
| 00 | El Loco | `00-el-loco` | Viajera de perfil hacia la izquierda, capa morada al viento, pequeño bulto dorado, umbral de piedra abierto detrás y un perro claro que roza el borde de su manto; senda ascendente y cielo azul profundo. | Pendiente de cotejo; citado como posible faltante. |
| 01 | El Mago | `01-el-mago` | Artesana de pie tras una mesa irregular con cuatro herramientas propias, mano derecha elevada y mano izquierda hacia la tierra; dos semillas visibles y cortina oscura de fondo. | Pendiente de cotejo. |
| 02 | La Papisa | `02-la-papisa` | Figura serena sentada entre dos pilares desiguales, libro cerrado sobre el regazo, velo marfil y una luna creciente parcialmente oculta; mirada frontal. | Pendiente de cotejo. |
| 03 | La Emperatriz | `03-la-emperatriz` | Gobernante con corona floral, sentada de tres cuartos, cetro de tallo vivo y escudo abstracto con ave geométrica; jardín estructurado y río al fondo. | Pendiente de cotejo. |
| 04 | El Emperador | `04-el-emperador` | Protector sentado en diagonal sobre roca tallada, botas rojas, bastón angular y pequeño mapa doblado; montañas bajas y horizonte dorado. | Pendiente de cotejo. |
| 05 | El Papa | `05-el-papa` | Guía de pie ante un arco abierto, ambas manos en gesto de diálogo y dos aprendices vistos de espaldas; llaves no simétricas en el suelo. | Pendiente de cotejo. |
| 06 | El Enamorado | `06-el-enamorado` | Persona central ante dos caminos de colores, una figura ofrece una flor y otra un espejo; pájaro dorado vuela sobre una cuerda tensada. | Pendiente de cotejo. |
| 07 | El Carro | `07-el-carro` | Conductora en carro ligero con dos animales de pelaje contrastado mirando direcciones distintas; ruedas con radios asimétricos y estandarte azul. | Pendiente de cotejo. |
| 08 | La Justicia | `08-la-justicia` | Figura sentada frontalmente, balanza de dos recipientes con agua y espada vertical sin ornamento; baldosas alternas y ventana de luz lateral. | Pendiente de cotejo. |
| 09 | El Ermitaño | `09-el-ermitaño` | Caminante de perfil derecho con farol cubierto que ilumina tres piedras; bastón curvado, abrigo negro y sendero que se pierde en la noche violeta. | Pendiente de cotejo. |
| 10 | La Rueda de Fortuna | `10-la-rueda-de-fortuna` | Rueda de madera suspendida sobre agua, tres criaturas originales trabajan en torno a ella, una asciende y otra desciende; nubes en espiral. | Pendiente de cotejo. |
| 11 | La Fuerza | `11-la-fuerza` | Persona de vestido marfil calma a una criatura felina fantástica mediante contacto suave en el hocico; fondo rojo apagado y hierbas altas. | Pendiente de cotejo. |
| 12 | El Colgado | `12-el-colgado` | Figura suspendida por una sola pierna de un arco vegetal, brazos formando un rombo detrás del cuerpo, monedas caídas y cielo azul bajo. | Pendiente de cotejo. |
| 13 | Arcano sin nombre | `13-arcano-sin-nombre` | Jardinera esquelética estilizada poda tallos secos con herramienta dorada; de la tierra emergen tres brotes, puerta entreabierta y luna negra. | Pendiente de cotejo. |
| 14 | La Templanza | `14-la-templanza` | Alquimista vierte agua entre dos vasijas de colores opuestos sin derrame; un pie toca tierra y otro una corriente; alas de tela, no plumaje. | Pendiente de cotejo. |
| 15 | El Diablo | `15-el-diablo` | Ser híbrido sobre un pedestal bajo, mano abierta hacia arriba y mano abajo sosteniendo una campana, dos siluetas liberan cuerdas de colores. | Pendiente de cotejo. |
| 16 | La Casa Dios | `16-la-casa-dios` | Torre inclinada de tejas oscuras abierta por un destello oblicuo; dos figuras caen hacia jardines opuestos, chispas doradas y nubes violáceas. | Pendiente de cotejo. |
| 17 | La Estrella | `17-la-estrella` | Figura arrodillada vierte agua en tierra y estanque, siete estrellas geométricas rodean una estrella central; árbol negro con pájaro azul. | Pendiente de cotejo. |
| 18 | La Luna | `18-la-luna` | Luna doble sobre dos torres desiguales, sendero azul entre estanques y criatura acuática ascendente; dos animales no idénticos la contemplan. | Pendiente de cotejo. |
| 19 | El Sol | `19-el-sol` | Dos figuras jóvenes colaboran bajo un gran disco solar de rayos alternos, muro bajo amarillo, girasoles irregulares y sombra violeta compartida. | Piloto prioritario; citado como faltante. |
| 20 | El Juicio | `20-el-juicio` | Mensajera alada toca una trompeta sin texto sobre un valle; tres figuras se alzan desde círculos de agua, brazos en direcciones distintas y nubes abiertas. | Pendiente prioritario; citado como faltante. |
| 21 | El Mundo | `21-el-mundo` | Figura danzante en una corona vegetal ovalada, cuatro guardianes abstractos en esquinas distintas y cinta morada describiendo un giro continuo. | Pendiente prioritario; citado como faltante. |

## Inventario de Arcanos Menores

Los 56 menores se producirán como cuatro series de catorce cartas. Las cartas numéricas deben mostrar el palo mediante composición, ritmo, dirección y color; las figuras deben presentar individuos originales y no copiar vestuario, postura o jerarquías de barajas preexistentes.

| Palo | Orden | Carta | Archivo provisional | Escena o estructura original |
| --- | ---: | --- | --- | --- |
| Bastos | 01 | As de Bastos | `bastos/01-as` | Un basto central vivo emerge de una roca con cinco hojas en direcciones distintas. |
| Bastos | 02 | Dos de Bastos | `bastos/02-dos` | Dos bastos cruzan un mapa plegado, uno apunta al horizonte dorado y otro al suelo oscuro. |
| Bastos | 03 | Tres de Bastos | `bastos/03-tres` | Tres bastos forman un mirador frente a una costa azul con velas lejanas. |
| Bastos | 04 | Cuatro de Bastos | `bastos/04-cuatro` | Cuatro bastos delimitan un patio de celebración con cintas, sombras y un banco vacío. |
| Bastos | 05 | Cinco de Bastos | `bastos/05-cinco` | Cinco bastos se entrecruzan sobre tierra roja sin tocarse, creando tensión y espacio central. |
| Bastos | 06 | Seis de Bastos | `bastos/06-seis` | Seis bastos ascienden en abanico desde una colina, corona vegetal sostenida por el viento. |
| Bastos | 07 | Siete de Bastos | `bastos/07-siete` | Siete bastos forman una barrera escalonada ante una figura que avanza en pendiente. |
| Bastos | 08 | Ocho de Bastos | `bastos/08-ocho` | Ocho bastos vuelan como meteoros diagonales sobre un río dividido en dos corrientes. |
| Bastos | 09 | Nueve de Bastos | `bastos/09-nueve` | Nueve bastos crean un semicírculo protector alrededor de una lámpara intacta. |
| Bastos | 10 | Diez de Bastos | `bastos/10-diez` | Diez bastos forman una carga que oculta parcialmente el rostro de una caminante. |
| Bastos | 11 | Sota de Bastos | `bastos/11-sota` | Mensajera joven observa un basto florecido y sostiene una pequeña bolsa de semillas. |
| Bastos | 12 | Caballero de Bastos | `bastos/12-caballero` | Jinete sin armadura avanza en montura clara con basto vertical y capa naranja contenida. |
| Bastos | 13 | Reina de Bastos | `bastos/13-reina` | Reina sentada junto a un hogar apagado, basto coronado por hojas y mirada lateral firme. |
| Bastos | 14 | Rey de Bastos | `bastos/14-rey` | Rey de pie ante un portal solar, basto transversal y botas sobre mosaico de llamas. |
| Copas | 01 | As de Copas | `copas/01-as` | Copa central rebosa agua azul hacia cuatro canales que riegan flores discretas. |
| Copas | 02 | Dos de Copas | `copas/02-dos` | Dos copas enfrentadas intercambian una hebra de agua luminosa sobre fondo marfil. |
| Copas | 03 | Tres de Copas | `copas/03-tres` | Tres copas suspendidas sobre una mesa circular con frutas y reflejos violetas. |
| Copas | 04 | Cuatro de Copas | `copas/04-cuatro` | Cuatro copas marcan los extremos de un estanque cuadrado; un loto central permanece cerrado. |
| Copas | 05 | Cinco de Copas | `copas/05-cinco` | Cinco copas dispuestas como puente roto con dos llenas y tres reflejadas en agua oscura. |
| Copas | 06 | Seis de Copas | `copas/06-seis` | Seis copas rodean una fuente pequeña; flores rojas se repiten con variaciones. |
| Copas | 07 | Siete de Copas | `copas/07-siete` | Siete copas forman una espiral baja en torno a un espejo de agua fragmentado. |
| Copas | 08 | Ocho de Copas | `copas/08-ocho` | Ocho copas se dividen en dos grupos al borde de un puente curvo al amanecer. |
| Copas | 09 | Nueve de Copas | `copas/09-nueve` | Nueve copas forman una constelación sobre una mesa azul; una ventana refleja la luna. |
| Copas | 10 | Diez de Copas | `copas/10-diez` | Diez copas describen un arco sobre una casa pequeña con dos puertas abiertas. |
| Copas | 11 | Sota de Copas | `copas/11-sota` | Aprendiz sostiene una copa con pez azul geométrico y contempla ondas circulares. |
| Copas | 12 | Caballero de Copas | `copas/12-caballero` | Jinete avanza despacio junto a un río, copa elevada y estandarte de tres ondas. |
| Copas | 13 | Reina de Copas | `copas/13-reina` | Reina entronizada ante agua tranquila, copa cerrada entre ambas manos y velo azul. |
| Copas | 14 | Rey de Copas | `copas/14-rey` | Rey sobre plataforma de piedra, copa dorada y manto marino sin símbolos escritos. |
| Espadas | 01 | As de Espadas | `espadas/01-as` | Espada vertical atraviesa una corona vegetal rota, con nube oscura a un lado y luz al otro. |
| Espadas | 02 | Dos de Espadas | `espadas/02-dos` | Dos espadas cruzadas protegen una piedra lunar sobre agua en calma. |
| Espadas | 03 | Tres de Espadas | `espadas/03-tres` | Tres espadas apuntan a un corazón mineral rojo, sin atravesarlo; lluvia diagonal de fondo. |
| Espadas | 04 | Cuatro de Espadas | `espadas/04-cuatro` | Cuatro espadas enmarcan una cama de piedra vacía bajo ventana nocturna. |
| Espadas | 05 | Cinco de Espadas | `espadas/05-cinco` | Cinco espadas se dispersan en una playa gris, dos en primer plano y tres alejándose. |
| Espadas | 06 | Seis de Espadas | `espadas/06-seis` | Seis espadas se disponen como remos en barca pequeña que cruza agua azul oscuro. |
| Espadas | 07 | Siete de Espadas | `espadas/07-siete` | Siete espadas forman una escalera inestable contra un muro bajo; una sombra se aleja. |
| Espadas | 08 | Ocho de Espadas | `espadas/08-ocho` | Ocho espadas rodean una figura libre de ataduras que busca una salida entre ellas. |
| Espadas | 09 | Nueve de Espadas | `espadas/09-nueve` | Nueve espadas se proyectan como sombras sobre una pared; una lámpara encendida rompe el patrón. |
| Espadas | 10 | Diez de Espadas | `espadas/10-diez` | Diez espadas se clavan en un terreno vacío formando una línea horizontal bajo cielo claro. |
| Espadas | 11 | Sota de Espadas | `espadas/11-sota` | Exploradora sostiene espada corta y observa un ave negra que vuela hacia la derecha. |
| Espadas | 12 | Caballero de Espadas | `espadas/12-caballero` | Jinete veloz con espada inclinada, capa azul y ramas dobladas por viento frontal. |
| Espadas | 13 | Reina de Espadas | `espadas/13-reina` | Reina de pie en balcón alto, espada vertical y cortinas marfil abiertas hacia tormenta. |
| Espadas | 14 | Rey de Espadas | `espadas/14-rey` | Rey sentado ante muro azul, espada cruzada sobre el regazo y halcón estilizado al fondo. |
| Oros | 01 | As de Oros | `oros/01-as` | Disco dorado central grabado con estrella abstracta sobre suelo fértil y raíces visibles. |
| Oros | 02 | Dos de Oros | `oros/02-dos` | Dos discos giran en una cinta continua sobre olas azules de tamaños alternos. |
| Oros | 03 | Tres de Oros | `oros/03-tres` | Tres discos se encajan en el arco de una puerta en construcción con herramientas apartadas. |
| Oros | 04 | Cuatro de Oros | `oros/04-cuatro` | Cuatro discos fijan las esquinas de un cofre abierto que contiene solo luz. |
| Oros | 05 | Cinco de Oros | `oros/05-cinco` | Cinco discos iluminan una calle nevada, con una ventana cálida al fondo. |
| Oros | 06 | Seis de Oros | `oros/06-seis` | Seis discos equilibran dos cestas de diferente tamaño suspendidas de una vara. |
| Oros | 07 | Siete de Oros | `oros/07-siete` | Siete discos crecen en un árbol bajo; una figura poda una rama y deja caer una hoja. |
| Oros | 08 | Ocho de Oros | `oros/08-ocho` | Ocho discos se tallan sobre mesa de oficio; manos visibles trabajan uno y los otros esperan. |
| Oros | 09 | Nueve de Oros | `oros/09-nueve` | Nueve discos cuelgan de una pérgola; figura en vestido oscuro camina entre uvas y un ave. |
| Oros | 10 | Diez de Oros | `oros/10-diez` | Diez discos se distribuyen como constelación sobre una casa con tres generaciones de siluetas. |
| Oros | 11 | Sota de Oros | `oros/11-sota` | Aprendiz examina un disco a la luz de una linterna y lleva una bolsa de herramientas. |
| Oros | 12 | Caballero de Oros | `oros/12-caballero` | Jinete detenido en campo de trigo oscuro, disco a la altura del pecho y mirada al frente. |
| Oros | 13 | Reina de Oros | `oros/13-reina` | Reina en jardín invernal sostiene un disco entre ramas de granado y cojín violeta. |
| Oros | 14 | Rey de Oros | `oros/14-rey` | Rey sentado ante mosaico de semillas, disco con ambas manos y ladera dorada al fondo. |

## Versiones personalizadas

Las versiones con Floky, Rubí o el avatar no se asignan aún a cartas concretas: la regla aportada exige que correspondan al método Luna17, pero el archivo de asignación y las referencias privadas no están disponibles. Inventar correspondencias alteraría el método y puede romper la coherencia editorial. La integración futura deberá registrar para cada versión el personaje, carta base, motivo visual, referencia privada autorizada, validación de identidad y autorización de publicación.

| Personaje | Datos que deben verificarse antes de generar | Regla de uso |
| --- | --- | --- |
| Floky | Foto privada autorizada, rasgos visibles, carta o conjunto asignado por el método. | Usar solo como referencia de identidad; nunca publicar la fotografía. |
| Rubí | Foto privada autorizada, rasgos visibles y característica corporal relevante confirmada, carta o conjunto asignado. | Usar solo como referencia de identidad; nunca publicar la fotografía. |
| Avatar | Fotos privadas autorizadas, rasgos y vestuario que deban conservarse, carta o conjunto asignado. | Usar solo como referencia de identidad; nunca publicar la fotografía. |

## Criterios de aceptación por activo

Una carta puede avanzar de `pendiente` a `validada` solo si se comprueba que su orientación es vertical 2:3, su marco y paleta coinciden con el conjunto, la figura o estructura central se reconoce, no contiene texto ni marcas generadas, y no reproduce una composición protegida. Para un personaje se añade la comprobación de identidad visual frente a su referencia privada. Tras la marca se verifica contraste, ubicación, rotación correcta y accesibilidad de la orientación. Antes de integración se revisan rutas, carga, zoom, lectura de voz, tiradas, historial, responsive, pruebas existentes, TypeScript y build.

## Secuencia autónoma disponible

1. Generar **El Sol** como piloto normal sin referencias privadas.
2. Realizar la comprobación visual contra este manifiesto.
3. Si cumple, continuar con los tres mayores prioritarios restantes: **El Juicio**, **El Mundo** y **El Loco**.
4. Mantener en estado `pendiente de cotejo` los otros tres mayores desconocidos hasta recibir las 15 cartas base.
5. Tras resolver los mayores, producir los menores por series y aplicar la misma validación individual.
6. No crear versiones de personajes, marcas finales ni integraciones hasta disponer de sus requisitos verificables.
