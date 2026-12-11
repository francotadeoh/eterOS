# Modo equipo: un negocio, varios socios, cada uno con su sistema

> **Dueño único de cómo se instala y se opera eterOS cuando varios socios del mismo negocio lo
> instalan cada uno en su computadora.** El método apunta acá y no copia nada. La pregunta que lo
> abre está en el paso 0; qué es la fuente de verdad, en `fuente-de-verdad.md`; cómo se conecta, en
> `conectar-la-fuente-de-verdad.md`.

## Cuándo aplica

**Cuando más de una persona del mismo negocio va a tener el sistema instalado**, cada una con su
cuenta y en su computadora, y cada una a cargo de un área distinta. Es el caso de los socios que se
reparten el negocio: uno vende, otro produce, otro lleva los números.

**No aplica al equipo que solo mira.** Si el dueño instala y el resto trabaja en la herramienta, eso
ya está resuelto en el paso 3 (`equipo_adentro: sí`) y no hace falta nada de esta página. Tampoco a
la misma persona en dos computadoras: eso es reconstruir, no un equipo.

La pregunta va en el paso 0, después de elegir el camino, y se hace una sola vez:

> *"¿Esto lo instalás para vos, o para un equipo donde cada socio va a tener el suyo?"*

Si dice que para vos, esta página no se nombra más.

## Por qué existe

**Si cada socio instala por su lado, quedan tantas copias del negocio como socios.** Cada uno
contesta el onboarding con sus palabras, escribe sus frenos y sus objetivos del año, y a la semana hay
cinco versiones de a dónde va el negocio sin que ninguna esté marcada como vieja. Es la regla 3 —un
solo dueño por dato— fallando en el lugar más caro, y además nadie ve cómo se cruzan las áreas: lo que
ventas promete depende de lo que producción puede, y eso no aparece en ninguna de las cinco copias.

**La solución no es sincronizar las copias: es que no existan.** Lo que es del negocio se escribe una
vez, en un lugar que todos leen. Lo que es de cada uno —su área, su auditoría, sus objetivos— se
escribe en el mismo lugar, con su nombre.

## El Núcleo

**En modo equipo, la fuente de verdad se llama el Núcleo**: el lugar compartido donde vive todo lo del
negocio y donde cada socio publica lo de su área. Es la misma regla del paso 3 —se conecta lo que
entra con un botón, se comprueba leyendo, nunca se da por conectado sin haber leído—, con una
diferencia: **en modo equipo el Núcleo no es opcional.** Sin un lugar que lean todos, no hay forma de
que haya una sola copia del negocio.

**No tiene que ser una herramienta en particular.** Sirve cualquiera que pase la regla del botón y en
la que el equipo ya trabaje o acepte trabajar. Cuál se recomienda, y la opción para el equipo que no
quiere sumar ninguna herramienta, está en `conectar-la-fuente-de-verdad.md`.

### Qué hay en el Núcleo

Seis tablas, o seis páginas si la herramienta no tiene tablas. **Cada fila dice quién la escribió y
cuándo** (`escrito_por` y `actualizado`): sin eso no hay forma de saber si alguien pisó lo de otro.

| Tabla | Cuántas filas | Quién la escribe | Qué tiene |
|---|---|---|---|
| **Negocio** | **una** | el dueño | lo mismo que `plantillas/negocio.md` (las siete preguntas, en sus palabras), más la conexión |
| **Socios** | una por socio | cada socio la suya; el dueño anota a los que faltan | nombre, área, rol, sus proyectos, y si es el dueño (**uno solo lo es**) |
| **Frenos** | **una** | el dueño | la lista de `plantillas/frenos.md`, completa |
| **Objetivos del negocio** | **una** | el dueño | lo de `plantillas/objetivos-del-negocio.md` |
| **Áreas** | una por área | **el dueño de esa área** | su dueño, su auditoría, su línea base congelada y su hoja de ruta |
| **Procesos** | una por proceso | el dueño del área del proceso | las columnas del catálogo, más `area`, `dueno`, `depende_de` e `impacta_a` |

