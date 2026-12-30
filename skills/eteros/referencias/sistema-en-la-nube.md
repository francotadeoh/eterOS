# El sistema guardado en la cuenta: usarlo desde la web y desde cualquier computadora

> **Dueño único de dónde vive el sistema de una persona cuando no hay una carpeta que dure, y de cómo se
> pasa a ese lugar lo que tenía en su computadora.** El método apunta acá y no copia nada. La regla de
> modo sigue siendo la tabla de `SKILL.md`; acá se dice dónde se mira.

## Por qué existe

**Hasta la v1.9, el sistema de cada persona vivía en su computadora**, en `~/.claude/eteros/` (y lo del
autoconocimiento en `~/.claude/autoconocimiento/`). Eso tiene dos problemas que la gente nota enseguida:

- **En la web de Claude (y en el celular) no hay una carpeta que dure.** Cada charla arranca con una
  carpeta vacía: el sistema la miraba, no encontraba nada y empezaba a instalar de cero. Lo que la
  persona contestaba se borraba al cerrar.
- **Si usa dos computadoras, tiene dos sistemas distintos.** Lo que cargó en una
  no está en la otra, aunque sea la misma cuenta de Claude.

**La solución es que el sistema viva en su cuenta de éterOS**, no en una computadora: un solo lugar,
con su licencia, que se ve igual desde la web, el celular, Cowork y Claude Code, en cualquier compu.

## Dónde está el sistema

**Si tenés las herramientas del sistema guardado** (`sistema_listar`, `sistema_leer`,
`sistema_guardar`: las trae éterOS cuando la persona lo conectó con su licencia), **ese es su sistema**.
Vale para todo el método y para los otros skills de éterOS:

| Donde el método dice | Se lee y se escribe |
|---|---|
| `~/.claude/eteros/negocio.md` | `eteros/negocio.md`, con `sistema_leer` y `sistema_guardar` |
| `~/.claude/autoconocimiento/…` | `autoconocimiento/…`, igual |
| "existe la carpeta `~/.claude/eteros/`" | hay al menos un archivo `eteros/…` en `sistema_listar` |
| "existe `estado/goals.json`" | `sistema_listar` muestra `eteros/estado/goals.json` |

La ruta es siempre lo que sigue a `~/.claude/`. **Cada archivo se guarda entero**, no un pedazo: para
cambiar una línea, se lee, se cambia y se guarda completo. Cada vez que se guarda queda la versión
anterior, y `sistema_deshacer` la recupera si algo se pisó. Lo que se borra va 30 días a una papelera
(`sistema_papelera` la muestra, `sistema_restaurar` lo trae). Para juntar o reordenar archivos, guardá
primero el nuevo y preguntá antes de borrar los viejos.

**Con estas herramientas, no se escribe nada del sistema en una carpeta de la sesión**, ni siquiera
en Claude Code: si se escribiera en dos lugares, a la semana habría dos sistemas distintos, que es el
problema que esto vino a resolver.

**Si no tenés estas herramientas** (por ejemplo, alguien que instaló desde GitHub, sin licencia), todo
sigue como siempre: el sistema vive en `~/.claude/eteros/` de su computadora. En la web, sin carpeta y
sin estas herramientas, no se instala: se le dice en una línea que así lo que conteste se borra al
cerrar, y se le ofrece conectar éterOS con su licencia o usarlo en Claude Code.

**Si la herramienta falla, no se escribe en otro lado.** Se le dice en una línea que se guarda en un
rato y se reintenta. Una copia en la carpeta de la sesión es un sistema que se pierde al cerrar.

## Al empezar: qué mirar antes de la tabla de modo

1. **Mirá su sistema guardado** con `sistema_listar`. Si tiene archivos, la tabla de modo se lee con
   eso (ver la tabla de arriba) y la carpeta de la computadora no se mira más, salvo el caso 3.
2. **Si está vacío, fijate si estás en una computadora con un sistema viejo**: si tenés acceso a los
   archivos de la persona (Claude Code, o Cowork con su carpeta), mirá si existe `~/.claude/eteros/`
   en el disco. Si existe, es el caso **Pasar el sistema de la computadora**, abajo. No instales.
3. **Si su sistema guardado tiene archivos y además hay un `~/.claude/eteros/` en el disco que nunca
   se pasó** (no tiene adentro `EN-LA-CUENTA.md`), no los mezcles: es el caso **Dos sistemas**.
