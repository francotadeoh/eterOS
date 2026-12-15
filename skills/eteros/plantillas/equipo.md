---
instalacion: equipo          # equipo. Si este archivo existe, la instalación es de un socio de un equipo
nucleo:                      # dónde está el Núcleo: el link o el nombre que se pueda volver a abrir
conexion: pendiente          # conectada | hueco | pendiente. Igual que en negocio.md: nunca conectada sin haber leído
conexion_motivo:             # obligatorio si conexion es "hueco"
conexion_comprobada:         # AAAA-MM-DD del día que leíste algo real del Núcleo
socio:                       # el nombre de esta persona, igual que en la tabla Socios del Núcleo
cuenta:                      # la cuenta con la que la herramienta del Núcleo la reconoce. No se tipea: sale de la herramienta
area:                        # su área, igual que en la tabla Áreas. Vacía = todavía no la dijo
rol:                         # su rol en el negocio, en sus palabras
es_dueno: no                 # sí | no. Se copia del Núcleo: "sí" solo si su cuenta es la que el dueño anotó en `dueno` de Negocio
maquinas: una                # una | varias. Con "varias", en la otra computadora se reconstruye, no se reinstala
frenos_copiados_el:          # AAAA-MM-DD de la última copia de los frenos del Núcleo a frenos.md
actualizado: AAAA-MM-DD
---

# Este socio, en el equipo

> **En Cowork este archivo no se escribe**: lo mismo va a la fila de Socios del Núcleo y a las
> instrucciones del proyecto del área. Ver `referencias/modo-equipo.md`, «En Cowork».
>
> **Punteros, no datos.** Este archivo dice dónde está el negocio y quién es esta persona adentro de
> él. El negocio, los frenos, los objetivos del año, la auditoría de su área y sus procesos **viven en
> el Núcleo**, no acá. Ver `referencias/modo-equipo.md`.

## Dónde está cada cosa

- **El negocio, los socios, los frenos y los objetivos del año:** en el Núcleo. Los escribe el dueño.
- **La auditoría, la línea base y la hoja de ruta de su área:** en el Núcleo, en la fila de su área.
- **Sus procesos:** en el Núcleo, con su área y su nombre, y con qué otras áreas se cruzan. Si el área
  tiene otro dueño, en su subcarpeta adentro del área.
- **En esta computadora:** este archivo, `estado/` y la copia de trabajo de los frenos.

## Cómo quedó la conexión

Una de dos, nunca vacío. **Conectada**, y qué se leyó del Núcleo para comprobarlo. O **hueco**, y por
qué. Con hueco no se guarda nada del negocio en esta computadora: se retoma cuando el Núcleo esté.