**El dueño es quien responde por el negocio**, y en una organización de Claude suele ser quien la
administra. Es el único que escribe lo que es de todos: el negocio, los frenos y los objetivos del
año. Los demás lo leen, y si algo está mal lo proponen: no lo corrigen. Cada socio escribe solo su
fila de Socios y su área.

**Un área tiene un solo dueño.** Si dos socios dicen la misma área, uno es el dueño y el otro trabaja
adentro: sus procesos tienen su nombre, pero la auditoría del área es una. Dos auditorías del mismo
área son dos verdades sobre lo mismo.

## Qué queda en cada computadora

**Punteros y estado de máquina. Nada del negocio.**

| En el disco de cada socio | Qué es |
|---|---|
| `equipo.md` | dónde está el Núcleo, quién es este socio, su área y su rol, y cómo quedó la conexión. Se copia de `plantillas/equipo.md` |
| `estado/` | `goals.json` y `version.json`, igual que siempre: el estado de máquina de esta persona |
| `frenos.md` | **copia de trabajo** de los frenos del Núcleo, con la fecha en que se copió. Ver abajo |
| `README.md` | el de `plantillas/home.md`, al cerrar |

**En modo equipo no se escriben en el disco** `negocio.md`, `diagnostico.md`,
`objetivos-del-negocio.md`, `linea-base.md` ni `procesos/`. Ni el dueño ni nadie. Eso es lo que hace
que la segunda instalación no pueda armar un segundo negocio: no tiene dónde.

### Los frenos, en modo equipo

**El dueño de los frenos es el Núcleo, y cada computadora guarda una copia de trabajo.** La copia
existe por la misma razón de siempre: un freno tiene que funcionar cuando la conexión no responde.
Pero ya no es dueña: la escribe el sistema copiando del Núcleo, con fecha, y nadie la edita a mano.

- **Al arrancar cada sesión, se compara.** Si coinciden, no se dice nada.
- **Si el Núcleo cambió** —el dueño sumó o sacó un freno—, se actualiza la copia y se dice en una
  línea qué cambió. Nunca en silencio.
- **Si la copia tiene un freno que el Núcleo no**, frena igual —se frena por la suma, como siempre— y
  se le propone al dueño sumarlo. No se borra de la copia hasta que el dueño decida.
- **Si el Núcleo no responde**, mandan los de la copia, y se dice que no se pudo comparar.

Un socio no escribe frenos del negocio: **los confirma**. Si quiere uno propio para su área, va como
freno propio de sus objetivos, que es donde ya van los frenos que no son de todos.

## Cómo se instala

**En modo equipo, conectar el Núcleo va primero**, antes del onboarding: es lo que decide si esta
instalación abre el equipo o se suma a uno que ya existe. Es el paso 3 del método, adelantado, con
todas sus reglas, salvo una: como todavía no hubo auditoría, **la recomendación sale de una sola
pregunta**, la 6 del onboarding: *"¿Dónde mira el equipo cómo va el negocio?"*. Si el que instala se
suma a un equipo, casi siempre la respuesta es el link que le pasó el dueño.

De las dos preguntas del paso 3, en equipo queda una: *"¿Trabajás en más de una computadora?"*, que se
anota en `maquinas` de `equipo.md`. La otra ya está contestada: hay equipo.

Con el Núcleo conectado y comprobado, **mirá si ya tiene un negocio**. Eso decide, y no se pregunta:

| Lo que hay en el Núcleo | Quién está instalando | Qué pasa |
|---|---|---|
| no hay negocio | el dueño | **abre el equipo** (abajo) |
| no hay negocio | otro socio | **no se arma nada.** *"El negocio lo carga primero quien responde por él. Cuando esté, seguimos desde acá."* Se anota `equipo.md` con el área pendiente y se corta |
| ya hay negocio | cualquiera | **se suma** (abajo) |

La segunda fila es la que impide que dos socios armen dos negocios el mismo día. **Nadie que no sea el
dueño crea el negocio**, aunque tenga ganas de adelantar.