4. **Si está vacío y no ves ningún disco** (la web, el celular), antes de instalar preguntá una sola
   vez:

   > *"Antes de arrancar: ¿ya habías empezado éterOS antes? ¿En charlas de Claude o en una
   > computadora, con Claude Code?"*

   - **Si dice que no**, se instala acá, en su sistema guardado. Es una instalación normal.
   - **Si dice que en charlas de Claude** (la web, la app de escritorio, un proyecto de Claude), es el
     caso **Pasar lo que hizo en charlas de Claude**, abajo. No instales de cero.
   - **Si dice que en una computadora, con Claude Code**, no se instala de cero: lo que contestó en esa compu está en esa compu, y
     **desde la web no se puede leer.** Se lo decís así y le das el camino más corto:

     > *"Lo que cargaste está guardado en esa computadora y desde acá no lo puedo ver. Pasarlo es una
     > sola vez y lleva dos minutos: en esa compu abrí Claude Code, como siempre, y escribí «pasá mi
     > éterOS a la web». Después lo vas a ver desde acá, desde el celu y desde cualquier compu."*

     Si no tiene a mano esa computadora, se le ofrece arrancar igual y pasar lo viejo después: lo
     que haga acá no se pisa (ver *Dos sistemas*).

## Pasar el sistema de la computadora

Aplica cuando hay herramientas del sistema guardado y además un `~/.claude/eteros/` en el disco, y lo
pide la persona (*"pasá mi éterOS a la web"*, *"subí mi sistema"*) o lo encontrás al empezar.

**Se pregunta una vez, en una línea, antes de subir nada**, porque su información sale de su
computadora a su cuenta de éterOS:

> *"Tenés tu sistema en esta compu. Lo paso a tu cuenta así lo ves desde la web, el celu o cualquier
> computadora; acá queda una copia. ¿Dale?"*

Con el sí, en este orden:

1. **Juntá los archivos de texto** de `~/.claude/eteros/` y de `~/.claude/autoconocimiento/` (si
   existe), con sus carpetas: `.md`, `.json`, `.txt`, `.csv`, `.html`. **Quedan afuera**: la carpeta
   `backups-skills/` (son copias viejas del método, no su negocio), los archivos ocultos (los que
   empiezan con punto), lo que no es texto (imágenes, PDF, planillas) y lo que pasa los 256 KB.
2. **Subilos con `sistema_guardar`, con `origen: "migracion"` y `no_pisar: true`**, de a 50 como
   mucho. Así, si ya había hecho algo en la web, eso no se pisa.
3. **Comprobá** con `sistema_listar` que estén todos los que subiste. Si alguno no subió, se reintenta
   una vez; si sigue sin subir, se le dice cuál y por qué.
4. **Dejá la marca en la computadora**: escribí `~/.claude/eteros/EN-LA-CUENTA.md` con la fecha y una
   línea: *"Este sistema se pasó a tu cuenta de éterOS. Esta carpeta quedó como copia y ya no se
   actualiza."* Es lo único que se escribe en el disco, y no se borra nada de lo que había: si un
   día se quiere volver atrás, la copia está.
5. **Contale en dos líneas qué pasó y qué quedó afuera**, en sus palabras: *"Listo: pasé tu sistema
   (tu auditoría, tus frenos, tus procesos y tus objetivos). Desde ahora lo ves en la web, en el celu
   y en cualquier compu con tu cuenta. Las fotos y los PDF quedaron en esta compu."*
6. **Si en esta compu quedó la copia vieja del método**, ofrecé sacarla en una línea: con éterOS
   llegándole por su licencia, una copia vieja en `~/.claude/skills/` puede atenderla con la versión
   de antes. Son solo las carpetas de `~/.claude/skills/` con el nombre de un skill de éterOS (`eteros`,
   `autoconocimiento`, `auditor-de-procesos-pyme`, `reporte-de-avance` y los que el método nombra);
   nunca lo que sirve un plugin. Con su sí, cada una se respalda primero en
   `~/.claude/eteros/backups-skills/` y recién después se borra de `~/.claude/skills/`.
7. **Seguí en el modo que le toque**, ahora mirando su sistema guardado.

**Las tareas programadas que ya tenía en la compu** siguen leyendo la carpeta vieja. Si tiene alguna,
se le dice en una línea y se le ofrece rearmarla para que lea su sistema guardado.

