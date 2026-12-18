# Lo que se puede armar después de instalar

> **Este archivo es el dueño único de qué se ofrece armar y con qué.** Las etapas y el orden están en
> `empresa-agentica.md`; cómo se arma cada agente, en `agentes-bien-hechos.md`; cómo se guía a la
> persona, en `guiar-paso-a-paso.md`.

## La regla para ofrecer

**Se ofrece lo que resuelve un proceso del catálogo que hoy depende del dueño**, y que ya tiene un
responsable con nombre. No lo que es posible: lo que su auditoría dice que le falta. Una
recomendación por vez, con el motivo en una línea y lo que cuesta (cuentas, pasos, si se paga).

**Que sepa lo que es posible no es lo mismo que ofrecerle todo.** Si pregunta qué más puede armar, le
mostrás esta tabla entera, marcando lo que le sirve según su auditoría. Si no pregunta, le recomendás
una sola cosa.

## Las posibilidades

| Si la auditoría dice… | Se arma | Con qué | Qué hace la persona |
|---|---|---|---|
| contesta el mismo WhatsApp todo el día, o los clientes esperan respuesta | un asistente de WhatsApp que responde con lo que el negocio sabe y deriva a una persona | `kit-bot-whatsapp`, sobre Kapso | crear la cuenta de Kapso, conectar su número (un inicio de sesión de Facebook) |
| cada cliente necesita que lo acompañen distinto, y hoy lo hace el dueño | el asistente, más la memoria de cada cliente y la base de criterio del negocio | el asistente de arriba + la fuente de verdad + una base de criterio (hoy Supabase y Voyage) | abrir las dos cuentas de la base, con tarjeta y tope |
| la forma de decidir del dueño vive en su cabeza | la base de criterio: lo que el dueño sabe, escrito en unidades cortas que valida él | un archivo en la fuente de verdad primero; la base cuando ya no entra | validar las unidades en tanda |
| las decisiones grandes las piensa solo | una mesa de referentes: el criterio de expertos conocidos aplicado a su caso | `kit-clones-referentes` | nada |
| tiene material de un experto o de su método (clases, libros, videos) y quiere consultarlo | un experto consultable armado con ese material | `brain-clon-skillset`, desde un cuaderno de NotebookLM | conectar su cuenta de Google una vez; es la opción más técnica |
| los testimonios se piden semanas después, o no se piden | que el asistente note cuando un cliente cuenta un logro y en ese momento le pida un testimonio corto, o le avise al dueño para que se lo pida | el asistente de WhatsApp de arriba + un formulario de testimonios | elegir el formulario y aprobar el texto del pedido |
| el equipo le pregunta todo al dueño | un agente en el chat del equipo que conoce el negocio, ordena los pedidos y hace lo que tiene permitido | se arma como objetivo, con las prácticas de `agentes-bien-hechos.md` (todavía no hay kit) | abrir el espacio del equipo (por ejemplo Slack), la cuenta donde corre y una clave de IA con tope |

## El asistente de WhatsApp es el primer agente, y va por etapas

Es la puerta más común a la etapa *Primer agente de cara al cliente*, y **Kapso con el kit es la forma
más rápida de tener uno andando**. Pero el primero es el mínimo que funciona, no el final:

1. **El mínimo:** un asistente con lo que el negocio sabe, que deriva a una persona. Modo prueba con
   el número del dueño, después vivo con su OK.
2. **Cuando crece:** se parte en recepcionista y especialistas (`agentes-bien-hechos.md`, práctica 2).
3. **Cuando el criterio no entra:** se conecta a la base de criterio.
4. **Cuando acompaña:** suma la memoria de cada cliente, desde la fuente de verdad, para que cada
   respuesta sepa con quién habla y en qué etapa está.

**Cada paso es un objetivo aparte**, y se pasa al siguiente cuando el anterior anduvo.

## Cómo se instala cada cosa

- **Los kits se instalan como dice el paso 5 del método**, con la versión fija de su tabla y con el
  OK de la persona: instalar es un freno.
- **`brain-clon-skillset` se instala con su propio instalador**, con el mismo freno: decile qué es,
  de dónde viene (`https://github.com/francotadeoh/brain-clon-skillset`) y qué versión (la
  `0c09520fe8f6ca64782fb008d1f6dfd0d2554fcb`), y con el sí lo instalás vos. Necesita Python en la
  computadora: si falta, es un costo que se dice antes.
- **Lo que solo puede hacer la persona se guía con `guiar-paso-a-paso.md`**: el link exacto a cada
  pantalla, un paso por línea, y vos con el navegador hasta donde llegues.
- **Los precios de cada herramienta se miran en su página el día que se ofrece**, no de memoria:
  cambian. Si tiene un plan gratis para arrancar, se dice primero.
