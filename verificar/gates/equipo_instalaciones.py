#!/usr/bin/env python3
"""Modo equipo: que varias instalaciones de un mismo negocio terminen con UN solo negocio.

MIDE una instancia, no este repo: el sujeto es lo que les quedó a los socios de un equipo
después de instalar. En el agregado del repo corren solo sus controles; contra una instancia
real se corre aparte:

    python3 verificar/gates/equipo_instalaciones.py <carpeta>

<carpeta> tiene esta forma (los nombres de las máquinas son libres):

    <carpeta>/nucleo.json            lo que había en el Núcleo al terminar, exportado
    <carpeta>/maquinas/<socio-a>/     la carpeta ~/.claude/eteros/ de cada instalación
    <carpeta>/maquinas/<socio-b>/

nucleo.json es un objeto con una lista por tabla del Núcleo (ver
skills/eteros/referencias/modo-equipo.md, «Qué hay en el Núcleo»):

    {"negocio": [...], "socios": [...], "frenos": [...], "objetivos": [...],
     "areas": [...], "procesos": [...]}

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
    duenos = [s for s in nucleo["socios"] if s.get("es_dueno") is True]
    if len(duenos) != 1:
        estado = ENCONTRE
        hallazgos.append(f"hay {len(duenos)} socios marcados como dueño: tiene que haber uno")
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
            estado = ENCONTRE
            hallazgos.append(f"{nombre}: el área «{fm.get('area')}» tiene otro dueño en el Núcleo")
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


def medir(carpeta):
    dir_maquinas = os.path.join(carpeta, "maquinas")
    if not os.path.isdir(dir_maquinas):
        return NO_PUDE, [f"no hay {dir_maquinas}: no tengo instalaciones que mirar"]
    nombres = sorted(n for n in os.listdir(dir_maquinas) if os.path.isdir(os.path.join(dir_maquinas, n)))
    if not nombres:
        return NO_PUDE, ["maquinas/ está vacía"]
    estado, hallazgos, conectadas = LIMPIO, [], []
    for n in nombres:
        e, h, fm = _medir_maquina(n, os.path.join(dir_maquinas, n))
        estado, hallazgos = peor(estado, e), hallazgos + h
        if fm and fm.get("conexion") == "conectada":
            conectadas.append((n, fm))
    ruta_nucleo = os.path.join(carpeta, "nucleo.json")
    if not conectadas:
        if os.path.isfile(ruta_nucleo):
            hallazgos.append("nucleo.json está pero ninguna máquina dice estar conectada: no lo miro")
        return estado, hallazgos
    try:
        with open(ruta_nucleo, encoding="utf-8") as f:
            nucleo = json.load(f)
    except FileNotFoundError:
        return NO_PUDE, hallazgos + ["hay máquinas conectadas y no hay nucleo.json: no pude mirar el Núcleo"]
    except (OSError, ValueError, UnicodeDecodeError) as e:
        return NO_PUDE, hallazgos + [f"no pude leer nucleo.json: {e}"]
    e, h = _medir_nucleo(nucleo, conectadas)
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
    "negocio": [{"nombre": "Ejemplo", "a_que_se_dedica": "eventos", "escrito_por": "Ana"}],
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
    ("conectada sin haber leído (sin fecha)",
     _escribir("maquinas/socio-b/equipo.md",
               _equipo("Beto", "Producción", "socio", "no").replace("conexion_comprobada: 2026-12-11", "conexion_comprobada:")),
     ENCONTRE),
    ("una instalación sin equipo.md",
     lambda r: os.remove(os.path.join(r, "maquinas", "socio-b", "equipo.md")), ENCONTRE),
    ("máquinas conectadas y sin Núcleo exportado no es un verde",
     lambda r: os.remove(os.path.join(r, "nucleo.json")), NO_PUDE),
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
