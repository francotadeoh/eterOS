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
| **Socios** | una por socio | cada socio la suya, salvo `es_dueno`. La lista de los que faltan la anota el dueño en Negocio | nombre, la cuenta con la que trabaja (ver *Quién es quién*), área, rol, sus proyectos, y si es el dueño (**uno solo lo es**, y lo marca el dueño). Si instaló en Cowork, además `entorno: cowork`, cómo quedó la conexión y su `estado` (ver *En Cowork*) |
| **Frenos** | **una** | el dueño | la lista de `plantillas/frenos.md`, completa |
| **Objetivos del negocio** | **una** | el dueño | lo de `plantillas/objetivos-del-negocio.md` |
| **Áreas** | una por área | **el dueño de esa área**; cada subcarpeta, su socio | su dueño, su auditoría, su línea base congelada, su hoja de ruta y una **subcarpeta por cada socio que trabaja adentro** (ver *Dos socios en la misma área*) |
| **Procesos** | una por proceso | quien hace el proceso: el dueño del área o el socio de esa subcarpeta | las columnas del catálogo, más `area`, `dueno`, `depende_de` e `impacta_a` |

**El dueño es quien responde por el negocio**, y en una organización de Claude suele ser quien la
administra. Es el único que escribe lo que es de todos: el negocio, los frenos y los objetivos del
año. Los demás lo leen, y si algo está mal lo proponen: no lo corrigen. Cada socio escribe solo su
fila de Socios y su área.

**Un área tiene un solo dueño.** Si dos socios dicen la misma área, uno es el dueño y el otro trabaja
adentro: sus procesos tienen su nombre, pero la auditoría del área es una. Dos auditorías del mismo
área son dos verdades sobre lo mismo.

### Dos socios en la misma área

**El que trabaja adentro tiene su subcarpeta en el área**: `<Área> / <su nombre>`, una subpágina o una
fila hija si la herramienta tiene tablas, que escribe **solo él**. Ahí van sus procesos (con `area` = el
área y `dueno` = él), su línea base y sus objetivos. La auditoría y la hoja de ruta del área siguen
siendo una y son del dueño del área: lo que el de adentro quiera cambiar ahí va como propuesta (ver
*Nadie escribe lo de otro*). En la página de Claude no hace falta crear nada: el documento de área de
cada socio ya es solo suyo; el de adentro pone el área en `area` y deja la auditoría vacía, porque la
del área está en el documento de su dueño.

**Quién es el dueño del área lo decide el orden, no se discute en la instalación:** el primero que
publica la auditoría del área es su dueño. Si el equipo quiere cambiarlo, lo cambia el dueño del
negocio, en la fila del área.

### Quién es quién

**La identidad sale de la cuenta, no de lo que escribe la persona.** Cada socio se reconoce por la
cuenta con la que la herramienta del Núcleo lo deja entrar: en la página de Claude, su cuenta de Claude
(el id de su documento); en una herramienta conectada, el usuario con el que está conectada. Esa
cuenta es la que va en `cuenta` de su fila de Socios y en `escrito_por` de todo lo que escribe. **Un
nombre tipeado no identifica a nadie**: si la herramienta no puede decir quién es, se le pregunta el
nombre, se busca en Socios, y su fila queda con `identidad: sin confirmar` hasta que el dueño la
confirme. Mientras tanto lee, pero no escribe en el Núcleo.

**`es_dueno` lo marca solo el dueño.** Al abrir el equipo, el dueño anota su propia cuenta en `dueno`
de la fila de Negocio, que solo escribe él. Un `es_dueno: sí` en una fila de Socios que no coincide con
ese `dueno` no vale: esa persona se trata como socio, y se le avisa al dueño. Si el negocio cambia de
dueño, lo cambia el dueño actual en Negocio, nunca el que entra.

## Qué queda en cada computadora

**Punteros y estado de máquina. Nada del negocio.** Esto es en Claude Code; en Cowork no queda nada
en la computadora, y todo va al Núcleo y al proyecto del área: ver *En Cowork*.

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
- **Si el Núcleo sumó un freno**, se suma a la copia y se dice en una línea. Sumar nunca afloja nada.
- **Si en el Núcleo falta un freno que la copia tiene, no se saca todavía.** Sacar un freno afloja lo
  que el sistema puede hacer, y el Núcleo lo puede editar más de una persona. Se sigue frenando por la
  suma y se le dice a la persona qué freno falta, quién figura como el último que escribió los frenos
  (`escrito_por`) y cuándo (`actualizado`). Se saca de la copia recién cuando la persona confirma que
  lo sacó el dueño. Si `escrito_por` no es el dueño, no se saca y se le avisa al dueño.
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