### El dueño abre el equipo

1. **Paso 1, el onboarding, escrito en el Núcleo.** Las mismas siete preguntas, en sus palabras, en la
   fila de Negocio. No en el disco.
2. **Los socios y sus áreas.** *"¿Quiénes son los socios, y de qué se ocupa cada uno?"* Su propia fila
   en Socios, y la lista de los demás con el área que les ve, para que cada uno la confirme al
   instalar. Si no sabe el área de alguien, queda vacía y la dice ese socio.
3. **Paso 4, los frenos, en el Núcleo.** Con las mismas preguntas, sabiendo que son de todos:
   *"Esta lista vale para todos los socios. ¿Qué no querés que haga el sistema de nadie sin preguntar?"*
   Después se copia a `frenos.md` de esta computadora, con fecha.
4. **Paso 6, los objetivos del negocio, en el Núcleo.** Las mismas tres preguntas. Las tres cosas
   grandes del año, cada una con un responsable: acá ese responsable suele ser un socio con su área.
5. **Su área, como cualquier socio.** El dueño también tiene un área, y sigue igual que los que se
   suman, desde el punto 2 de abajo.

### Un socio se suma

1. **Leé lo del negocio y contáselo en tres líneas**, no se lo preguntes: a qué se dedica, cuáles
   son los objetivos del año, y cuántos frenos hay. Es la frase que le prueba que no está empezando de
   cero.
2. **Preguntá solo lo suyo, de a una:** *"¿De qué área te ocupás?"* (ofrecé la que el dueño anotó, si
   la anotó), *"¿En qué proyectos estás ahora?"* y *"¿Cuál es tu rol?"*. Escribilo en su fila de
   Socios. **Las siete preguntas del onboarding no se hacen.** Si al contestar aparece algo del negocio
   que no coincide con lo que dice el Núcleo, se anota como propuesta para el dueño: no se corrige.
3. **Los frenos, a confirmar.** Leéle la lista del Núcleo y copiala a `frenos.md` con fecha. Si quiere
   sumar uno, ver *Los frenos, en modo equipo*.
4. **Paso 2, la auditoría de su área.** La misma auditoría, recortada a lo que hace él y a lo que pasa
   por su área. El resultado va a su fila de Áreas, con él como dueño. No a `diagnostico.md`.
5. **Paso 5, los procesos de su área**, en la tabla de Procesos, con su área y su nombre. **Y de cada
   uno, dos preguntas más:** *"¿Para hacer esto, esperás algo de otra área?"* (`depende_de`) y *"¿Lo
   que sale de acá le cambia el trabajo a otra área?"* (`impacta_a`). Con las áreas que ya están en
   Socios: no se inventan áreas. **La línea base del área** se congela en su fila de Áreas.
6. **Su hoja de ruta**, en su fila de Áreas: los próximos objetivos de su área, en orden, cada uno con
   a qué objetivo del negocio sirve.
7. **Paso 7, su primer objetivo**, del área y en el Núcleo. **Paso 8, el cierre**, con la revisión que
   dice el paso 8 para modo equipo.

**Las dos veces que se ofrece cortar, en equipo, son estas:** después de confirmar los frenos, y
después de publicar la auditoría del área. Con la misma regla de siempre: primero qué sigue, después
la oferta.

### Si el Núcleo no responde

**Sin Núcleo no hay modo equipo, y no se disimula.** Si en el paso 3 no se pudo conectar ni leer nada,
o la persona no quiere dar el acceso, se declara el hueco igual que siempre, y además:

- **No se arma el negocio en el disco.** Ni el dueño ni nadie. Guardarlo ahí *"mientras tanto"* es
  exactamente cómo nacen las copias: el día que se conecte, ya hay una versión del negocio que no es la
  del Núcleo, y otra en la computadora de cada uno que hizo lo mismo.
- **Se escribe `equipo.md` con `conexion: hueco` y el motivo**, y `estado/version.json`, que es de la
  máquina. Nada más.
