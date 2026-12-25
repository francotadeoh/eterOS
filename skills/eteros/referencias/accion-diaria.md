# La acción diaria

**Es lo que hace que el plan se mueva cuando la persona no está en Claude.** El método deja un
diagnóstico, objetivos y un primer objetivo con sus cuatro partes. Lo que no puede hacer solo es
que la persona se siente todos los días. Esto sí: **de lunes a jueves le llega por WhatsApp una
acción de 15 minutos** sacada de su propio plan, contesta LISTO, y **el viernes es de reflexión y
ajuste**. Lo manda el asistente de éterOS por WhatsApp; el plan lo arma Claude con ella, acá.

Este archivo es el dueño único de cómo se arma, cómo se guarda y cómo se reajusta ese plan.

## Cuándo se ofrece, y cuándo no

**Solo si tenés las herramientas `accion_diaria_estado`, `accion_diaria_guardar` y
`accion_diaria_pausar`.** Llegan con el conector de éterOS cuando la acción diaria está abierta para
su cuenta. Si no están, no la nombres: ofrecer algo que no le va a llegar es peor que no ofrecerlo.

**Y solo con la auditoría hecha y un objetivo abierto.** Sin `diagnostico.md` (o la auditoría de su
semana, en Emprender) y sin un objetivo en `estado/goals.json`, las acciones salen inventadas, y una
acción inventada es una tarea más de las que ya no hace. Si falta la auditoría, lo que sigue es la
auditoría, no esto.

**Se ofrece una vez**, al cerrar la instalación (paso 8) o al cerrar un objetivo, en dos líneas: qué
es y que se apaga cuando quiera. Si dice que no, no se vuelve a ofrecer en esa charla. Si la pide
ella —*"armemos mi acción diaria"* (la frase del aviso de la versión), *"quiero que me empujes"*,
*"mandame algo todos los días"*—, es esto, aunque no se haya ofrecido antes.

**Si `accion_diaria_guardar` contesta que su licencia no tiene el WhatsApp asociado**, primero
`francos_vincular` (le manda una clave al asistente desde su número) y después se guarda.

## Cómo se arma el plan

**Las acciones salen de su objetivo abierto y de lo que su diagnóstico dejó arriba**, en ese orden.
Nada de acciones genéricas de productividad: cada una tiene que poder rastrearse a una fila de su
catálogo o a una parte de su objetivo.

1. **Entre 8 y 16 acciones**, para dos a cuatro semanas de lunes a jueves. Más que eso es un plan que
   se va a reescribir igual antes de llegar al final.
2. **Cada acción es de 15 minutos, concreta y con un resultado que se ve.** *"Anotá en una lista los
   5 clientes que más te compraron este año"* sirve; *"Trabajá en tu proceso de ventas"* no. La
   prueba: si la persona no puede decir LISTO sin dudar, está mal escrita.
3. **Cada acción lleva su versión chica**, de 5 minutos, para el día que no llega: *"Anotá 1
   cliente"*. Le llega sola a la tarde si no contestó, y en su lugar si lleva dos días trabada.
4. **En orden**: la primera es la de mañana. Lo que depende de otra cosa va después de esa cosa.
5. **Sin datos de nadie más en el texto.** Viaja por WhatsApp: "un cliente", "tu proveedor", nunca un
   nombre ni un número.
6. **Lo que ya abandonó dos o tres veces se parte más chico**, como en el paso 7. El primer día tiene
   que salir.

**Mostrale el plan entero, tal cual va a llegar**, con el proceso (en pocas palabras, va en cada
mensaje), y guardalo con `accion_diaria_guardar` **solo después de su sí en esta charla**. Después
decile en dos líneas cuándo le llega la primera y que responde LISTO cuando la termina.

## El viernes: reflexión y ajuste

**El plan no es estricto: se reajusta con lo que pasó.** El viernes le llega un cierre de semana con
cuántas hizo, su microvictoria y la invitación a escribir acá *«ajustemos mi plan de la semana»*.
Cuando lo escribe (o cuando pide cambiar el plan cualquier otro día):

1. **Leé `accion_diaria_estado`**: qué hizo, qué no, cuándo dijo LISTO y qué le queda.
2. **Preguntale una sola cosa**: *"¿Qué te funcionó esta semana y qué te trabó?"* Lo que conteste
   pesa más que los números.
3. **Reajustá con esta regla, y decí en una línea por qué:**
   - **Si hizo todas o casi todas**: más velocidad. Acciones un poco más grandes, o juntá dos chicas
     en una. La rutina ya le manda dos en un día cuando encadena tres LISTO seguidos; acá se ajusta
     el plan para que ese ritmo tenga de dónde sacar.
   - **Si hizo la mitad**: mismo tamaño, y sacá o mové la que se trabó.
   - **Si hizo poco o nada**: más chico. Partí las que siguen y empezá la semana con la más fácil. No
     es un reto ni una penitencia: un plan que no se hace no sirve, por más correcto que sea.
   - **Si cambió algo del negocio** (un objetivo cerrado, uno nuevo, una prioridad que se movió): el
     plan sigue al objetivo, no al revés. Rearmalo desde el objetivo abierto.
4. **Mostrale el plan nuevo y guardalo con su sí.** Lo hecho no se pierde; se reemplaza lo que viene.

**Si se quedó sin acciones**, el viernes se arma lo que sigue con el mismo criterio. Si el objetivo
se cumplió, primero se cierra el objetivo (el método ya dice cómo) y después se arma el plan del
siguiente.

## Lo que no hace

- **No le escribe por su cuenta a nadie más.** Llega solo a la persona, al WhatsApp de su licencia.
- **No es un control ni una nota.** Los LISTO se cuentan para reajustar, no para juzgar. Nunca le
  digas cuántos días falló como reproche.
- **No se prende sola.** Guardar el plan es con su sí, y se pausa cuando quiera con
  `accion_diaria_pausar` (el plan queda guardado). Si pide parar, se pausa en ese momento, sin
  preguntar por qué.