0. **Primero, que se reconozca como dueño.** *"¿Sos quien responde por el negocio? Lo que cargues acá lo
   leen todos tus socios y no lo pueden cambiar."* Con el sí, su cuenta va a `dueno` de Negocio (ver
   *Quién es quién*). Con el no, es un socio que llegó antes: no se arma nada, como en la tabla de arriba.
1. **Paso 1, el onboarding, escrito en el Núcleo.** Las mismas siete preguntas, en sus palabras, en la
   fila de Negocio. No en el disco.
2. **Los socios y sus áreas.** *"¿Quiénes son los socios, y de qué se ocupa cada uno?"* Su propia fila
   en Socios, y la lista de los demás con el área que les ve, en la fila de Negocio, para que cada uno
   la confirme al instalar: la fila de Socios de cada uno la crea ese socio. Si no sabe el área de alguien, queda vacía y la dice ese socio.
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
   por su área. En lugar de las siete preguntas, vuelven tres, sobre su área: la 3, la 4 y la 7 del
   onboarding. El resultado va a su fila de Áreas, con él como dueño. No a `diagnostico.md`. **Si el
   área ya tiene dueño**, no se hace otra auditoría: se le lee la del área, y lo suyo va a su
   subcarpeta (ver *Dos socios en la misma área*).
5. **Paso 5, los procesos de su área**, en la tabla de Procesos, con su área y su nombre. **Y de cada
   uno, dos preguntas más** (si la auditoría ya lo dijo, se le confirma en vez de preguntarlo): *"¿Para hacer esto, esperás algo de otra área?"* (`depende_de`) y *"¿Lo
   que sale de acá le cambia el trabajo a otra área?"* (`impacta_a`). Con las áreas que ya están en
   Socios: no se inventan áreas. **La línea base del área** se congela en su fila de Áreas.
6. **Su hoja de ruta**, en su fila de Áreas: los próximos objetivos de su área, en orden, cada uno con
   a qué objetivo del negocio sirve.
6. bis. **El resumen para el acompañamiento por WhatsApp.** Si el equipo tiene acompañamiento por
   WhatsApp (FrancOS), al cerrar la hoja de ruta dale un bloque corto para que lo mande él, tal cual,
   a ese número. Así el acompañamiento arranca sabiendo lo que ya auditó y no se lo vuelve a preguntar.
   Va con este título y estas cinco líneas, con sus palabras y **sin datos de otros socios ni números
   del negocio que no sean de su área**:

   ```
   Resumen para FrancOS
   Área: …
   Proceso prioritario: … (cuántas horas por semana le lleva hoy)
   Bloqueos: …
   Hoja de ruta: 1) … 2) … 3) …
   Objetivo del negocio al que sirve: …
   ```

   No lo manda eterOS: lo copia y lo manda la persona. Si no hay acompañamiento por WhatsApp, este paso
   no se hace.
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
  máquina. Nada más. **En Cowork no se escribe nada**, porque no hay dónde: se dice el hueco y la
  próxima sesión vuelve a intentar conectar desde el principio, que es donde quedó.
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
escribe: se le deja la propuesta al dueño de esa fila. Como cada socio solo escribe lo suyo, la
propuesta va en su propia fila de área, en una lista `propuestas` (cada una con `para`, el área o el
dueño a quien va, `que`, `escrito_por` y `fecha`); la revisión de dependencias
de cada semana (*Cómo se opera*) es la que las encuentra y se las cuenta a su dueño. Vale para las áreas, para los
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

Decile en una línea dónde había quedado, igual que siempre. **En Cowork**, en vez de mirar archivos se
lee el `paso` de su fila de Socios: ver *En Cowork*.

## Cómo se opera

Lo mismo que el método dice para operar, con tres diferencias:

1. **Al arrancar, los frenos se comparan contra el Núcleo**, no contra otra máquina. Ver *Los frenos,
   en modo equipo*.
2. **Lo del negocio se lee del Núcleo y no se escribe**, salvo que quien opera sea el dueño.
3. **Una vez por semana, mirá las dependencias que tocan a su área**: procesos de otras áreas que
   dicen depender de la suya o impactarla, y las `propuestas` de otras áreas que van para él. Si hay alguna nueva, se la contás en una línea. Es lo que
   hace que el equipo vea cómo se cruzan las áreas sin juntarse a contárselo.

## En Cowork

**Cowork es la app de Claude** (de escritorio o web) donde se trabaja por proyectos y sin terminal.
Un equipo puede hacer todo el modo equipo ahí, sin que nadie abra una terminal. Cambia una sola cosa
de fondo, y de ella salen todas las demás: **en Cowork, lo que una sesión guarda en su carpeta no
sobrevive a la sesión.** Si el rastro quedara en `~/.claude/eteros/`, la próxima vez la persona
arrancaría de cero, que es justo lo que la tabla de modo vino a impedir.

