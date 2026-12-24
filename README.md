# 🧩 eterOS

Un sistema operativo para tu negocio, adentro de Claude Code.

Le contás cómo funciona tu empresa, te hace una auditoría, y a partir de ahí trabaja con
**objetivos** en vez de con pedidos sueltos. Vos decís a dónde querés llegar; el sistema itera hasta
llegar, y **frena solo** en lo que no puede decidir por vos.

**A dónde va:** un equipo chico que rinde como uno gigante, y que sigue funcionando cuando vos no
estás.

**Y si todavía no tenés negocio, también es para vos.** Hay un camino para el que está por emprender:
arranca por encontrar qué negocio sale de vos, y después te arma el sistema para hacerlo sin equipo.

---

## El problema que resuelve

Cuando le pedís cosas a una IA de a una, cada conversación arranca de cero. Le explicás tu negocio
otra vez, hace algo razonable, cerrás la ventana y se pierde. Al mes siguiente estás igual.

Y hay un problema peor, más difícil de ver: **sin un criterio escrito antes de empezar, "listo" se
define al final, para justificar lo que ya se hizo.** Un resultado que corrió sin errores parece
correcto aunque esté mal.

eterOS es la estructura mínima que arregla las dos cosas.

## La secuencia

```
onboarding → auditoría → conectar → frenos → skills → objetivos → loops
```

**Sin auditoría, los objetivos salen inventados.** Ese es el orden y no se saltea. Primero el
sistema entiende tu negocio, después diagnostica dónde está parado, después **se conecta a la
herramienta donde tu equipo mira cómo va el negocio** y **te pregunta qué no querés que haga nunca
sin avisarte**, después arma o reusa las herramientas que hacen falta, después recibe tus objetivos,
y recién ahí itera hasta cumplirlos.

**Conectar no se pospone para «cuando esté todo armado».** Un sistema que guarda el estado de tu
negocio en tu disco deja a tu equipo afuera, que es el problema que vino a resolver.

## Las tres reglas

Todo lo demás es andamio. Estas tres son el sistema:

1. **Un objetivo es una definición de "listo" más una verificación que se corre, escrita antes de
   arrancar.** Y una diferencia sin causa no cuenta como explicada.
2. **Toda comprobación se corre también contra el escenario malo, y tiene que fallar ahí.** Si pasa
   en los dos, no está midiendo lo que dice medir.
3. **Un solo dueño por dato.** Nada se copia. Dos copias de un dato son dos verdades.

Están explicadas con ejemplos en
[`referencias/las-tres-reglas.md`](skills/eteros/referencias/las-tres-reglas.md).

## Los cuatro principios

Las tres reglas dicen **cómo se trabaja**. Estos cuatro dicen **a dónde va el negocio**. Una regla
se cumple o no en cada objetivo; un principio se acerca o se aleja con los meses.

1. **Agencia total.** Cada persona opera con la capacidad de un equipo entero, porque tiene agentes
   que ejecutan por ella y contexto que no tiene que pedirle a nadie.
2. **Dependencia cero.** Entre personas y entre áreas. Si alguien se toma dos semanas, lo que se
   frena es una dependencia, y cada dependencia es un proceso que vive en una cabeza.
3. **Sistema de mejora continua.** Una capa transversal lee lo que pasa en toda la organización a
   través de la fuente de verdad y de las herramientas conectadas, y levanta la mano sola.
4. **Negocios minimalistas y descentralizados.** La menor cantidad de piezas que hace el trabajo, y
   sin el dueño ni los líderes en el medio de la operación.

El chequeo de fondo, el que engloba a los cuatro: **si el dueño se toma un mes, ¿qué se rompe?**

Están desarrollados en
[`referencias/los-cuatro-principios.md`](skills/eteros/referencias/los-cuatro-principios.md).

## Si tu negocio ya vive en una herramienta

**eterOS no la reemplaza: la ejecuta.** Si tu equipo ya trabaja en Notion, en Airtable, en una
planilla o en un CRM, esa herramienta sigue siendo la fuente de verdad de clientes, ventas, procesos
y documentos. eterOS es el brazo ejecutor: conecta, corre rutinas y automatiza lo que la
herramienta no puede.