**Si hay un sistema en dos computadoras** (la del trabajo y la de la casa), se pasa primero el de la
que más usó. La segunda cae en *Dos sistemas*.

## Pasar lo que hizo en charlas de Claude

Antes de que el sistema se guardara en la cuenta, quien usaba éterOS en la web no tenía dónde dejarlo:
lo que contestó quedó **en las charlas** (o en un proyecto de Claude, o en archivos que bajó). Ninguna
charla nueva lee las viejas sola, así que se trae así, de lo más corto a lo más largo:

1. **Desde la charla vieja, que es lo más corto.** Se le pide que abra la charla (o el proyecto) donde
   trabajó éterOS y escriba ahí:

   > *"Abrí la charla donde venías armando éterOS y escribí: «guardá esto en mi éterOS». Esa charla
   > ya tiene todo lo que contaste, así que se guarda sin volver a preguntarte nada."*

   **Si te toca a vos estar en esa charla vieja** y te lo piden: armá los archivos del método con lo
   que ya está en la charla, en las palabras de la persona: los mismos que el método escribe en
   `~/.claude/eteros/` (`eteros/negocio.md`, `eteros/frenos.md`, `eteros/diagnostico.md`,
   `eteros/procesos/catalogo.md` y los que haya llegado a hacer), y lo del autoconocimiento si lo hizo,
   con la forma de sus plantillas. Lo que el método guarda en la herramienta conectada (los objetivos,
   por ejemplo) sigue ahí: se apunta, no se copia. **No inventes lo que no está**: lo que
   falta queda como hueco, y `eteros/estado/goals.json` se escribe solo si la instalación de verdad
   cerró. Mostrale en pocas líneas qué vas a guardar y, con su sí, guardalo con `origen: "migracion"`
   y `no_pisar: true`.
2. **Si podés buscar en sus charlas anteriores**, hacelo vos desde la charla nueva (con palabras como
   *éterOS*, *auditoría*, *frenos*, *mi negocio*), y seguí igual que en el punto 1: mostrar, su sí,
   guardar sin pisar.
3. **Si trabajó en un proyecto de Claude**, sus archivos se leen abriendo éterOS adentro de ese
   proyecto.
4. **Si nada de eso alcanza**, que pegue o suba lo que tenga (un resumen, un archivo que bajó). Lo que
   no aparezca se pregunta, y es una instalación que retoma: **no se pregunta lo que ya está escrito
   en algún lado.**

Después se sigue en el modo que le toque, mirando su sistema guardado.

## Dos sistemas

Su sistema guardado tiene archivos y en esta computadora hay otro que nunca se pasó. **No se mezclan
solos y no se elige por ella.** Mostrale en dos líneas qué tiene cada uno —cuántos archivos y la fecha
del último cambio, y si alguno tiene la instalación cerrada— y preguntá con cuál sigue.

- **Si sigue con el guardado**, la carpeta de la compu queda como estaba y se le deja la marca
  `EN-LA-CUENTA.md`, para que no se vuelva a preguntar.
- **Si sigue con el de la compu**, se sube con `sistema_guardar` **sin** `no_pisar`, después de que
  confirme que lo de la web se reemplaza. Lo reemplazado no se pierde del todo: cada archivo guarda
  su versión anterior.
- **Si quiere juntar los dos**, se hace archivo por archivo, mostrando las diferencias y con su OK en
  cada uno. Nunca se junta en silencio.

## Lo que no hace

- **No lee la computadora desde la web.** Ningún sistema en la web puede abrir archivos de una compu:
  por eso pasar el sistema se hace una vez desde esa compu. Lo que hizo en charlas de Claude, en
  cambio, se trae desde la misma cuenta.
- **FrancOS no lo lee.** Desde Claude, lo guardado lo abre solo la persona, con su licencia. Lo que
  quiera contarle a su acompañamiento sigue yendo por su lado, con su OK en cada envío.
- **Si la licencia se pausa o vence, no se borra nada:** no se puede abrir hasta que vuelva a estar
  activa. Si la persona pide borrar todo, va a la papelera (`sistema_borrar`, sin ruta) y se recupera
  durante 30 días. Si quiere que no quede nada, se borra para siempre (`sistema_borrar` con
  `para_siempre`), después de confirmar que entiende que no vuelve.
- **En modo equipo no cambia nada:** lo del negocio sigue en el Núcleo. Lo guardado en la cuenta es lo
  de la persona, igual que su carpeta.