- **Si el hueco es de la herramienta** —no entra con un botón, o no se pudo leer— y los socios usan
  una organización de Claude, **se ofrece una vez la página de Claude como Núcleo**
  (`conectar-la-fuente-de-verdad.md`, «En modo equipo, si el equipo no quiere sumar una
  herramienta»). Es la versión en equipo de *abrir una al lado*. Si el hueco es de la persona, no se
  ofrece nada, igual que siempre.
- **Se dice en una línea y se ofrece retomar:** *"Sin el lugar compartido, lo que armemos quedaría
  solo en tu computadora y tus socios no lo verían. Lo dejo anotado: cuando esté, arrancamos desde
  acá."*

Si la persona prefiere seguir sola, sin equipo, es otra instalación: no se borra nada, se cambia la
respuesta del paso 0, y se sigue el método normal. Eso lo decide ella, no el sistema.

## Nadie escribe lo de otro

**Antes de escribir una fila del Núcleo, se lee quién es su dueño.** Si no es este socio, no se
escribe: se le deja la propuesta al dueño de esa fila, donde la vea. Vale para las áreas, para los
procesos y para todo lo que es del dueño del negocio.

**Una dependencia entre áreas se marca desde la propia.** Si ventas depende de producción, lo escribe
ventas en su proceso (`depende_de: Producción`). No entra a los procesos de producción a escribir
`impacta_a`: eso lo marca producción, desde los suyos, cuando audite.

**Si la herramienta deja ponerle permisos a cada fila, se ponen.** Que cada uno solo pueda escribir lo
suyo es mejor que una regla que el sistema se acuerda de cumplir. Si no deja, manda la regla, y cada
escritura lleva `escrito_por` para que se note si alguien la rompió.

## Cómo se retoma

**La tabla de modo de arriba del método no cambia**: sin carpeta se instala, sin `estado/goals.json`
se reconstruye, con él se opera. Lo que cambia es dónde se mira el rastro, porque en modo equipo el
rastro está en el Núcleo y no en el disco:

| Lo último que existe | Quedó en |
|---|---|
| nada, o `equipo.md` en hueco | **conectar el Núcleo** |
| `equipo.md` conectado y sin área | **el negocio todavía no está**, o le falta decir su área |
| su fila en Socios con área | **la auditoría de su área** |
| su auditoría en Áreas | **los procesos de su área** |
| procesos de su área con la línea base congelada | **su hoja de ruta y su primer objetivo** |
| `estado/goals.json` | ya no es reconstruir: es **operar** |

Decile en una línea dónde había quedado, igual que siempre.

## Cómo se opera

Lo mismo que el método dice para operar, con tres diferencias:

1. **Al arrancar, los frenos se comparan contra el Núcleo**, no contra otra máquina. Ver *Los frenos,
   en modo equipo*.
2. **Lo del negocio se lee del Núcleo y no se escribe**, salvo que quien opera sea el dueño.
3. **Una vez por semana, mirá las dependencias que tocan a su área**: procesos de otras áreas que
   dicen depender de la suya o impactarla. Si hay alguna nueva, se la contás en una línea. Es lo que
   hace que el equipo vea cómo se cruzan las áreas sin juntarse a contárselo.

## Cómo le llega el sistema a cada socio

**Si el equipo usa una organización de Claude**, quien la administra puede subir los skills del
método una sola vez, en la configuración de la organización, y le aparecen a cada socio que inicia
sesión con su cuenta. Nadie instala nada. Si no, cada uno lo instala con la misma frase de siempre.
**Lo que se instala es el método; el negocio no viaja con él:** está en el Núcleo.

**Dónde trabaja cada uno, mientras los espacios compartidos de Claude no corran el sistema:** la
instalación, la auditoría y los objetivos, en Claude Code, que es donde corre este método. El trabajo
de todos los días de un área puede ir en un proyecto compartido del equipo, con instrucciones que
apunten al Núcleo. El proyecto es para trabajar; el Núcleo, para saber cómo va.
