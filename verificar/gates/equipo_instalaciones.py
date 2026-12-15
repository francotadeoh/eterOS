#!/usr/bin/env python3
"""Modo equipo: que varias instalaciones de un mismo negocio terminen con UN solo negocio.

MIDE una instancia, no este repo: el sujeto es lo que les quedó a los socios de un equipo
después de instalar. En el agregado del repo corren solo sus controles; contra una instancia
real se corre aparte:

    python3 verificar/gates/equipo_instalaciones.py <carpeta>

<carpeta> tiene esta forma (los nombres de las máquinas son libres):

    <carpeta>/nucleo.json            lo que había en el Núcleo al terminar, exportado
    <carpeta>/maquinas/<socio-a>/     la carpeta ~/.claude/eteros/ de cada instalación en Claude Code
    <carpeta>/maquinas/<socio-b>/
    <carpeta>/cowork/<socio-c>/       lo que una sesión de Cowork dejó en su carpeta (opcional)

Un socio que instala en Cowork no tiene carpeta que sobreviva a la sesión: su rastro vive en su
fila de Socios del Núcleo, con entorno "cowork". Puede no haber maquinas/ si todo el equipo usa
Cowork.

nucleo.json es un objeto con una lista por tabla del Núcleo (ver
skills/eteros/referencias/modo-equipo.md, «Qué hay en el Núcleo»):

    {"negocio": [...], "socios": [...], "frenos": [...], "objetivos": [...],
     "areas": [...], "procesos": [...],
     "acceso": {"compartido": "organizacion", "reglas": [...]}}

acceso dice quién puede ver el Núcleo y, si la herramienta tiene reglas por fila (la página de
Claude las tiene), cuáles son, tal como las devuelve la herramienta.

Qué mira, y por qué cada cosa es un rojo:
  - en el Núcleo hay UN negocio, UNA lista de frenos y UNOS objetivos del negocio. Dos son
    dos verdades sobre lo mismo: la regla 3 fallando en el lugar más caro.
  - ninguna máquina tiene negocio.md, diagnostico.md, objetivos del negocio ni procesos/:
    en modo equipo el disco guarda punteros y estado de máquina, nada más (control 1).
  - una máquina con el Núcleo en hueco tampoco los tiene: el hueco se declara, no se tapa
    guardando el negocio en el disco como si fuera la fuente (control 2).
  - cada socio conectado tiene su área en el Núcleo con él como dueño y su auditoría adentro,
    y la última escritura de esa área es suya (control 4: nadie pisa la auditoría de otro).
  - con dos áreas o más, al menos un proceso marca de qué otra área depende o a cuál impacta.
  - un socio en Cowork tiene en su fila del Núcleo dónde quedó (paso y fecha), y no dejó nada en
    la carpeta de la sesión: si no, la sesión siguiente arranca de cero (control 5).
  - el Núcleo no está abierto a cualquiera con el link, y ninguna regla deja escribir a quien
    solo puede ver: quien no tiene acceso no ve ni cambia nada (control 6).
  - lo que es de todos (negocio, frenos, objetivos) lo escribe solo el dueño: ninguna regla lo
    abre a otro nivel que owner, y su escrito_por está y es el socio marcado como dueño. Un área
    solo se escribe con {self} o self; una tabla de procesos, con {self}, self u owner; la lista
    de socios, con owner, self o {self}: ninguna regla deja escribir lo de otro. Una ruta con / adelante cuenta igual (control 6).

El control 3 (quien no es de la organización no recibe los skills) no se puede mirar desde
archivos: es una prueba en la organización, y se anota aparte.
"""

import json
import os
import re
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import ENCONTRE, LIMPIO, NO_PUDE, NOMBRE_ESTADO, peor  # noqa: E402

MIDE = "una instancia"

TABLAS = ("negocio", "socios", "frenos", "objetivos", "areas", "procesos")
UNA_SOLA = ("negocio", "frenos", "objetivos")
# Lo que en modo equipo NO puede estar en el disco de nadie.
PROHIBIDOS_EN_DISCO = (
    "negocio.md", "diagnostico.md", "objetivos-del-negocio.md", "linea-base.md", "procesos",
)
CAMPOS_EQUIPO = ("instalacion", "nucleo", "conexion", "socio", "area", "rol")
# El paso que sigue de una instalación en Cowork, con los nombres de «En Cowork» en modo-equipo.md.
PASOS_COWORK = ("area", "frenos", "auditoria", "procesos", "hoja_de_ruta", "operar")
COMPARTIDO_OK = ("privado", "personas", "organizacion")
NIVELES = ("view", "interact", "admin", "owner", "self")
# Lo que es de todos: lo escribe solo el dueño del negocio (en las reglas, «owner»).
DE_TODOS = ("nucleo", "negocio", "frenos", "objetivos")
# R5-H-04: lista BLANCA de las rutas que el método declara. Una regla con write sobre cualquier otra
# ruta (un comodín, "**", "", "{doc}", "./areas", "areas/{otro}/{self}") no la entiende nadie y puede
# abrir de más: es un hallazgo, no un verde.
RUTAS_CONOCIDAS = ("nucleo", "negocio", "frenos", "objetivos", "socios", "socios/{self}", "areas",
                   "areas/{self}", "procesos", "procesos/{self}")