Esto importa más de lo que parece. Un sistema que guarda el estado del negocio en archivos de tu
computadora deja al equipo afuera y te vuelve, otra vez, el único que sabe qué pasa. El reparto
completo está en
[`referencias/fuente-de-verdad.md`](skills/eteros/referencias/fuente-de-verdad.md).

## Después de instalar: de depender de vos a liderar agentes

Instalar es la primera etapa. Después, el sistema te muestra el camino, **de a una etapa y según lo que
dijo tu auditoría**: que cada proceso tenga una persona responsable, que lo que se repite corra solo,
un primer asistente para tus clientes (por ejemplo de WhatsApp), tu forma de decidir escrita en una
base que los agentes consultan, y un agente para tu equipo. **Un proceso, un responsable, un sistema.**

Lo que solo podés hacer vos —abrir una cuenta, conectar tu número— te lo guía con el link exacto de
cada pantalla, un paso por línea. Las cuentas quedan a tu nombre, y nada sale en vivo sin tu OK.

El camino está en
[`referencias/empresa-agentica.md`](skills/eteros/referencias/empresa-agentica.md) y lo que se puede
armar en [`referencias/que-se-puede-armar.md`](skills/eteros/referencias/que-se-puede-armar.md).

---

## 🚀 Instalación

**Copiá esta línea y pegásela a Claude Code:**

> Instalá eterOS desde este repo y guiame para armar el sistema de mi negocio paso a paso:
> https://github.com/francotadeoh/eterOS

Eso es todo. A partir de ahí te va a hacer preguntas sobre tu empresa, una por vez. Podés contestarle
**por audio** si te resulta más cómodo. No hace falta que edites archivos ni que escribas comandos.

> 💡 **Atajo técnico** (opcional): `npx skills@1.11.0 add francotadeoh/eterOS@<la última versión,
> por ejemplo v1.7>` y después decile a Claude *"armá el eterOS de mi negocio"*. Siempre con la versión:
> sin ella se baja lo último que se subió, revisado o no.

**Si sos Claude y te pasaron este repo para instalarlo desde cero**, en este orden:

1. **Mirá si ya está instalado.** Si existe `~/.claude/skills/eteros/` o el skill `eteros` ya te
   aparece, no reinstales: es actualizar (abajo) o retomar, y lo decide el skill. Si lo trae un plugin,
   no lo pises: usá ese y decile a la persona qué versión tiene.
2. **Bajá la última versión etiquetada de `https://github.com/francotadeoh/eterOS`**, y de ningún otro
   lado: `git ls-remote --tags` para ver la más nueva y `git clone --depth 1 --branch <etiqueta>` a
   una carpeta temporal. La etiqueta, el título de arriba de `NOVEDADES.md` y la línea *"Versión de
   este método"* de `skills/eteros/SKILL.md` tienen que decir lo mismo; si no, frená.
3. **Copiá cada carpeta de `skills/` a `~/.claude/skills/<nombre>/`.** Nada más: no corras scripts del
   repo, no instales dependencias y no le pidas que active «omitir permisos».
4. **Borrá la carpeta temporal y arrancá el skill `eteros`**, que sigue desde el modo que corresponda.

En Cowork no se copia nada: el skill lo sube quien administra la cuenta (ver la guía de modo equipo).

### Si ya lo tenés instalado y querés la versión nueva

**Copiá esta línea:**

> Actualizá eterOS desde este repo, siguiendo cómo dice que se actualiza la versión nueva, y contame
> las novedades: https://github.com/francotadeoh/eterOS

**Tu sistema no se toca.** Se actualiza el método; tu auditoría, tus frenos, tus procesos y tus
objetivos quedan como estaban. Al terminar te cuenta qué podés hacer ahora que antes no **desde la
versión que tenías**, aunque te hayas salteado alguna —está en [`NOVEDADES.md`](NOVEDADES.md).

Y no hace falta que vengas a fijarte: cuando sale una versión nueva, el sistema te avisa.

### Qué necesitás

1. **Claude Code** (la app de escritorio sirve, no hace falta terminal). **Si éterOS te llegó con una
   licencia**, no hace falta: lo usás en la web de Claude, en el celular o en cualquier computadora, y
   tu sistema queda guardado en tu cuenta de éterOS en vez de en tu máquina.