### Cómo saber dónde corrés

- **Claude Code:** arrancaste desde una terminal, en una carpeta de la persona.
- **Cowork:** estás adentro de un proyecto de la app de Claude. Tu carpeta de trabajo está debajo de
  `~/mnt/`, que es donde Cowork monta las carpetas, o directamente no tenés terminal.

Si con eso no alcanza, se pregunta una vez: *"¿Me estás usando en la app de Claude o en la
terminal?"*. No se adivina.

**Lo primero en Cowork es el link del Núcleo**, porque sin él no hay fila que mirar. Si el proyecto
tiene las instrucciones de `plantillas/proyecto-del-area.md`, el link está ahí. Si no, es la pregunta
con la que se conecta el Núcleo (*Cómo se instala*): *"¿Dónde mira el equipo cómo va el negocio?"*.
La pregunta de si trabaja en más de una computadora no se hace: en Cowork no cambia nada.

**Una persona sola, sin equipo, en Cowork, guarda su rastro en su sistema guardado en la cuenta**, si
éterOS le llega con su licencia: es `referencias/sistema-en-la-nube.md`, y ahí no hace falta Núcleo. Si
no tiene esas herramientas, sin Núcleo no hay dónde guardar el rastro: se lo decís en una línea y le
ofrecés conectar éterOS con su licencia o usar Claude Code. No se arranca una instalación que se va a
borrar al cerrar la ventana.

### Qué cambia en Cowork

**Nada se escribe en la carpeta de la sesión.** Ni `equipo.md`, ni `estado/`, ni la copia de los
frenos. Lo que en Claude Code vive en esos archivos, en Cowork vive en dos lugares:

| Lo que en Claude Code está en | En Cowork está en |
|---|---|
| `equipo.md`: dónde está el Núcleo y de qué área es | las **instrucciones del proyecto del área** (abajo) |
| `equipo.md`: quién es, su rol, si es el dueño, cómo quedó la conexión | **su fila de Socios**: `entorno: cowork`, `area`, `rol`, `es_dueno`, `conexion`, `conexion_comprobada` y `conexion_motivo`, con los mismos valores que en `plantillas/equipo.md` |
| `estado/version.json` | **su fila de Socios**, en `estado`: `paso`, `actualizado`, `version`, y los dos del aviso de versión nueva, `chequeada_el` y `avisada` |
| `estado/goals.json` | **la fila de su área**: sus objetivos en `objetivos` y sus rutinas en `rutinas`. Que la instalación cerró lo dice `paso: operar` |
| `README.md`, al cerrar | **no se escribe.** Lo que dice el README lo dice el Núcleo |
| `frenos.md`, la copia de trabajo | **no hay copia de trabajo.** Se leen del Núcleo al arrancar cada sesión, y su fila guarda `frenos_confirmados_el` y `frenos_confirmados`: **la lista** de los frenos que confirmó, no solo la fecha |

**Su fila se encuentra por su cuenta.** En la página de Claude es la que lleva su id; si la
herramienta no sabe quién es, se pregunta el nombre una vez y se busca en Socios.

### El rastro, a cada paso

**Cada vez que cierra un paso, se escribe en su fila el paso que sigue, con la fecha, antes de
seguir.** Es lo que hace que la próxima sesión no arranque de cero: si cerró la ventana en el medio,
el último paso escrito es el que vale. La fila se crea al conectar el Núcleo, y los valores de `paso`
van en este orden: `area` (decir su área, su rol y sus proyectos), `frenos` (confirmarlos),
`auditoria`, `procesos`, `hoja_de_ruta` (y su primer objetivo) y `operar`.

**En Cowork manda `paso`.** La tabla de *Cómo se retoma* deduce el paso mirando qué existe; acá no
hace falta deducir, porque está escrito. Si `paso` ya pasó los frenos y falta `frenos_confirmados_el`,
se le leen los frenos, y con su OK se anota la fecha: no se rehace el paso.

**En el paso 8, en Cowork**, la primera revisión mira su fila de Socios en lugar de `equipo.md`, y
`operar` se escribe recién cuando las revisiones pasan.

**La regla de la tabla de modo es la misma; cambia dónde se mira.** En Cowork, la carpeta de la tabla
es su fila de Socios: si no tiene fila, se instala; si tiene fila y `paso` no es `operar`, se
reconstruye desde el paso que dice; con `operar`, se opera. Se lo decís en una línea, igual que
siempre.

### Los frenos, sin copia

**Sin carpeta no hay copia de trabajo, así que si el Núcleo no responde, no se hace nada que pueda
tocar un freno.** Se para, se dice en una línea y se sigue con lo que no toca ninguno. Es la versión
de *se frena por la suma* cuando no se puede leer la lista: ante la duda, se frena.

