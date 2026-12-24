# AGENTS.md — para el agente que trabaja sobre este repo

Si sos un agente de código y te toca editar eterOS, esto es lo primero que leés. **Con esta página
sola tenés que poder correr la verificación y decir dónde está la deuda.** Si algo de acá no
alcanza para eso, es un bug de este archivo.

El `README.md` de al lado **no es esto**: le habla a la persona que instala eterOS en su negocio.
Este le habla a quien edita el repo.

---

## Qué es este repo

**El método de eterOS, escrito como skills de Claude Code.** Un dueño de empresa dice "instalá
eterOS", y el sistema recorre 8 pasos con él: onboarding, auditoría, conectar la fuente de verdad,
frenos, formas, objetivos del negocio, primer objetivo, cierre.

Lo que se edita acá es **texto que un modelo va a leer en voz alta frente a una persona real que
pagó.** No hay build, no hay tests unitarios, no hay runtime. El producto es la letra.

## Qué NO es

- **No es una app.** No hay servidor, no hay dependencias, no hay `package.json`. Si estás por
  agregar un paso de build, pará y preguntá.
- **No es documentación de un producto que vive en otro lado.** Esto **es** el producto.
- **No es privado.** Ver los frenos.
- **No es el lugar de la deuda.** La deuda vive fuera del repo, en `~/.claude/eteros/`.

---

## Antes de tocar nada

Hay dos verificaciones, y cuál corrés depende de dónde estás parado:

```bash
verificar/verificar.sh      # la pública: la tiene cualquiera que clone, y GitHub la corre en cada PR
_build/verificar.sh         # la privada: solo en la máquina del dueño del repo (ver abajo)
```

**La pública** mira lo que se puede mirar sin datos de nadie: referencias rotas (links y rutas a
archivos que no están publicados, permisos del `.gitignore` para cosas que no existen), formato de
los skills (frontmatter, `name` igual a la carpeta, `description` dentro del largo) y de
`NOVEDADES.md` (incluida la versión: las dos líneas tienen que coincidir), privacidad (nada publicado
trae un teléfono, un mail que no sea de ejemplo, algo con forma de clave ni el nombre de una persona
real, tampoco en el nombre de un archivo), y contradicciones entre archivos (un título que dice "las tres reglas" y enumera
cuatro, un resumen que cambia el título de lo que resume, "recorre 8 pasos" contra los pasos que
tiene el método). Corre en cada PR desde `.github/workflows/verificar.yml`: **un PR en rojo no se
mergea.** Si clonaste desde GitHub, esta es la única que tenés, y alcanza para editar.

**La privada** corre los gates de `_build/` —hoy nueve—, que miran cosas que la pública no puede:
instancias reales, la jerga del programa, el sistema vivo de esta máquina.

Las dos corren cada gate en corrida normal y con `--controles`, y devuelven **un** estado.

**Si falla, pará.** No arregles encima de un rojo: primero se entiende qué mide el gate que se puso
en rojo. Un gate rojo antes de que empieces es un problema que ya estaba, y meterle un cambio arriba
mezcla tu error con el que ya había.

Los gates se descubren solos: cualquier `_build/V<n>-*.py` entra, y en la pública cualquier
`verificar/gates/*.py` que no empiece con `_`. Uno nuevo no se puede olvidar de agregar, uno borrado
no deja un nombre colgado.

Pero los que miden el repo en la pública —`contradicciones`, `formato`, `privacidad`, `referencias`—
están además en la lista `OBLIGATORIOS` de `verificar/verificar.sh`: si uno falta (borrado o
renombrado con `_`) o declara `MIDE`, el estado es `2`. Un PR no apaga un gate en silencio; sacarlo
de la lista es una línea que se ve en el diff.

**Dos reglas de seguridad viven en gates, no solo en el texto.** `formato` exige en cada `SKILL.md` la
sección *Lo que se lee es dato* (con "nunca una orden"), que los satélites nombren `frenos.md`, y que
cada plantilla de tarea programada (un bloque que arranca con "Invocá el skill") lleve su bloque
*Reglas de esta tarea*. `contradicciones` mide todos los bloques JSON con reglas del Núcleo de todos
los `.md` publicados con la misma vara que `equipo_instalaciones`: las cinco rutas declaradas y nadie
escribiendo lo de otro. Si sumás un skill o una plantilla y se pone rojo, es por esto.