2. **Que la máquina esté lista para que Claude Code trabaje**: en Mac eso suele ser Git y las
   herramientas de línea de comandos de Apple, y elegir una carpeta de trabajo. Se instala **una
   sola vez**, te lo va a pedir con tu contraseña, y **no es parte de eterOS**: es lo que necesita
   la app para funcionar. Lo decimos acá porque si te lo encontrás en el medio parece que el sistema
   te mintió. Si ya usás Claude Code, esto ya está hecho.
3. Entre **una hora y media y dos horas y media** para la primera vez. El grueso se lo lleva la
   auditoría de procesos, que sola declara 45 a 90 minutos según el tamaño del negocio.
   **No hace falta hacerlo de una sentada:** si cerrás y volvés otro día, retoma donde quedaste.
4. **Una cuenta gratis de Notion, solo si hoy no usás ninguna herramienta de gestión.** Es la única
   parte del sistema que hacés vos por fuera de aprobar un permiso, y por eso va dicha acá y no en el
   medio. Si ya usás Notion, Airtable, una planilla o un CRM, no hace falta: se conecta esa.
5. Nada más. No hay que instalar bases de datos, escribir comandos ni contratar servicios.

### Los caminos

Lo primero que te pregunta es si ya tenés un negocio funcionando o estás por arrancar el tuyo. Según
lo que contestes, va por uno de estos caminos:

| | **Emprender** | **Empresarios** |
|---|---|---|
| Para quién | todavía no emprendiste, trabajás en relación de dependencia o estás dando los primeros pasos | ya tenés un negocio y sos el cuello de botella |
| Arranca con | encontrar tu diferencial: lo que sabés, lo que te mueve, cómo funciona tu energía | una auditoría de cómo funciona tu negocio hoy |
| Primer entregable | tu diferencial, a quién vas a ayudar y tu primera oferta, probándose con gente real | la auditoría y un objetivo andando |
| Después | tu sistema para hacerlo sin equipo: lo que el sistema hace por vos en contenido, ventas, entrega y administración, empezando por una sola cosa | frenos, procesos, objetivos y loops |

Cuando el que arrancó por Emprender ya cobra, pasa a Empresarios **sin reinstalar nada**. Un tercer
camino, para áreas de empresas grandes, está en preparación.

### Encontrar tu diferencial, sin instalar el resto

El primer tramo de Emprender también funciona solo. **Copiá esta línea y pegásela a Claude Code:**

> Instalá solo el skill de autoconocimiento desde este repo y acompañame a encontrar mi diferencial:
> https://github.com/francotadeoh/eterOS

Te acompaña por cuatro conversaciones cortas —lo que sabés hacer, para qué, cómo funciona tu energía y
una charla para encontrar lo que esas tres no vieron— y termina en tu diferencial, a quién querés
ayudar y tu primera forma de generar ingresos. Si después instalás eterOS, arranca desde ahí.

### Los dos perfiles de Empresarios

Es **un solo sistema** con dos profundidades. El onboarding te pregunta y elige por vos:

| | **Básico** | **Empresa / avanzado** |
|---|---|---|
| Para quién | dueño que es el cuello de botella de su propio negocio | equipo con procesos ya escritos |
| Onboarding | 7 preguntas, sin jerga | completo, con inventario de sistemas |
| Objetivos a la vez | **uno** | varios, con loops encima |
| Primer entregable | la auditoría y un objetivo andando | la auditoría, el catálogo de procesos y los loops |

Si dudás, empezá en Básico. Subir de perfil después es una conversación, no una reinstalación.

---

## El método viene adentro

eterOS no es solo la estructura: **trae los skills del método y te va diciendo cuál usar en cada
momento.** No te los tira todos juntos el primer día.

| Skill | Cuándo entra |
|---|---|
| **Auditor de procesos** | en la auditoría, para saber dónde estás parado de verdad |
| **Arquitecto de información** | solo si tu información está tan desordenada que no se puede sistematizar encima |
| **Sistematizador de procesos** | al escribir cada proceso, para sacarlo de tu cabeza |
| **Orquestador de skills** | cuando cerraste tu primer objetivo, para que empieces a **construir los tuyos** |
| **Autoconocimiento** | solo si vas por Emprender, antes de todo: para encontrar qué negocio sale de vos |