def _frontmatter(texto):
    lineas = texto.splitlines()
    if not lineas or lineas[0].strip() != "---":
        return None
    try:
        fin = next(i for i in range(1, len(lineas)) if lineas[i].strip() == "---")
    except StopIteration:
        return None
    campos = {}
    for linea in lineas[1:fin]:
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*?)\s*(?:#.*)?$", linea)
        if m:
            campos[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return campos


def _medir_maquina(nombre, ruta):
    estado, hallazgos = LIMPIO, []
    for prohibido in PROHIBIDOS_EN_DISCO:
        if os.path.exists(os.path.join(ruta, prohibido)):
            estado = ENCONTRE
            hallazgos.append(f"{nombre}: tiene {prohibido} en el disco (en modo equipo vive en el Núcleo)")
    p = os.path.join(ruta, "equipo.md")
    if not os.path.isfile(p):
        return ENCONTRE, hallazgos + [f"{nombre}: no tiene equipo.md (los punteros al Núcleo)"], None
    try:
        with open(p, encoding="utf-8") as f:
            fm = _frontmatter(f.read())
    except (OSError, UnicodeDecodeError):
        return NO_PUDE, hallazgos + [f"{nombre}: no pude leer equipo.md"], None
    if fm is None:
        return ENCONTRE, hallazgos + [f"{nombre}: equipo.md sin frontmatter"], None
    faltan = [c for c in CAMPOS_EQUIPO if c not in fm]
    if faltan:
        estado = ENCONTRE
        hallazgos.append(f"{nombre}: a equipo.md le faltan campos: {', '.join(faltan)}")
    if fm.get("instalacion") != "equipo":
        estado = ENCONTRE
        hallazgos.append(f"{nombre}: equipo.md no dice instalacion: equipo")
    conexion = fm.get("conexion", "")
    if conexion == "conectada":
        if not fm.get("conexion_comprobada"):
            estado = ENCONTRE
            hallazgos.append(f"{nombre}: dice conectada sin fecha de comprobada (conectada sin haber leído)")
        if not fm.get("socio") or not fm.get("area"):
            estado = ENCONTRE
            hallazgos.append(f"{nombre}: conectada pero sin socio o sin área")
    elif conexion == "hueco":
        if not fm.get("conexion_motivo"):
            estado = ENCONTRE
            hallazgos.append(f"{nombre}: hueco sin motivo")
    else:
        estado = ENCONTRE
        hallazgos.append(f"{nombre}: conexion es «{conexion}»; tiene que ser conectada o hueco")
    return estado, hallazgos, fm


def _hay(valor):
    """La auditoría puede venir como texto, lista o tabla: cuenta si tiene algo adentro."""
    if isinstance(valor, str):
        return bool(valor.strip())
    return bool(valor)


def _texto(valor):
    return (valor or "").strip().lower() if isinstance(valor, str) else ""


# es_dueno llega como lo escribió quien instaló (plantillas/equipo.md dice «sí | no») o como un
# booleano si la herramienta lo guardó así. Las dos formas valen; «no» no es un dueño.
SI_DUENO = ("sí", "si", "yes", "true")
NO_DUENO = ("no", "false")


def _es_dueno(valor):
    """True si es el dueño, False si no lo es, None si el valor no dice ni una cosa ni la otra."""
    if isinstance(valor, bool):
        return valor
    texto = _texto(valor)
    if texto in SI_DUENO:
        return True
    if texto in NO_DUENO or valor is None:
        return False
    return None


def _subcarpetas(area):
    """Las subcarpetas de un área, por socio: una por cada socio que trabaja adentro sin ser su dueño."""
    subs = area.get("subcarpetas")
    if not isinstance(subs, list):
        return {}
    return {_texto(x.get("socio")): x for x in subs if isinstance(x, dict) and _texto(x.get("socio"))}


def _medir_nucleo(nucleo, conectadas):
    estado, hallazgos = LIMPIO, []
    for t in TABLAS:
        if not isinstance(nucleo.get(t), list):
            return NO_PUDE, [f"el Núcleo exportado no tiene la tabla {t}"]
    for t in UNA_SOLA:
        n = len(nucleo[t])
        if n != 1:
            estado = ENCONTRE
            hallazgos.append(f"el Núcleo tiene {n} de «{t}»: tiene que haber exactamente uno")
    socios = {_texto(s.get("socio")): s for s in nucleo["socios"]}
    duenos = []
    for s in nucleo["socios"]:
        es = _es_dueno(s.get("es_dueno"))
        if es is None:
            estado = ENCONTRE
            hallazgos.append(f"el socio «{s.get('socio')}» tiene es_dueno «{s.get('es_dueno')}»: "
                             "tiene que ser sí o no")
        elif es:
            duenos.append(s)
    if len(duenos) != 1:
        estado = ENCONTRE
        hallazgos.append(f"hay {len(duenos)} socios marcados como dueño: tiene que haber uno")
    else:
        dueno = _texto(duenos[0].get("socio"))
        # Decisión 6 (R6-A-01): es_dueno lo marca solo el responsable. Cada socio escribe su propia
        # fila de Socios, así que un es_dueno ahí no alcanza: tiene que coincidir con el dueño que
        # anotó el responsable en Negocio, que solo escribe él.
        anotado = _texto(nucleo["negocio"][0].get("dueno")) if len(nucleo["negocio"]) == 1 else ""
        if not anotado:
            estado = ENCONTRE
            hallazgos.append("Negocio no dice quién es el dueño (dueno): es_dueno de una fila de Socios "
                             "no alcanza, porque esa fila la escribe cada socio")
        elif anotado != dueno:
            estado = ENCONTRE
            hallazgos.append(f"el socio marcado como dueño («{duenos[0].get('socio')}») no es el que anotó "
                             f"el responsable en Negocio («{nucleo['negocio'][0].get('dueno')}»)")
        for t in UNA_SOLA:
            for fila in nucleo[t]:
                if not _texto(fila.get("escrito_por")):
                    estado = ENCONTRE
                    hallazgos.append(f"«{t}» no dice quién lo escribió (escrito_por): no se puede ver "
                                     "que lo escribió el dueño (control 6)")
                elif _texto(fila.get("escrito_por")) != dueno:
                    estado = ENCONTRE
                    hallazgos.append(f"«{t}» lo escribió «{fila.get('escrito_por')}», que no es el dueño: "
                                     "lo que es de todos lo escribe solo el dueño (control 6)")
    areas = {}
    for a in nucleo["areas"]:
        nombre = _texto(a.get("area"))
        if nombre in areas:
            estado = ENCONTRE
            hallazgos.append(f"el área «{a.get('area')}» está dos veces en el Núcleo")
        areas[nombre] = a
        if _texto(a.get("escrito_por")) != _texto(a.get("dueno")):
            estado = ENCONTRE
            hallazgos.append(
                f"el área «{a.get('area')}» la escribió «{a.get('escrito_por')}» y su dueño es "
                f"«{a.get('dueno')}»: alguien pisó la auditoría de otro")
    for nombre, fm in conectadas:
        socio, area = _texto(fm.get("socio")), _texto(fm.get("area"))
        if socio not in socios:
            estado = ENCONTRE
            hallazgos.append(f"{nombre}: el socio «{fm.get('socio')}» no está en la lista de socios del Núcleo")
        a = areas.get(area)
        if a is None:
            estado = ENCONTRE
            hallazgos.append(f"{nombre}: su área «{fm.get('area')}» no está en el Núcleo")
            continue
        if _texto(a.get("dueno")) != socio:
            # Decisión 9 (R6-H-04): el que trabaja adentro de un área ajena escribe en su subcarpeta.
            sub = _subcarpetas(a).get(socio)
            if sub is None:
                estado = ENCONTRE
                hallazgos.append(f"{nombre}: el área «{fm.get('area')}» tiene otro dueño y este socio no "
                                 "tiene su subcarpeta adentro: no tiene dónde escribir lo suyo")
            elif _texto(sub.get("escrito_por")) != socio:
                estado = ENCONTRE
                hallazgos.append(f"{nombre}: su subcarpeta en «{fm.get('area')}» la escribió "
                                 f"«{sub.get('escrito_por')}»: alguien pisó lo de otro")
        if not _hay(a.get("auditoria")):
            estado = ENCONTRE
            hallazgos.append(f"{nombre}: la auditoría del área «{fm.get('area')}» no está en el Núcleo")
    for p in nucleo["procesos"]:
        if _texto(p.get("area")) not in areas:
            estado = ENCONTRE
            hallazgos.append(f"el proceso «{p.get('proceso')}» es de un área que no existe: «{p.get('area')}»")
        if not _texto(p.get("dueno")):
            estado = ENCONTRE
            hallazgos.append(f"el proceso «{p.get('proceso')}» no tiene dueño")
        else:
            a = areas.get(_texto(p.get("area")))
            if a is not None and _texto(p.get("dueno")) != _texto(a.get("dueno")) \
                    and _texto(p.get("dueno")) not in _subcarpetas(a):
                estado = ENCONTRE
                hallazgos.append(f"el proceso «{p.get('proceso')}» es de «{p.get('dueno')}», que no es "
                                 f"dueño de «{p.get('area')}» ni tiene subcarpeta ahí")
    if len(areas) >= 2:
        cruces = 0
        for p in nucleo["procesos"]:
            propia = _texto(p.get("area"))
            for campo in ("depende_de", "impacta_a"):
                for otra in p.get(campo) or []:
                    if _texto(otra) in areas and _texto(otra) != propia:
                        cruces += 1
        if cruces == 0:
            estado = ENCONTRE
            hallazgos.append("hay varias áreas y ningún proceso marca de qué otra depende ni a cuál impacta")
    return estado, hallazgos


def _medir_cowork(fila):
    """Un socio que instaló en Cowork: su rastro tiene que estar en su fila del Núcleo."""
    nombre = f"{fila.get('socio')} (Cowork)"
    estado, hallazgos = LIMPIO, []
    conexion = fila.get("conexion", "")
    if conexion == "conectada":
        if not fila.get("conexion_comprobada"):
            estado = ENCONTRE
            hallazgos.append(f"{nombre}: dice conectada sin fecha de comprobada (conectada sin haber leído)")
        if not _texto(fila.get("area")):
            estado = ENCONTRE
            hallazgos.append(f"{nombre}: conectado pero sin área")
    elif conexion == "hueco":
        if not fila.get("conexion_motivo"):
            estado = ENCONTRE
            hallazgos.append(f"{nombre}: hueco sin motivo")
    else:
        estado = ENCONTRE
        hallazgos.append(f"{nombre}: conexion es «{conexion}»; tiene que ser conectada o hueco")
    rastro = fila.get("estado")
    if not isinstance(rastro, dict) or not _texto(rastro.get("paso")) or not rastro.get("actualizado"):
        estado = ENCONTRE
        hallazgos.append(f"{nombre}: su fila no dice en qué paso quedó ni cuándo: "
                         "la próxima sesión de Cowork arranca de cero (control 5)")
    elif _texto(rastro.get("paso")) not in PASOS_COWORK:
        estado = ENCONTRE
        hallazgos.append(f"{nombre}: el paso «{rastro.get('paso')}» no es uno de {', '.join(PASOS_COWORK)}")
    return estado, hallazgos


RUTAS_OBLIGATORIAS = ("nucleo", "socios", "socios/{self}", "areas", "areas/{self}")


def _medir_acceso(nucleo):
    acceso = nucleo.get("acceso")
    if not isinstance(acceso, dict):
        return NO_PUDE, ["el Núcleo exportado no dice quién puede verlo: no puedo mirar el control 6"]
    estado, hallazgos = LIMPIO, []
    compartido = _texto(acceso.get("compartido"))
    if compartido == "publico":
        estado = ENCONTRE
        hallazgos.append("el Núcleo está abierto a cualquiera con el link: quien no es del equipo lo ve (control 6)")
    elif compartido not in COMPARTIDO_OK:
        return NO_PUDE, [f"no sé qué quiere decir compartido «{acceso.get('compartido')}»"]
    reglas = acceso.get("reglas")
    if reglas is None:
        return estado, hallazgos
    if not isinstance(reglas, list):
        return NO_PUDE, hallazgos + ["las reglas del Núcleo no vienen como lista"]
    # R6-H-01: una herramienta con reglas por fila que no declara una de las cinco rutas del método deja
    # esa ruta con lo de fábrica, igual que una regla sin `write`. Antes, dejar afuera la regla entera
    # (o mandar la lista vacía) daba verde.
    declaradas = {str(r.get("path", "")).strip().lstrip("/").lower() for r in reglas if isinstance(r, dict)}
    for falta in RUTAS_OBLIGATORIAS:
        if falta not in declaradas:
            estado = ENCONTRE
            hallazgos.append(f"las reglas no declaran «{falta}»: esa ruta queda con lo de fábrica (control 6)")
    for r in reglas:
        if not isinstance(r, dict):
            return NO_PUDE, hallazgos + [f"una regla del Núcleo no es un objeto: {r!r}"]
        camino = r.get("path", "?")
        for campo in ("read", "write"):
            nivel = r.get(campo)
            if nivel is None and "{" not in camino:
                estado = ENCONTRE
                hallazgos.append(f"la regla de «{camino}» no dice {campo}: vale lo de fábrica, no lo que decidió el equipo")
            elif nivel is not None and nivel not in NIVELES:
                estado = ENCONTRE
                hallazgos.append(f"la regla de «{camino}» tiene {campo} «{nivel}», que no es un nivel conocido")
        escribe = r.get("write")
        if escribe == "view":
            estado = ENCONTRE
            hallazgos.append(f"la regla de «{camino}» deja escribir a quien solo puede ver (control 6)")
        normal = str(camino).strip().lower()
        if normal not in RUTAS_CONOCIDAS and escribe is not None and escribe != "owner":
            estado = ENCONTRE
            hallazgos.append(f"la regla de «{camino}» deja escribir con «{escribe}» una ruta que el método no "
                             "declara: una ruta desconocida o un comodín puede abrir de más (control 6)")
            continue
        # «/negocio» es «negocio»: la barra de adelante no puede esconder la tabla.
        tabla = str(camino).strip().lstrip("/").split("/")[0].strip().lower()
        propia = "{self}" in str(camino)
        if tabla in DE_TODOS and escribe is not None and escribe != "owner":
            estado = ENCONTRE
            hallazgos.append(f"la regla de «{camino}» deja escribir lo que es de todos con «{escribe}»: "
                             "eso lo escribe solo el dueño (control 6)")
        if tabla == "areas" and "{self}" not in str(camino) and escribe is not None and escribe != "self":
            estado = ENCONTRE
            hallazgos.append(f"la regla de «{camino}» deja escribir el área de otro con «{escribe}»: "
                             "un área la escribe solo su dueño, con {self} (control 6)")
        if tabla == "socios" and not propia and escribe is not None and escribe not in ("owner", "self"):
            estado = ENCONTRE
            hallazgos.append(f"la regla de «{camino}» deja escribir la fila de otro socio con «{escribe}»: "
                             "la lista la escribe el dueño y cada socio solo su fila, con {self} (control 6)")
        if tabla == "procesos" and not propia and escribe is not None and escribe not in ("owner", "self"):
            estado = ENCONTRE
            hallazgos.append(f"la regla de «{camino}» deja escribir los procesos de otro con «{escribe}»: "
                             "los procesos siguen la regla de las áreas (control 6)")
    return estado, hallazgos


def medir(carpeta):
    dir_maquinas = os.path.join(carpeta, "maquinas")
    nombres = []
    if os.path.isdir(dir_maquinas):
        nombres = sorted(n for n in os.listdir(dir_maquinas) if os.path.isdir(os.path.join(dir_maquinas, n)))
    ruta_nucleo = os.path.join(carpeta, "nucleo.json")
    nucleo, error_nucleo = None, None
    if os.path.isfile(ruta_nucleo):
        try:
            with open(ruta_nucleo, encoding="utf-8") as f:
                nucleo = json.load(f)
        except (OSError, ValueError, UnicodeDecodeError) as e:
            error_nucleo = f"no pude leer nucleo.json: {e}"
    filas_cowork = []
    if isinstance(nucleo, dict) and isinstance(nucleo.get("socios"), list):
        filas_cowork = [s for s in nucleo["socios"] if _texto(s.get("entorno")) == "cowork"]
    if not nombres and not filas_cowork:
        if error_nucleo:
            return NO_PUDE, [error_nucleo]
        return NO_PUDE, ["no hay máquinas ni socios en Cowork: no tengo instalaciones que mirar"]
    estado, hallazgos, conectadas = LIMPIO, [], []
    for n in nombres:
        e, h, fm = _medir_maquina(n, os.path.join(dir_maquinas, n))
        estado, hallazgos = peor(estado, e), hallazgos + h
        if fm and fm.get("conexion") == "conectada":
            conectadas.append((n, fm))
    dir_cowork = os.path.join(carpeta, "cowork")
    if os.path.isdir(dir_cowork):
        for n in sorted(os.listdir(dir_cowork)):
            for raiz, _, archivos in os.walk(os.path.join(dir_cowork, n)):
                if archivos:
                    estado = ENCONTRE
                    hallazgos.append(f"{n} (Cowork): guardó {', '.join(sorted(archivos))} en la carpeta de la "
                                     "sesión, que no sobrevive a la sesión: su rastro va en el Núcleo (control 5)")
                    break
    for fila in filas_cowork:
        e, h = _medir_cowork(fila)
        estado, hallazgos = peor(estado, e), hallazgos + h
        if fila.get("conexion") == "conectada":
            conectadas.append((f"{fila.get('socio')} (Cowork)", fila))
    if not conectadas:
        if nucleo is not None:
            hallazgos.append("nucleo.json está pero ninguna instalación dice estar conectada: no lo miro")
        return estado, hallazgos
    if error_nucleo:
        return NO_PUDE, hallazgos + [error_nucleo]
    if nucleo is None:
        return NO_PUDE, hallazgos + ["hay máquinas conectadas y no hay nucleo.json: no pude mirar el Núcleo"]
    e, h = _medir_nucleo(nucleo, conectadas)
    estado, hallazgos = peor(estado, e), hallazgos + h
    e, h = _medir_acceso(nucleo)
    return peor(estado, e), hallazgos + h


# --- la instancia sana: dos socios, dos áreas, un cruce --------------------------------------

EQUIPO_MD = """---
instalacion: equipo
nucleo: {nucleo}
conexion: {conexion}
conexion_motivo: {motivo}
conexion_comprobada: {fecha}
socio: {socio}
area: {area}
rol: {rol}
es_dueno: {dueno}
---
"""

NUCLEO_SANO = {
    "negocio": [{"nombre": "Ejemplo", "a_que_se_dedica": "eventos", "dueno": "Ana", "escrito_por": "Ana"}],
    "socios": [
        {"socio": "Ana", "area": "Ventas", "rol": "dueña", "es_dueno": True},
        {"socio": "Beto", "area": "Producción", "rol": "socio", "es_dueno": False},
    ],
    "frenos": [{"lista": ["publicar", "mandar mensajes"], "escrito_por": "Ana"}],
    "objetivos": [{"en_un_anio": "algo verificable", "escrito_por": "Ana"}],
    "areas": [
        {"area": "Ventas", "dueno": "Ana", "auditoria": "tres procesos", "escrito_por": "Ana"},
        {"area": "Producción", "dueno": "Beto", "auditoria": "dos procesos", "escrito_por": "Beto"},
    ],
    "procesos": [
        {"proceso": "Cotizar", "area": "Ventas", "dueno": "Ana", "depende_de": ["Producción"], "impacta_a": []},
        {"proceso": "Armar el evento", "area": "Producción", "dueno": "Beto", "depende_de": [], "impacta_a": []},
    ],
    "acceso": {"compartido": "organizacion", "reglas": [
        {"path": "nucleo", "read": "view", "write": "owner"},
        {"path": "socios", "read": "view", "write": "owner"},
        {"path": "socios/{self}", "read": "view", "write": "interact"},
        {"path": "areas", "read": "view", "write": "self"},
        {"path": "areas/{self}", "read": "view", "write": "interact"},
    ]},
}


def _equipo(socio, area, rol, dueno, conexion="conectada"):
    if conexion == "conectada":
        return EQUIPO_MD.format(nucleo="la página del Núcleo", conexion="conectada", motivo="",
                                fecha="2026-12-11", socio=socio, area=area, rol=rol, dueno=dueno)
    return EQUIPO_MD.format(nucleo="", conexion="hueco", motivo="el Núcleo no responde",
                            fecha="2026-12-11", socio=socio, area=area, rol=rol, dueno=dueno)


def fabricar_sana(raiz):
    for nombre, socio, area, rol, dueno in (
        ("socio-a", "Ana", "Ventas", "dueña", "sí"),
        ("socio-b", "Beto", "Producción", "socio", "no"),
    ):
        d = os.path.join(raiz, "maquinas", nombre, "estado")
        os.makedirs(d)
        with open(os.path.join(raiz, "maquinas", nombre, "equipo.md"), "w", encoding="utf-8") as f:
            f.write(_equipo(socio, area, rol, dueno))
        with open(os.path.join(d, "goals.json"), "w", encoding="utf-8") as f:
            f.write('{"version": 1, "goals": [], "loops": []}')
    with open(os.path.join(raiz, "nucleo.json"), "w", encoding="utf-8") as f:
        json.dump(NUCLEO_SANO, f, ensure_ascii=False)


def _nucleo(cambiar):
    def fabricar(raiz):
        p = os.path.join(raiz, "nucleo.json")
        with open(p, encoding="utf-8") as f:
            n = json.load(f)
        cambiar(n)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(n, f, ensure_ascii=False)
    return fabricar


def _escribir(ruta, contenido):
    def fabricar(raiz):
        p = os.path.join(raiz, ruta)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(contenido)
    return fabricar


def _todas_en_hueco(raiz):
    os.remove(os.path.join(raiz, "nucleo.json"))
    for nombre, socio, area in (("socio-a", "Ana", "Ventas"), ("socio-b", "Beto", "Producción")):
        with open(os.path.join(raiz, "maquinas", nombre, "equipo.md"), "w", encoding="utf-8") as f:
            f.write(_equipo(socio, area, "socio", "no", conexion="hueco"))


def _hueco_con_negocio(raiz):
    _todas_en_hueco(raiz)
    _escribir("maquinas/socio-a/negocio.md", "---\ncamino: empresarios\n---\n# El negocio\n")(raiz)


def _beto_en_cowork(raiz, rastro=True, cambiar=None):
    """Beto instala en Cowork: no le queda carpeta, su rastro va en su fila del Núcleo."""
    shutil.rmtree(os.path.join(raiz, "maquinas", "socio-b"))
    def poner(n):
        fila = n["socios"][1]
        fila.update(entorno="cowork", conexion="conectada", conexion_comprobada="2026-12-11")
        if rastro:
            fila["estado"] = {"paso": "operar", "actualizado": "2026-12-11", "version": "v1.6"}
        if cambiar:
            cambiar(fila)
    _nucleo(poner)(raiz)


def _todos_en_cowork(raiz):
    _beto_en_cowork(raiz)
    shutil.rmtree(os.path.join(raiz, "maquinas"))
    _nucleo(lambda n: n["socios"][0].update(
        entorno="cowork", conexion="conectada", conexion_comprobada="2026-12-11",
        estado={"paso": "operar", "actualizado": "2026-12-11", "version": "v1.6"}))(raiz)


def _varios(*pasos):
    def fabricar(raiz):
        for paso in pasos:
            paso(raiz)
    return fabricar


def _carla_adentro_de_ventas(sub=True, escrito_por="Carla", proceso_de="Carla"):
    """Un tercer socio que trabaja en Ventas, que ya tiene dueño (decisión 9)."""
    def cambiar(n):
        n["socios"].append({"socio": "Carla", "area": "Ventas", "rol": "socia", "es_dueno": False})
        if sub:
            n["areas"][0]["subcarpetas"] = [{"socio": "Carla", "procesos": ["Seguir leads"],
                                             "escrito_por": escrito_por}]
        n["procesos"].append({"proceso": "Seguir leads", "area": "Ventas", "dueno": proceso_de,
                              "depende_de": [], "impacta_a": []})
    return _varios(_nucleo(cambiar),
                   _escribir("maquinas/socio-c/equipo.md", _equipo("Carla", "Ventas", "socia", "no")),
                   _escribir("maquinas/socio-c/estado/goals.json", '{"version": 1, "goals": [], "loops": []}'))


def _sin_cruces(n):
    for p in n["procesos"]:
        p["depende_de"], p["impacta_a"] = [], []


CONTROLES = [
    ("la instancia sana da limpio", lambda r: None, LIMPIO),
    ("control 1: la segunda instalación crea un negocio.md",
     _escribir("maquinas/socio-b/negocio.md", "---\ncamino: empresarios\n---\n# El negocio\n"), ENCONTRE),
    ("dos negocios en el Núcleo",
     _nucleo(lambda n: n["negocio"].append({"nombre": "Ejemplo (copia)"})), ENCONTRE),
    ("dos listas de frenos en el Núcleo",
     _nucleo(lambda n: n["frenos"].append({"lista": ["otra"]})), ENCONTRE),
    ("los objetivos del negocio guardados en un disco",
     _escribir("maquinas/socio-b/objetivos-del-negocio.md", "# Objetivos\n"), ENCONTRE),
    ("control 2: Núcleo en hueco y el negocio guardado en el disco", _hueco_con_negocio, ENCONTRE),
    ("control 2, sano: Núcleo en hueco declarado y nada del negocio en el disco", _todas_en_hueco, LIMPIO),
    ("control 4: la auditoría de un área escrita por otro socio",
     _nucleo(lambda n: n["areas"][1].update(escrito_por="Ana")), ENCONTRE),
    ("la auditoría de un socio no está en el Núcleo",
     _nucleo(lambda n: n["areas"][1].update(auditoria="")), ENCONTRE),
    ("la auditoría de un área guardada como tabla, no como texto, da limpio",
     _nucleo(lambda n: n["areas"][1].update(auditoria={"procesos": 2, "dependen_de_el": 1})), LIMPIO),
    ("dos áreas y ninguna dependencia marcada", _nucleo(_sin_cruces), ENCONTRE),
    ("dos socios marcados como dueño",
     _nucleo(lambda n: n["socios"][1].update(es_dueno=True)), ENCONTRE),
    ("decisión 6: un socio se marca dueño en su fila y Negocio anota a otro",
     _nucleo(lambda n: (n["socios"][0].update(es_dueno=False), n["socios"][1].update(es_dueno=True),
                        [n[t][0].update(escrito_por="Beto") for t in ("negocio", "frenos", "objetivos")])), ENCONTRE),
    ("decisión 6: Negocio no anota quién es el dueño",
     _nucleo(lambda n: n["negocio"][0].pop("dueno")), ENCONTRE),
    ("decisión 9: un tercer socio adentro de un área con dueño, con su subcarpeta, da limpio",
     _carla_adentro_de_ventas(), LIMPIO),
    ("decisión 9: un socio adentro de un área ajena sin subcarpeta",
     _carla_adentro_de_ventas(sub=False), ENCONTRE),
    ("decisión 9: la subcarpeta de un socio escrita por otro",
     _carla_adentro_de_ventas(escrito_por="Ana"), ENCONTRE),
    ("decisión 9: un proceso de alguien que no es dueño del área ni tiene subcarpeta",
     _carla_adentro_de_ventas(proceso_de="Dante"), ENCONTRE),
    ("es_dueno con «sí» y «no», como lo escribe la plantilla, da limpio",
     _nucleo(lambda n: (n["socios"][0].update(es_dueno="sí"), n["socios"][1].update(es_dueno="no"))), LIMPIO),
    ("es_dueno «no» no es un dueño: «no» y «no» es ningún dueño",
     _nucleo(lambda n: (n["socios"][0].update(es_dueno="no"), n["socios"][1].update(es_dueno="no"))), ENCONTRE),
    ("es_dueno con un valor que no es sí ni no",
     _nucleo(lambda n: n["socios"][1].update(es_dueno="a veces")), ENCONTRE),
    ("conectada sin haber leído (sin fecha)",
     _escribir("maquinas/socio-b/equipo.md",
               _equipo("Beto", "Producción", "socio", "no").replace("conexion_comprobada: 2026-12-11", "conexion_comprobada:")),
     ENCONTRE),
    ("una instalación sin equipo.md",
     lambda r: os.remove(os.path.join(r, "maquinas", "socio-b", "equipo.md")), ENCONTRE),
    ("máquinas conectadas y sin Núcleo exportado no es un verde",
     lambda r: os.remove(os.path.join(r, "nucleo.json")), NO_PUDE),
    ("control 5, sano: un socio en Cowork con su rastro en el Núcleo", _beto_en_cowork, LIMPIO),
    ("control 5, sano: todo el equipo en Cowork, sin ninguna carpeta", _todos_en_cowork, LIMPIO),
    ("control 5: un socio en Cowork sin rastro en el Núcleo arranca de cero",
     lambda r: _beto_en_cowork(r, rastro=False), ENCONTRE),
    ("control 5: un socio en Cowork con un paso que no existe",
     lambda r: _beto_en_cowork(r, cambiar=lambda f: f["estado"].update(paso="por la mitad")), ENCONTRE),
    ("control 5: un socio en Cowork que guardó su estado en la carpeta de la sesión",
     lambda r: (_beto_en_cowork(r), _escribir("cowork/Beto/estado/goals.json", "{}")(r)), ENCONTRE),
    ("control 6: el Núcleo abierto a cualquiera con el link",
     _nucleo(lambda n: n["acceso"].update(compartido="publico")), ENCONTRE),
    ("control 6: una regla deja escribir a quien solo puede ver",
     _nucleo(lambda n: n["acceso"]["reglas"].append({"path": "areas/{self}", "read": "view", "write": "view"})),
     ENCONTRE),
    ("control 6: una regla deja escribir el Núcleo a quien no es el dueño",
     _nucleo(lambda n: n["acceso"]["reglas"][0].update(write="interact")), ENCONTRE),
    ("control 6: una regla deja escribir el área de cualquiera",
     _nucleo(lambda n: n["acceso"]["reglas"][3].update(write="interact")), ENCONTRE),
    ("control 6: una regla deja escribir la lista de socios a cualquiera",
     _nucleo(lambda n: n["acceso"]["reglas"][1].update(write="interact")), ENCONTRE),
    ("control 6: una regla deja escribir los procesos de cualquiera",
     _nucleo(lambda n: n["acceso"]["reglas"].append({"path": "procesos", "read": "view", "write": "interact"})),
     ENCONTRE),
    ("control 6: una regla con / adelante (/negocio) deja escribir lo que es de todos",
     _nucleo(lambda n: n["acceso"]["reglas"].append({"path": "/negocio", "read": "view", "write": "interact"})),
     ENCONTRE),
    ("control 6: los frenos sin escrito_por no dicen que los escribió el dueño",
     _nucleo(lambda n: n["frenos"][0].pop("escrito_por")), ENCONTRE),
    ("control 6: los frenos los escribió un socio que no es el dueño",
     _nucleo(lambda n: n["frenos"][0].update(escrito_por="Beto")), ENCONTRE),
    ("control 6: una regla con un nivel que no existe",
     _nucleo(lambda n: n["acceso"]["reglas"][0].update(read="cualquiera")), ENCONTRE),
    ("control 6: un Núcleo exportado sin decir quién lo ve no es un verde",
     _nucleo(lambda n: n.pop("acceso")), NO_PUDE),
    ("control 6: una regla con write sobre la ruta '*', que el método no declara",
     _nucleo(lambda n: n["acceso"]["reglas"].append({"path": '*', "read": "view", "write": "interact"})), ENCONTRE),
    ("control 6: una regla con write sobre la ruta '**', que el método no declara",
     _nucleo(lambda n: n["acceso"]["reglas"].append({"path": '**', "read": "view", "write": "interact"})), ENCONTRE),
    ("control 6: una regla con write sobre la ruta '', que el método no declara",
     _nucleo(lambda n: n["acceso"]["reglas"].append({"path": '', "read": "view", "write": "interact"})), ENCONTRE),
    ("control 6: una regla con write sobre la ruta '{doc}', que el método no declara",
     _nucleo(lambda n: n["acceso"]["reglas"].append({"path": '{doc}', "read": "view", "write": "interact"})), ENCONTRE),
    ("control 6: una regla con write sobre la ruta './areas', que el método no declara",
     _nucleo(lambda n: n["acceso"]["reglas"].append({"path": './areas', "read": "view", "write": "interact"})), ENCONTRE),
    ("control 6: una regla con write sobre la ruta 'areas/{otro}/{self}', que el método no declara",
     _nucleo(lambda n: n["acceso"]["reglas"].append({"path": 'areas/{otro}/{self}', "read": "view", "write": "interact"})), ENCONTRE),
    ("control 6: las reglas no declaran la del núcleo (vale lo de fábrica)",
     _nucleo(lambda n: n["acceso"].update(reglas=[r for r in n["acceso"]["reglas"] if r.get("path") != "nucleo"])), ENCONTRE),
    ("control 6: las reglas vienen vacías",
     _nucleo(lambda n: n["acceso"].update(reglas=[])), ENCONTRE),
    ("control 6: falta la regla de la fila propia del socio",
     _nucleo(lambda n: n["acceso"].update(reglas=[r for r in n["acceso"]["reglas"] if r.get("path") != "socios/{self}"])), ENCONTRE),
    ("control 6, sano: una herramienta sin reglas por fila, compartida con la organización",
     _nucleo(lambda n: n["acceso"].pop("reglas")), LIMPIO),
]


def correr_controles():
    todo_bien = True
    for nombre, fabricar, esperado in CONTROLES:
        tmp = tempfile.mkdtemp()
        try:
            fabricar_sana(tmp)
            fabricar(tmp)
            estado, hallazgos = medir(tmp)
        except Exception as e:  # un control que no pudo armarse es un control que no corrió
            estado, hallazgos = None, [f"el control se rompió: {e!r}"]
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        ok = estado == esperado
        todo_bien &= ok
        print(f"  [{'ok ' if ok else 'MAL'}] {nombre}: esperaba «{NOMBRE_ESTADO[esperado]}», "
              f"dio «{NOMBRE_ESTADO.get(estado, 'nada')}»")
        if not ok:
            for h in hallazgos:
                print(f"        {h}")
    return LIMPIO if todo_bien else NO_PUDE


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--controles":
        sys.exit(correr_controles())
    if not args:
        print("  mide una instancia: pasale la carpeta con nucleo.json y maquinas/")
        print(f"  => {NOMBRE_ESTADO[NO_PUDE]}")
        sys.exit(NO_PUDE)
    try:
        estado, hallazgos = medir(os.path.abspath(args[0]))
    except Exception as e:
        estado, hallazgos = NO_PUDE, [f"el gate se rompió midiendo: {e!r}"]
    for h in hallazgos:
        print(f"  - {h}")
    print(f"  => {NOMBRE_ESTADO[estado]}")
    sys.exit(estado)