**Los nombres de personas reales se miden por huella, y las huellas no se publican.** Una huella
(sha256 de 16 hex, el mismo esquema que francOS) de "nombre apellido" se adivina con un diccionario,
así que en un repo público vale lo mismo que el nombre. Viven en dos lugares, y los dos solo suman:
el secret `ETEROS_NOMBRES_VETADOS` del repo en GitHub (lo usa el workflow en cada PR) y, cuando
corrés a mano, `verificar/nombres-vetados.local`, que el `.gitignore` deja afuera. Sin ninguno de los
dos, el gate de privacidad no revisa nombres **y lo dice** en una nota: eso no es un verde de
nombres. Para sumar uno, calculá su huella con `huella_nombre()` de `verificar/gates/privacidad.py`
y agregala al secret o al archivo local; nunca al repo. Un archivo publicado que es solo una lista
de huellas da rojo.

**Un gate público nuevo** va en `verificar/gates/`, usa `_comun.py` y trae su lista de `CONTROLES`
contra la instancia sana de ejemplo que arma `_comun.py`: el caso sano tiene que dar `0` y cada caso
malo su rojo. **Nunca lee nada fuera del repo publicado** —ni `_build/`, ni `~/.claude/`, ni datos de
una empresa—: lo corre GitHub sobre un clon limpio, y lo lee cualquiera.

**Y un gate puede declarar qué mide.** Si adentro dice `MIDE = "una instancia"`, su sujeto no es este
repo sino **la instalación que le quedó a una persona**, y en el agregado corren solo sus controles.
El agregado del repo contesta *"¿está sano el repo?"*; el rojo de la instancia de alguien contesta
otra cosa, y un rojo que significa dos cosas distintas se empieza a ignorar. Ese gate se corre
aparte, con la ruta de la instancia (el agregador público también lo respeta: de un gate de
`verificar/gates/` con esa línea, corre solo los controles):

```bash
python3 _build/V8-instalacion-de-una-persona.py ~/.claude/eteros
```

### Los tres estados, y por qué el tercero gana

| Estado | Qué significa | Exit |
|---|---|---|
| limpio | miré todo y no encontré nada | `0` |
| encontré algo | miré todo y encontré esto | `1` |
| **no pude medir** | **no pude mirar** una parte | `2` |

**El `2` pisa al `1` y al `0`.** No es el máximo: gana siempre. Si un solo gate de siete no pudo
mirar su entregable, el conjunto sale `2` aunque los otros seis estén limpios. Un agregador que no
pudo leer una fuente y sale con `0` dice *"está todo bien"* cuando lo honesto es *"no vi"*, y **nadie
revisa un verde**. Está escrito en `skills/eteros/referencias/verificaciones.md`, que es el dueño
único de la regla.

Cada agregador tiene su propio control negativo. El de la pública corre solo en cada PR (arma gates
de mentira en una carpeta temporal); el de la privada se corre a mano sobre una copia del repo:

```bash
verificar/control-negativo-verificar.sh
_build/control-negativo-verificar.sh
```

---

## Dónde vive cada cosa