**Si el Núcleo tiene menos frenos que `frenos_confirmados`, se frena por la lista confirmada**, igual
que en Claude Code: el freno que falta sigue valiendo hasta que la persona confirme que lo sacó el
dueño. Recién ahí se reescribe `frenos_confirmados`.

### El proyecto del área

**Cada área tiene un proyecto compartido en Cowork**, y sus instrucciones son el puntero que en
Claude Code hacía `equipo.md`. Si el área de este socio todavía no tiene proyecto, apenas confirma su
área le das el texto de `plantillas/proyecto-del-area.md` —lo que está debajo de la raya, completo y
con los datos de este equipo— para que cree el proyecto y lo pegue en sus instrucciones. Es una
excepción a *la parte técnica la hacés vos*, y se dice por qué: Claude no puede escribir las
instrucciones de un proyecto. La instalación sigue en la misma conversación. El dueño del área
comparte el proyecto con los socios que trabajan en ella.

### Las rutinas, en Cowork

**Una rutina de Cowork es una tarea programada**, y su instrucción es el loop de
`plantillas/loop.md`, completo, con su `si_no_corre`. Dos reglas más:

- **Sin carpeta.** Una tarea programada con carpeta corre solo con la computadora prendida y la app
  abierta; sin carpeta corre en la nube. Lo que necesita lo lee del Núcleo.
- **Al terminar, anota en la fila de su área la fecha de su última corrida.** Al arrancar cada
  sesión, si alguna rutina del área tiene la última corrida más vieja que su cadencia, se dice en una
  línea. Es el *quién se entera* de una rutina que se apagó.

## Cómo le llega el sistema a cada socio

**Si el equipo usa una organización de Claude**, quien la administra puede subir los skills del
método una sola vez, en la configuración de la organización. La ayuda de Claude dice que les aparecen
a todos en Claude Code; que aparezcan en Cowork se comprueba en el primer encuentro. Si no aparecen,
cada socio sube el `.zip` del método una vez, en su cuenta. Si no hay organización, cada uno lo
instala con la misma frase de siempre. **Lo que se instala es el método; el negocio no viaja con él:**
está en el Núcleo.

**Dónde trabaja cada uno:** en el proyecto compartido de su área, en Cowork, o en Claude Code si
prefiere la terminal. Las dos formas leen y escriben el mismo Núcleo. El proyecto es para trabajar; el
Núcleo, para saber cómo va. Lo que tiene que hacer un socio el primer día está en
`referencias/guia-del-socio.md`.

### Cómo se actualiza en Cowork

**En Cowork la sesión no puede reemplazar el skill**: no hay `~/.claude/skills/` que tocar, porque el
método lo subió alguien a la cuenta. Por eso *"actualizá eterOS"* en Cowork no reemplaza nada: dice
quién sube qué, y después comprueba.

**El aviso de versión nueva es el mismo**, una vez por día y una vez por versión, con `chequeada_el` y
`avisada` en el `estado` de su fila de Socios en vez de `estado/version.json`. Cambia la línea, porque
la sesión no puede instalar: *"Salió una versión nueva del sistema (v1.7). La sube quien administra la
cuenta; cuando esté, decime «actualizá eterOS» y te cuento qué cambió."* Si la sesión no puede leer el
`NOVEDADES.md` publicado, se calla, igual que en Claude Code.

**Quién sube qué:**

1. **Si el método lo subió la organización**, lo actualiza quien la administra: baja el `.zip` de la
   versión nueva, armado desde la etiqueta de esa versión (nunca desde una rama), y **reemplaza** el
   que estaba. Reemplazar, no sumar: dos copias del mismo skill en la cuenta y no se sabe cuál corre.
   Antes de reemplazar, se guarda el `.zip` anterior: es la vuelta atrás.
2. **Si lo subió cada socio**, cada uno hace lo mismo en su cuenta, con el mismo `.zip`. Mientras no
   lo hagan todos, conviven dos versiones del método sobre un solo Núcleo: se dice en el Núcleo y se
   cierra en el día.

**Después, la sesión comprueba**: lee la línea *"Versión de este método"* del skill que tiene cargado.
Si dice la nueva, anota `version` y `actualizado` en el `estado` de su fila, y le cuenta las novedades
desde la que tenía, con las mismas reglas que en Claude Code. Si todavía dice la vieja, no anota nada
y le dice en una línea que el `.zip` nuevo todavía no llegó a su cuenta.

**El negocio no se toca**, igual que en Claude Code: una actualización no reescribe el Núcleo, ni los
frenos, ni la fila del área. Lo único que se escribe es el `estado` de su fila.