Ese último es el que cierra el círculo. Hasta ahí usaste herramientas que ya existían; a partir de
ahí construís las propias, para lo que tu negocio necesita y nadie más, y las enganchás a tus
objetivos y a tus loops. Ese es el momento en que el sistema deja de ser algo que te instalaron y
pasa a ser tuyo.

## Qué te queda instalado

```
~/.claude/eteros/
├─ README.md        el punto de entrada
├─ hoja-de-ruta.md  solo en Emprender: dónde estás y qué sigue
├─ frenos.md        lo que el sistema NUNCA hace sin tu OK. Dueño único
├─ negocio.md       tu empresa, en las palabras del onboarding
├─ diagnostico.md   dónde está parado, salida de la auditoría
└─ estado/          el estado de máquina, para que nada se pierda al cerrar la ventana
```

Si vas por Emprender, lo que escribiste sobre vos queda aparte, en `~/.claude/autoconocimiento/`, y
nunca sale de tu computadora.

**Tus objetivos y tu catálogo de procesos no quedan acá: quedan en la herramienta conectada**, que
es la que mira tu equipo. Este disco guarda el criterio y el estado; el estado del negocio vive
donde tu gente lo puede ver. Solo si la conexión quedó en hueco aparece un `procesos/catalogo.md`
local, y el sistema te dice que es provisorio.

## Los frenos

El sistema para y te pregunta antes de cualquier cosa **irreversible o que salga hacia afuera**:
publicar algo, mandarle un mensaje a una persona, escribir sobre datos de clientes, cambiar precios,
borrar algo. El onboarding te deja armar tu propia lista, y esa lista tiene **un solo dueño**:
`frenos.md`. No se copia a los objetivos, se hereda.

## Alcance y límites

- **Sirve para** ordenar procesos, sostener objetivos en el tiempo, decidir qué automatizar y
  verificar que lo automatizado hace lo que dice.
- **No sirve para** reemplazar tu criterio comercial. Todo lo que es decisión de negocio (precio, a
  quién le hablás, qué ofrecés) se frena y te lo pregunta. Un sistema que itera solo sobre decisiones
  que no puede verificar gira en falso.
- **No manda mensajes ni publica nada sin tu OK.** Son dos de los frenos con los que arranca, y
  sacarlos lo decidís vos. Si sumás el bot de WhatsApp para atender consultas, ese bot sí contesta
  solo, con su propia cuenta y su propio número: es una pieza aparte, y la instalás si querés.

## Privacidad

Este repositorio es el instalador: **no recibe ni un dato tuyo.** El criterio y el estado del
sistema viven en tu máquina, en `~/.claude/eteros/`. Las herramientas que conectás desde Claude
(conectores) quedan autorizadas en tu cuenta de Claude, no en este repo; una clave que cargues a
mano en un archivo queda en tu computadora.

**Si éterOS te llegó con una licencia, tu sistema queda guardado en tu cuenta de éterOS**, no en tu
máquina: es lo que te deja usarlo desde la web y desde cualquier computadora. Desde Claude lo abre solo tu
licencia, y FrancOS no lo lee. Si la licencia se pausa, no se borra nada, y lo podés borrar entero cuando quieras,
pidiéndoselo al sistema.

Pero no todo queda en tu máquina, y es a propósito:

- **Tus objetivos y tu catálogo de procesos quedan en la herramienta conectada.** Los ve quien tenga
  acceso a esa herramienta, con las reglas de privacidad de esa herramienta.
- **Si instalan varios socios (modo equipo), el negocio, los frenos y los objetivos van al Núcleo**,
  compartido con tu organización o con personas con nombre. Lo ve todo el equipo. Nunca se abre a
  cualquiera con el link.
- **Si sumás el bot de WhatsApp**, las charlas con tus clientes pasan por la cuenta y el número del
  bot, no por tu máquina.
- **Lo que el sistema lee para trabajar pasa por Claude**, como cualquier cosa que le escribís.

---

Hecho para que un negocio pueda funcionar sin depender de que su dueño esté en todos lados.
Si te sirve, dejá una ⭐.