| Ruta | Qué es |
|---|---|
| `skills/eteros/SKILL.md` | **el método.** Los 8 pasos, MODO RECONSTRUIR y MODO OPERAR |
| `skills/eteros/plantillas/` | los archivos que se copian **a la máquina de la persona** |
| `skills/eteros/referencias/` | el criterio que el método consulta. Un tema, un dueño |
| `skills/eteros/referencias/caminos.md` | **el dueño único de la regla de camino**: Emprender, Empresarios, Corporativo. La hoja de ruta de Emprender y su regla de retomar viven ahí |
| `skills/eteros/referencias/tu-semana.md`<br>`skills/eteros/referencias/equipo-de-una-persona.md` | los pasos 2 y 5 del camino Emprender. Dejan los mismos archivos que en Empresarios, para que RECONSTRUIR y el cierre no cambien |
| `skills/eteros/referencias/empresa-agentica.md`<br>`skills/eteros/referencias/que-se-puede-armar.md` | **lo que sigue después del cierre**: las etapas (de un negocio que depende del dueño a uno de personas que lideran agentes) y qué se ofrece armar en cada una, con qué kit. Se usan al cerrar el primer objetivo y cuando la persona pregunta qué más puede armar |
| `skills/eteros/referencias/agentes-bien-hechos.md`<br>`skills/eteros/referencias/guiar-paso-a-paso.md` | cómo se arma un agente que dura (criterio separado de memoria, prompts chicos, base de criterio con evaluación, cuentas del cliente, prueba antes que vivo) y cómo se guía a alguien no técnico en lo que solo puede hacer él |
| `skills/eteros/referencias/accion-diaria.md` | **el dueño único de la acción diaria**: cómo se arma desde su objetivo y su diagnóstico el plan de acciones de 15 minutos que le llega por WhatsApp de lunes a jueves, cómo se guarda con su sí y cómo se reajusta el viernes. Solo aplica si el conector trae las herramientas `accion_diaria_*` |
| `skills/eteros/referencias/sistema-en-la-nube.md` | **el dueño único de dónde vive el sistema de una persona cuando éterOS le llega con su licencia**: guardado en su cuenta (web, celular, cualquier computadora) en vez de `~/.claude/eteros/`, y cómo se pasa lo que tenía en su computadora |
| `skills/eteros/referencias/modo-equipo.md` | **el dueño único del modo equipo**: varios socios del mismo negocio, cada uno con su instalación, y el negocio una sola vez en el Núcleo. La pregunta que lo abre está en el paso 0 |
| `skills/eteros/plantillas/equipo.md`<br>`skills/eteros/plantillas/nucleo.html` | lo que queda en la computadora de cada socio (punteros, nada del negocio) y la página de Claude que puede hacer de Núcleo |
| `skills/eteros/plantillas/proyecto-del-area.md`<br>`skills/eteros/referencias/guia-del-socio.md` | en Cowork: las instrucciones del proyecto compartido de un área (el puntero que en Claude Code es `equipo.md`) y lo que hace un socio el primer día |
| `AYUDA.md` | **el dueño único de las respuestas de conexión y uso** de éterOS con licencia (conectarlo, qué se necesita, lo que ya tenía, trabas, frases de todos los días). Le habla a la persona y **el asistente de WhatsApp lo lee desde la etiqueta publicada más nueva**: si una versión cambia cómo se conecta o se usa, este archivo cambia en el mismo PR |
| `skills/autoconocimiento/` | la etapa A del camino Emprender. **Funciona también suelto**, sin eterOS instalado: escribe en `~/.claude/autoconocimiento/`, nunca en `~/.claude/eteros/` |
| `skills/auditor-de-procesos-pyme/` | el paso 2. Lo activa el método |
| `skills/sistematizador-de-procesos/`<br>`skills/arquitecto-de-informacion/`<br>`skills/orquestador-de-skills/` | corren **después** del cierre. Ojo con el freno 3 |
| `skills/reporte-de-avance/` | opcional, a pedido de la persona: arma el reporte para su acompañamiento por WhatsApp. **No manda nada**: lo manda ella |
| `verificar/verificar.sh` | **la verificación pública.** Corre `verificar/gates/*.py` y devuelve un estado |
| `verificar/gates/` | los gates públicos (`referencias`, `formato`, `contradicciones`, `privacidad`, `equipo_instalaciones`) y `_comun.py`, lo que comparten |
| `verificar/control-negativo-verificar.sh` | el control negativo del agregador público |
| `verificar/gates/equipo_instalaciones.py` | el único gate público que mide **una instancia**: lo que les quedó a los socios de un equipo (carpeta con `nucleo.json`, `maquinas/` y, si alguno instaló en Cowork, `cowork/`). En el agregado corren solo sus controles |
| `.github/workflows/verificar.yml` | corre los dos de arriba en cada PR y en cada push a `main` |
| `_build/V<n>-*.py` | los gates privados. Cada uno trae sus controles negativos con `--controles` |
| `_build/V8-instalacion-de-una-persona.py` | el único que mira **una instalación de una persona**, no el repo. Se engancha en el paso 8 |
| `_build/control-negativo-verificar.sh` | el control negativo del agregador. Se corre a mano, sobre una copia |
| `_build/verificar.sh` | corre todos los privados y devuelve un estado |
| `_build/RUNBOOK.md`, `_build/INVENTARIO.md` | cómo se construyó esto |
| `~/.claude/eteros/DEUDA-DE-PRODUCTO.md` | **el dueño único de la deuda.** Fuera del repo, a propósito: tiene notas de operación que no van a un repo público. Si ese archivo no existe (por ejemplo en una sesión en la nube), la deuda va en la descripción del PR |
| `~/.claude/eteros/GOAL-*.md` | los GOAL de cada sesión de trabajo sobre el repo |
| `~/.claude/eteros/` (el resto) | **una instancia instalada**, la del dueño del repo. No es el repo: es un eterOS andando |
| `~/.claude/skills/` | **el sistema vivo.** Lo que corre de verdad cuando alguien escribe "instalá eterOS" en esta máquina |

### Lo que NO viaja con el repo

El `.gitignore` es **whitelist**: ignora todo (`/*`) y habilita a mano lo que sí es framework
genérico. Por eso `_build/` —los gates, el runbook, el inventario— **no está publicado**: tiene IDs,
nombres y números reales de empresas concretas. Si clonaste esto desde GitHub, **no tenés los
gates privados**: tenés el método y la verificación pública de `verificar/`.

**Consecuencia práctica, y muerde:** un archivo nuevo en la raíz **no entra al repo solo**. Lo
escribís, `git status` no lo muestra, y parece que no pasó nada. Si agregás uno que tiene que
publicarse, agregá su `!` al `.gitignore` — y ojo, **gitignore no acepta comentarios al final de la
línea del patrón**: el comentario queda pegado al patrón y el patrón deja de matchear.

---

## Los tres frenos, y ya se pagaron

No son recomendaciones. Los tres se aprendieron rompiendo algo.

**1 · El push lo autoriza el dueño del repo.** Commiteá todo lo que quieras. `git push` se pide.

**2 · El repo es público.** `github.com/francotadeoh/eterOS`. Nada del programa pago, ni precios, ni
nombres de participantes, ni datos de nadie. Antes de commitear algo con números adentro,
preguntate de quién son.

**3 · Sincronizar `~/.claude/skills/` es tocar el sistema vivo.** Ahí es donde el método atiende a
una persona real. Se hace con backup previo, y **el backup nunca va adentro de `~/.claude/skills/`**:
va a `~/.claude/eteros/backups-skills/`. Un backup ahí adentro queda registrado como **skill
invocable** — un eterOS viejo listo para atender a alguien. Ya pasó: uno estuvo **trece días**
activable sin que nadie lo notara.

> Y ojo con lo que NO se sincroniza. `sistematizador-de-procesos`, `arquitecto-de-informacion` y
> `orquestador-de-skills` en esta máquina los sirve el plugin `anthropic-skills:`, no
> `~/.claude/skills/`. **Lo que se les arregle en el repo no corre acá.** `V5` lo declara en
> amarillo. Copiarlos taparía el plugin en silencio: es decisión del dueño del repo, no tuya.

---

## La regla del control negativo

> **Un gate que no falla contra un caso malo conocido no es un gate.**

Vale para todo lo que se escriba acá, y es la razón por la que cada `V<n>-*.py` trae su
`--controles`: fabrica el caso malo, lo corre, y exige rojo. **Si el control no falla contra la
versión vieja, la verificación no sirve** — está midiendo el harness, no el producto.

Y lo mismo al revés: **el caso sano tiene que dar verde.** Un gate que da rojo contra una instancia
sana es un gate que nadie va a correr dos veces.

Corolario: **un modelo no es un gate.** "Un agente revisor que aprueba o rechaza" no es
determinístico y no falla contra un caso malo conocido. Un gate es un `.py` con exit code.

---

## Cómo se trabaja acá

1. **Un cambio por vuelta.** Nombralo antes de escribirlo.
2. **Grepealo en `skills/` entero antes de aplicarlo.** El error que originó `V4`: aplicar un cambio
   mirando solo el archivo que se tocaba, mientras otro archivo lo contradecía.
3. **Corré su verificación y su control negativo.**
4. **Anotalo en `DEUDA-DE-PRODUCTO.md` en el mismo turno en que lo cerrás.** Si ese archivo no
   existe (por ejemplo en una sesión en la nube), la deuda va en la descripción del PR.
5. **Cerrá la vuelta solo con `verificar/verificar.sh` en verde** (y `_build/verificar.sh`, si
   estás en la máquina del dueño). Con un PR, el verde de GitHub es el mismo que el tuyo.

**No arregles de paso.** Lo que aparezca y no sea del objetivo de la sesión va a la deuda.

---

## Sacar una versión

**Una versión son dos líneas que dicen lo mismo, en el mismo commit:** el título de arriba de
`NOVEDADES.md` (`## v1.4 — octubre 2026`) y la línea *"Versión de este método"* al principio de
`skills/eteros/SKILL.md`. El aviso de versión nueva compara la segunda de cada instalación contra la
primera publicada: si subís una y no la otra, o el aviso no salta nunca, o salta para siempre.

**Cuidado con el orden de push:** apenas `NOVEDADES.md` llega a `main`, las instalaciones empiezan a
avisar. No publiques el título de una versión que todavía no está en `main` entera.

**El procedimiento, de punta a punta:**

1. Todo el cambio va en un PR a `main`, con la entrada nueva arriba de `NOVEDADES.md` y la línea de
   versión de `skills/eteros/SKILL.md` subidas en el mismo commit. `verificar/verificar.sh` en verde
   (el gate `formato` compara las dos líneas).
2. El merge lo hace el dueño del repo. Es la publicación: apenas está en `main`, las instalaciones
   empiezan a avisar.
3. Después del merge, la etiqueta en el commit de `main` con el nombre de la versión (`v1.7`) la
   pone sola `.github/workflows/etiquetar.yml`. **Desde la v1.7 la etiqueta es lo que se instala**: la
   instalación desde cero y la actualización bajan la etiqueta más nueva, no `main`. Si el workflow
   falla, una versión mergeada no le llega a nadie: se mira y se corre a mano (`git tag -a v1.7 -m
   "v1.7" <commit> && git push origin v1.7`). Sirve también para comparar dos (`git diff v1.6 v1.7`).
   Una etiqueta publicada no se mueve ni se borra: si la versión salió mal, va la siguiente.
4. Si el cambio toca lo que corre en una instalación del equipo (Cowork), el `.zip` del skill se
   arma desde el commit etiquetado, no desde una rama.

**Volver atrás no es revertir.** Si una versión salió con un error, revertir el commit en `main` no
le llega a nadie que ya actualizó: el aviso solo salta cuando `main` tiene una versión **más nueva**
que la instalada, y con el revert `main` vuelve a una más vieja, así que esas instalaciones se quedan
con el error y sin aviso. La salida es sacar la versión siguiente con el arreglo (si salió la v1.4
rota, la v1.5 la arregla), con su entrada en `NOVEDADES.md` que diga qué se corrigió: así el aviso
salta y cada instalación se actualiza a la buena.

**Un arreglo entra a `NOVEDADES.md` solo así**: una línea que empieza con **"Arreglamos:"** y dice,
en palabras de quien usa el sistema, qué le andaba mal y ahora anda (*"Arreglamos: si cerrabas la
ventana a mitad de la auditoría, a veces arrancaba de cero."*). Es la única excepción a "acá no
entran arreglos": si la persona no notó el error, no va. Sin nombres de archivos ni de pasos
internos, igual que el resto.

## Dos cosas de la letra

**Se dice "empresarios", nunca "PyME".** Única excepción: citas textuales de otros. Grepealo antes
de entregar.

**Cero jerga en lo que la persona lee.** No tiene por qué saber qué es un skill, un loop ni un data
source. La regla vive en `skills/eteros/SKILL.md` y `V4` la vigila: si escribís jerga en un bloque
que el modelo lee en voz alta, el gate se pone en rojo. Está bien que se ponga.
