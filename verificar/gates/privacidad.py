#!/usr/bin/env python3
"""Privacidad: este repo es público. Nada de lo publicado puede traer un dato de una persona real
ni una clave.

Mira cada archivo publicado (git ls-files) y marca:
  - un teléfono: un número de 10 a 15 dígitos, con o sin +, espacios, guiones o paréntesis en el
    código de área, también adentro de un link (wa.me/<número>, tel:<número>, ?phone=<número>,
    telefono=<número>, o un pedazo de la ruta de una URL)
  - un mail que no sea de un dominio de ejemplo (example.com, example.org, example.test)
  - algo con forma de clave: Notion (ntn_, secret_), GitHub (ghp_, gho_, github_pat_), Anthropic
    (sk-ant-), Meta (EAA...), Slack (xoxb-, xoxp-, xoxa-, xapp-, webhooks), AWS (AKIA...), OpenAI
    (sk-proj-, sk-), Google (AIza...), Stripe (sk_live_, sk_test_), Mercado Pago (APP_USR-), Telegram
    (token de bot), un JWT, una clave privada (BEGIN ... PRIVATE KEY)
  - lo mismo en el NOMBRE de cada archivo publicado (casos/<persona>-<teléfono>.md es un dato)
  - un archivo .env publicado (salvo .env.example), y un archivo que es solo huellas de 16 hex

  - un teléfono local de 8 o 9 dígitos cuando la línea dice que es un teléfono (tel, cel, whatsapp,
    llamá, escribile al...)
  - un mail escrito para esquivar filtros: con at y dot entre corchetes en vez de la arroba y el punto, con
    "arroba" y "punto" en palabras, o con la arroba de ancho completo
  - el nombre de una persona real, por huella: sha256 (16 hex) de cada secuencia de 1 a 4 palabras,
    el mismo esquema que usa francOS. Las huellas no viven en el repo (es público y una huella de
    "nombre apellido" se adivina con un diccionario): vienen del secret ETEROS_NOMBRES_VETADOS en
    GitHub, o de verificar/nombres-vetados.local (no se publica) cuando corrés a mano. Sin huellas,
    esa parte no corre y el gate lo dice.

Antes de buscar, cada línea se normaliza: guiones y espacios Unicode pasan a su forma simple y una
racha de separadores entre dígitos cuenta como uno, así "+54 9 11 – 0000  0000" se lee entero.

Un archivo publicado que no se puede leer como texto (un PDF, un zip, otra codificación) da 2:
no sé qué trae, y eso no es un verde.

No dice de quién es el dato ni lo copia entero: da archivo, línea y tipo. Un falso positivo se
resuelve reescribiendo el ejemplo con la forma inventada (+5491100000000, @example.test).
"""

import hashlib
import html
import os
import re
import unicodedata

from _comun import ENCONTRE, LIMPIO, NO_PUDE, archivos_publicados, correr, leer, reemplazar, sin_cambios

# Entre dígito y dígito puede haber un espacio, guion o punto, y paréntesis alrededor del código
# de área: +54 9 (11) 0000-0000, con la forma inventada.
TELEFONO = re.compile(r"(?<![A-Za-z0-9.:/#=-])\+?\(?\d(?:(?:[ \-./_\u00b7]|\)\s?|\s?\()?\d){9,14}(?![\w])")
# El lookbehind de arriba deja pasar lo que viene después de :, / o =, y ahí viven los links:
# wa.me/<número>, tel:<número>, ?phone=<número>, telefono=<número>, y un número que es un pedazo
# de la ruta de una URL (/contacto/<número>/). Este los mira aparte.
TELEFONO_EN_LINK = re.compile(
    r"(?:wa\.me/|\btel:|\b(?:phone|tel[eé]fono|tel|cel|celular|whatsapp|n[uú]mero|numero)=|/)"
    r"((?:\+|%2B)?\d{10,15})(?![\w.])",
    re.IGNORECASE,
)
# R7-B-01: un número pegado a «:», «=» o «#» (WhatsApp:<número>, id=<número>, #<número>) o con el +
# codificado (%2B) fuera de un link también es un teléfono: el lookbehind de TELEFONO lo deja pasar.
TELEFONO_TRAS_SIGNO = re.compile(
    r"(?:[:=#]|%2B|%3A|%3D)\s*((?:\+|%2B)?\(?\d(?:(?:[ \-./_\u00b7]|\)\s?|\s?\()?\d){9,14})(?![\w])",
    re.IGNORECASE,
)
# Con espacios alrededor de la arroba ("ana @ example.test") o con la arroba codificada en un link (%40).
MAIL = re.compile(r"[\w.+-]+(?:%(?!40)[0-9A-Fa-f]{2}[\w.+-]*)*\s?(?:@|%40)\s?([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,})(?![A-Za-z0-9-])")
DOMINIOS_DE_EJEMPLO = {"example.com", "example.org", "example.net", "example.test"}
CLAVE = re.compile(
    r"(ntn_[A-Za-z0-9]{20,}|secret_[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}"
    r"|sk-ant-[A-Za-z0-9_-]{20,}|EAA[A-Za-z0-9]{30,}|xox[bp]-[A-Za-z0-9-]{20,}|AKIA[0-9A-Z]{16}"
    r"|(?<![A-Za-z0-9_-])sk-(?:proj-)?[A-Za-z0-9_-]{20,}|(?<![A-Za-z0-9_-])AIza[0-9A-Za-z_-]{35}(?![0-9A-Za-z_-])"
    r"|gh[ousr]_[A-Za-z0-9]{20,}|[sr]k_live_[A-Za-z0-9]{16,}|APP_USR-[A-Za-z0-9-]{20,}"
    r"|-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----"
    r"|xox[aesr]-[A-Za-z0-9-]{20,}|xapp-[A-Za-z0-9-]{20,}"
    r"|hooks\.slack\.com/(?:services|workflows|triggers)/[A-Za-z0-9/_-]{20,}"
    r"|(?<![\w:])\d{8,10}:AA[A-Za-z0-9_-]{30,}"
    r"|eyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}"
    r"|[sr]k_test_[A-Za-z0-9]{16,})"
)
# Un teléfono local (8 o 9 dígitos) solo cuenta si la línea dice que es un teléfono: si no, una
# cifra o un id darían falsos positivos.
TELEFONO_CON_CONTEXTO = re.compile(
    r"\b(?:tel[eé]fono|tel|cel|celular|whatsapp|wsp|wpp|m[oó]vil|llam[aá](?:me|le)?|escrib[ií](?:me|le))\b"
    r"[^\d\n]{0,20}(\+?\d(?:[ \-.]?\d){7,8})(?![\d])",
    re.IGNORECASE,
)
# Un mail disfrazado: at y dot entre corchetes en vez de la arroba y el punto, "arroba" y "punto" en palabras,
# la arroba de ancho completo. El " at " suelto no cuenta (es inglés corriente); con corchetes o paréntesis sí.
MAIL_DISFRAZADO = re.compile(
    r"[\w.%+-]+\s*(?:[\[({]\s*(?:at|arroba)\s*[\])}]|\sarroba\s|\uff20)\s*"
    r"([A-Za-z0-9-]+(?:\s*(?:\.|[\[({]\s*(?:dot|punto)\s*[\])}]|\spunto\s|\sdot\s)\s*[A-Za-z0-9-]+)+)",
    re.IGNORECASE,
)
SEPARADOR_DE_DOMINIO = re.compile(r"\s*(?:\.|[\[({]\s*(?:dot|punto)\s*[\])}]|\spunto\s|\sdot\s)\s*", re.IGNORECASE)
PALABRA = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+")
ARCHIVO_HUELLAS_LOCAL = os.path.join("verificar", "nombres-vetados.local")
# Números inventados que se usan a propósito en los ejemplos (forma, no persona).
# Anclados al largo exacto: un número real pegado atrás del inventado ("+5491100000000" + 7 dígitos)
# no pasa por inventado.
INVENTADOS = re.compile(r"^\+?549?110{8}$|^\+?549?22100000\d{2}$")
# No hay una lista de binarios que se saltean: un PDF, un zip o un xlsx publicados pueden traer
# un teléfono o una clave, y este gate no los sabe abrir. Si el repo un día publica imágenes, se
# suman acá sus extensiones y nada más.
SE_SALTEAN = ()


def _digitos(s):
    return re.sub(r"\D", "", s)


def normalizar_linea(linea):
    """Guiones y espacios Unicode a su forma simple, dígitos de ancho completo a ASCII, y una
    racha de separadores (espacio, guion, punto, barra, guion bajo, punto medio) cuenta como uno,
    y los * y ` del markdown se sacan."""
    # R6-B-01: entidades HTML (&nbsp;, &#43;) como lo que muestran, y una celda de tabla no corta un
    # número: "| +54 9 11 | 0000 0000 |" se lee entero.
    linea = html.unescape(linea)
    # R8-ETH-07: los caracteres invisibles de formato (guion blando, BOM, unión de ancho cero, U+2060)
    # y un comentario HTML en el medio no cortan un dato.
    linea = re.sub(r"<!--.*?-->", "", linea)
    linea = "".join(c for c in linea if unicodedata.category(c) != "Cf")
    linea = re.sub(r"(?<=\d)\s*\|\s*(?=\d)", " ", linea)
    linea = unicodedata.normalize("NFKC", linea)
    linea = re.sub(r"[\u00a0\u2000-\u200b\u202f\u205f\u3000]", " ", linea)
    linea = re.sub(r"[\u2010-\u2015\u2212\ufe58\ufe63\uff0d]", "-", linea)
    # Negritas, cursivas y código de markdown no cortan un dato: "+54 9 **11** 0000 0000" se lee entero.
    linea = re.sub(r"[*`]+", "", linea)
    return re.sub(r"(?<=\d)([ \-./_\u00b7])[ \-./_\u00b7]+(?=\d)", r"\1", linea)


def _norm_nombre(s):
    s = unicodedata.normalize("NFD", s.strip().lower())
    return re.sub(r"\s+", " ", "".join(c for c in s if not unicodedata.combining(c)))


def huella_nombre(s):
    return hashlib.sha256(_norm_nombre(s).encode("utf-8")).hexdigest()[:16]


def huellas_vetadas(raiz):
    """Las huellas vienen del secret (variable de entorno) y del archivo local que no se publica.
    Las dos solo suman: ninguna puede sacar una."""
    crudo = os.environ.get("ETEROS_NOMBRES_VETADOS", "")
    p = os.path.join(raiz, ARCHIVO_HUELLAS_LOCAL)
    if os.path.isfile(p):
        with open(p, encoding="utf-8") as f:
            crudo += "\n" + f.read()
    return set(re.findall(r"\b[0-9a-f]{16}\b", crudo.lower()))


def nombres_vetados_en(linea, huellas):
    if not huellas:
        return 0
    ps = PALABRA.findall(linea)
    n = 0
    for i in range(len(ps)):
        for k in range(1, 5):
            if i + k <= len(ps) and huella_nombre(" ".join(ps[i:i + k])) in huellas:
                n += 1
                break
    return n


ENV_PUBLICADO = re.compile(r"(?:^|/)(?:\.env(?:\.(?!example$)[^/]+)?|[^/]+\.env)$")
SOLO_HUELLAS = re.compile(r"^[0-9a-f]{16}$")
LINEA_HUELLA = re.compile(r"^[\s\"'\-*\[]*[0-9a-f]{16}[\s\"',\]]*$")


def hallazgos_en(linea, huellas):
    """Los tipos de dato que trae una línea (o el nombre de un archivo). Nunca el dato entero."""
    linea = normalizar_linea(linea)
    tipos = []
    for m in TELEFONO.finditer(linea):
        crudo = m.group(0)
        if 10 <= len(_digitos(crudo)) <= 15 and not INVENTADOS.match(re.sub(r"[\s\-.()/_\u00b7]", "", crudo)):
            tipos.append(f"algo con forma de teléfono (termina en {_digitos(crudo)[-2:]})")
    for m in TELEFONO_EN_LINK.finditer(linea):
        digitos = _digitos(m.group(1).upper().replace("%2B", "+"))
        if not INVENTADOS.match(digitos):
            tipos.append(f"un teléfono en un link (termina en {digitos[-2:]})")
    for m in TELEFONO_TRAS_SIGNO.finditer(linea):
        digitos = _digitos(m.group(1).upper().replace("%2B", "+"))
        if 10 <= len(digitos) <= 15 and not INVENTADOS.match(digitos):
            tipos.append(f"un teléfono pegado a un signo (termina en {digitos[-2:]})")
    for m in TELEFONO_CON_CONTEXTO.finditer(linea):
        tipos.append(f"un teléfono local (termina en {_digitos(m.group(1))[-2:]})")
    for m in MAIL.finditer(linea):
        if m.group(1).lower() not in DOMINIOS_DE_EJEMPLO:
            tipos.append(f"un mail de @{m.group(1).lower()}")
    for m in MAIL_DISFRAZADO.finditer(linea):
        dominio = SEPARADOR_DE_DOMINIO.sub(".", m.group(1)).lower()
        if "." in dominio and dominio not in DOMINIOS_DE_EJEMPLO:
            tipos.append(f"un mail disfrazado de @{dominio}")
    if nombres_vetados_en(linea, huellas):
        tipos.append("el nombre de una persona real (por huella)")
    for m in CLAVE.finditer(linea):
        tipos.append(f"algo con forma de clave ({m.group(0)[:4]}…)")
    return tipos


def medir(raiz):
    publicados = archivos_publicados(raiz)
    if publicados is None:
        return NO_PUDE, ["no pude listar los archivos publicados (git ls-files falló)"]
    hallazgos, no_pude = [], []
    huellas = huellas_vetadas(raiz)
    for ruta in publicados:
        # El nombre del archivo también se publica: casos/<persona>-<teléfono>.md es un dato.
        if ruta == ARCHIVO_HUELLAS_LOCAL.replace(os.sep, "/") and not os.path.isdir(os.path.join(raiz, ".git")):
            continue  # sin git (los controles) no hay .gitignore que lo saque; con git, si alguien lo forzó, se mira
        for tipo in hallazgos_en(re.sub(r"[/_\-.]", " ", ruta), huellas):
            hallazgos.append(f"{ruta} (en el nombre del archivo) {tipo}")
        if ENV_PUBLICADO.search(ruta):
            hallazgos.append(f"{ruta} es un archivo .env: no se publica, aunque hoy esté vacío")
        if SE_SALTEAN and ruta.lower().endswith(SE_SALTEAN):
            continue
        texto = leer(raiz, ruta)
        if texto is None:  # binario u otra codificación: no sé si trae un dato, y eso no es un verde
            no_pude.append(f"{ruta}: no lo pude leer como texto UTF-8, así que no sé qué trae")
            continue
        lineas = [x.strip() for x in texto.splitlines() if x.strip()]
        # R7-B-04: un encabezado, comentarios o un JSON alrededor no la vuelven otra cosa: tres o más
        # líneas que son una huella (con comillas, coma o guion de lista) ya son una lista de huellas.
        n_huellas = sum(1 for x in lineas if LINEA_HUELLA.match(x.lower()))
        if lineas and (n_huellas >= 3 or all(SOLO_HUELLAS.match(x.lower()) for x in lineas)):
            hallazgos.append(f"{ruta} es una lista de huellas (16 hex por línea): las huellas de nombres no se publican")
        for n, linea in enumerate(texto.splitlines(), 1):
            for tipo in hallazgos_en(linea, huellas):
                hallazgos.append(f"{ruta}:{n} {tipo}")
    if no_pude:
        return NO_PUDE, hallazgos + no_pude
    estado = ENCONTRE if hallazgos else LIMPIO
    if not huellas:  # no es un 2: lo demás sí se midió. Pero no se calla.
        hallazgos = hallazgos + ["nota: sin huellas de nombres (ETEROS_NOMBRES_VETADOS ni "
                                 f"{ARCHIVO_HUELLAS_LOCAL}): no revisé nombres de personas"]
    return estado, hallazgos


def _escribir_bytes(ruta, contenido):
    """Un fabricar() que deja un archivo con estos bytes tal cual (binario u otra codificación)."""
    def fabricar(raiz):
        p = os.path.join(raiz, ruta)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(contenido)
    return fabricar


def _con_huellas(*nombres):
    """Un fabricar() que deja el archivo local de huellas con estos nombres (solo para controles)."""
    def fabricar(raiz):
        p = os.path.join(raiz, ARCHIVO_HUELLAS_LOCAL)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write("\n".join(huella_nombre(x) for x in nombres))
    return fabricar


def _y(*fabricas):
    def fabricar(raiz):
        for f in fabricas:
            f(raiz)
    return fabricar


# Los datos "reales" de los controles se arman por partes: si no, este mismo archivo daría rojo.
CONTROLES = [
    ("la instancia sana da limpio", sin_cambios, LIMPIO),
    ("un teléfono real en un skill",
     reemplazar("skills/eteros/SKILL.md", "Skill de ejemplo", "Skill de ejemplo. Escribile al +54 9 351 " + "555 1234"),
     ENCONTRE),
    ("un teléfono sin + ni espacios en el README",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. 549351" + "5551234"), ENCONTRE),
    ("un mail real",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. ana.perez" + "@" + "gmail.com"), ENCONTRE),
    ("una clave de Notion",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. ntn_" + "a1B2c3D4" * 4), ENCONTRE),
    ("un teléfono pegado a «WhatsApp:» sin espacio",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. WhatsApp:549351" + "5551234"), ENCONTRE),
    ("un teléfono pegado a «Celular:»",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. Celular:+54 9 351 " + "555 1234"), ENCONTRE),
    ("un teléfono en un id=",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. contacto id=549351" + "5551234"), ENCONTRE),
    ("un teléfono después de un #",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. Ficha #549351" + "5551234"), ENCONTRE),
    ("un teléfono con el + codificado fuera de un link",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. %2B549351" + "5551234"), ENCONTRE),
    ("un mail real con tilde antes de la arroba",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. josé.pérez" + "@" + "gmail.com"), ENCONTRE),
    ("el número inventado pegado a «:» no es un teléfono real",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. WhatsApp:+54911" + "00000000"), LIMPIO),
    ("una hora pegada a «:» no es un teléfono",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. A las 10:30 del 14/12."), LIMPIO),
    ("un teléfono real adentro de un link de wa.me",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. https://wa.me/549351" + "5551234"), ENCONTRE),
    ("un teléfono real en el ?phone= de un link",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. https://api.whatsapp.com/send?phone=549351" + "5551234&text=hola"),
     ENCONTRE),
    ("un link de wa.me con el número inventado no cuenta",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. https://wa.me/5491100000000"), LIMPIO),
    ("una clave de OpenAI con sk-proj-",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. sk-" + "proj-" + "a1B2c3D4e5" * 3), ENCONTRE),
    ("una clave de OpenAI con sk- a secas",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. OPENAI_API_KEY=sk-" + "Z9y8X7w6V5" * 4), ENCONTRE),
    ("una clave de Google con AIza",
     reemplazar("skills/eteros/SKILL.md", "Skill de ejemplo", "Skill de ejemplo. key=AI" + "za" + "Sy" + "A1b2C3d4E5" * 3 + "f6g"),
     ENCONTRE),
    ("un PDF publicado no se puede leer como texto: no es un verde",
     _escribir_bytes("skills/eteros/referencias/guia.pdf", b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n1 0 obj\n"), NO_PUDE),
    ("un zip publicado no se puede leer como texto: no es un verde",
     _escribir_bytes("skills/eteros/kit.zip", b"PK\x03\x04\x14\x00\x00\x00\x08\x00\xff\xfe"), NO_PUDE),
    ("un archivo en latin-1 no se saltea en silencio",
     _escribir_bytes("skills/eteros/notas.md", "Llamá al dueño, año 2026".encode("latin-1")), NO_PUDE),
    ("un teléfono real en un link tel:",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. [llamame](tel:549351" + "5551234)"), ENCONTRE),
    ("un teléfono real en telefono= de un formulario",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. https://forms.example.com/f?telefono=549351" + "5551234"), ENCONTRE),
    ("un teléfono real adentro de la ruta de una URL",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. https://agenda.example.com/contacto/549351" + "5551234/ver"),
     ENCONTRE),
    ("un teléfono real con el código de área entre paréntesis",
     reemplazar("skills/eteros/SKILL.md", "Skill de ejemplo", "Skill de ejemplo. Llamá al +54 9 (351) " + "555-1234"),
     ENCONTRE),
    ("un token de GitHub con gho_",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. gh" + "o_" + "a1B2c3D4e5" * 4), ENCONTRE),
    ("una clave de Stripe con sk_live_",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. sk" + "_live_" + "Z9y8X7w6V5" * 3), ENCONTRE),
    ("un token de Mercado Pago con APP_USR-",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. APP" + "_USR-" + "1234567890123456-120925-" + "a1b2c3d4e5" * 3 + "-123456789"),
     ENCONTRE),
    ("una clave privada pegada",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar.\n\n" + "-----BEGIN " + "RSA PRIVATE" + " KEY-----\nMIIEow\n"),
     ENCONTRE),
    ("un tel: y un número entre paréntesis inventados no cuentan",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. tel:+5491100000000 y +54 9 (11) 0000-0000"),
     LIMPIO),
    ("un número corto en la ruta de una URL no es un teléfono",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. https://example.com/o/r/pull/8 y /issues/1234567"),
     LIMPIO),
    ("una palabra con sk- adentro o un sk- corto no son claves",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. risk-assessment-checklist-template sk-corta AIzaCorta"),
     LIMPIO),
    ("un mail de ejemplo no cuenta",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. persona@example.test"), LIMPIO),
    ("un número inventado de ejemplo no cuenta",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. +5491100000000"), LIMPIO),
    ("un teléfono con guiones Unicode y separadores dobles",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. +54 9 351 \u2013 555\u00a0\u00a0" + "1234"), ENCONTRE),
    ("un teléfono con dígitos de ancho completo",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. \uff15\uff14\uff19351" + "5551234"), ENCONTRE),
    ("un teléfono local de 8 dígitos cuando la línea dice tel",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. Tel: 4555-" + "1234"), ENCONTRE),
    ("un celular local de 9 dígitos con escribile al",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. Escribile al 15 555 " + "1234"), ENCONTRE),
    ("un número de 8 dígitos sin contexto de teléfono no cuenta",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. Factura 4555-1234 y CUIT de ejemplo"), LIMPIO),
    ("un mail disfrazado con [at] y [dot]",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. ana.perez [at] gma" + "il [dot] com"), ENCONTRE),
    ("un mail disfrazado con arroba y punto",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. ana arroba gma" + "il punto com"), ENCONTRE),
    ("un mail con la arroba de ancho completo",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. ana.perez\uff20gma" + "il.com"), ENCONTRE),
    ("un mail disfrazado de ejemplo no cuenta",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. ana [at] example [dot] test, y look at this"), LIMPIO),
    ("un nombre vetado por huella",
     _y(_con_huellas("Zulema " + "Quiroga"), reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. Hablé con zulema QUIR" + "OGA.")),
     ENCONTRE),
    ("un nombre vetado con tilde y en un slug",
     _y(_con_huellas("Zulema " + "Quiroga"), reemplazar("AGENTS.md", "2 pasos.", "2 pasos. Ver casos/zulema-quir" + "óga.md")),
     ENCONTRE),
    ("con huellas cargadas, un nombre que no está vetado no cuenta",
     _y(_con_huellas("Zulema " + "Quiroga"), reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. Zulema Pérez")),
     LIMPIO),
    ("un teléfono con &nbsp; entre los grupos",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. +54&nbsp;9&nbsp;351&nbsp;" + "555&nbsp;1234"), ENCONTRE),
    ("un teléfono partido en las celdas de una tabla",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar.\n\n| WhatsApp | +54 9 351 | " + "555 1234 |\n"), ENCONTRE),
    ("una tabla con números cortos en celdas vecinas no es un teléfono",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar.\n\n| 2026 | 12 | 14 | 3 |\n"), LIMPIO),
    ("una fecha o una versión no son teléfonos",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. 2026-12-14 v1.10.3 paso 12"), LIMPIO),
    ("un teléfono con guiones bajos en un slug",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. Ver casos/cliente_54_9_351_" + "555_1234.md"), ENCONTRE),
    ("un teléfono con barras",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. Cel 54/9/351/" + "555/1234"), ENCONTRE),
    ("un teléfono con puntos medios",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. +54\u00b79\u00b7351\u00b7" + "555\u00b71234"), ENCONTRE),
    ("un teléfono cortado por negritas de markdown",
     reemplazar("skills/eteros/SKILL.md", "Skill de ejemplo", "Skill de ejemplo. +54 9 **351** " + "555 1234"), ENCONTRE),
    ("un mail con espacios alrededor de la arroba",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. ana.perez @ gma" + "il.com"), ENCONTRE),
    ("un mail con la arroba codificada en un link",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. mailto:ana.perez%40gma" + "il.com"), ENCONTRE),
    ("un webhook de Slack",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. https://hooks.slack" + ".com/services/T0A1B2C3D/B0A1B2C3D/" + "a1B2c3D4e5" * 2),
     ENCONTRE),
    ("un token de Slack con xapp- o xoxa-",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. xa" + "pp-1-A0B1C2-" + "a1B2c3D4e5" * 3), ENCONTRE),
    ("un token de bot de Telegram",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. BOT=123456789:" + "AA" + "a1B2c3D4e5" * 4), ENCONTRE),
    ("un JWT pegado",
     reemplazar("AGENTS.md", "2 pasos.", "2 pasos. ey" + "JhbGciOiJIUzI1NiJ9.ey" + "JzdWIiOiIxMjM0NTYifQ." + "a1B2c3D4e5" * 3), ENCONTRE),
    ("una clave de Stripe de prueba con sk_test_",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. sk" + "_test_" + "Z9y8X7w6V5" * 3), ENCONTRE),
    ("el número inventado con dígitos de más no pasa por inventado",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. +5491100" + "000000" + "12"), ENCONTRE),
    ("un teléfono en el nombre de un archivo publicado",
     _escribir_bytes("skills/eteros/referencias/caso-549351" + "5551234.md", b"# Caso\n"), ENCONTRE),
    ("un nombre vetado en el nombre de un archivo publicado",
     _y(_con_huellas("Zulema " + "Quiroga"), _escribir_bytes("skills/eteros/referencias/zulema-quir" + "oga.md", b"# Caso\n")),
     ENCONTRE),
    ("un .env publicado, aunque esté vacío",
     _escribir_bytes("skills/eteros/.env", b""), ENCONTRE),
    ("un archivo que es solo huellas de nombres",
     _escribir_bytes("verificar/nombres-vetados.txt", ("0123456789abcdef\n" + "fedcba9876543210\n").encode()), ENCONTRE),
    ("una lista de huellas con encabezado y comentarios",
     _escribir_bytes("verificar/vetados.json", ('{"huellas": [\n  "0123456789abcdef",\n  "fedcba9876543210",\n  "00112233445566aa"\n]}\n').encode()),
     ENCONTRE),
    ("una lista de huellas con un título arriba",
     _escribir_bytes("verificar/vetados.md", ("# Nombres\n\n- 0123456789abcdef\n- fedcba9876543210\n- 00112233445566aa\n").encode()),
     ENCONTRE),
    ("un teléfono con caracteres invisibles entre los grupos",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. +54 9 351\u2060555\u00ad" + "1234"), ENCONTRE),
    ("un mail partido con un comentario HTML",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. ana.perez<!-- x -->" + "@" + "gmail.com"), ENCONTRE),
    ("un .env.example no cuenta",
     _escribir_bytes("skills/eteros/.env.example", b"NOTION_TOKEN=\n"), LIMPIO),
    ("una fecha con barras, una mención con arroba y un punto medio entre versiones no cuentan",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. 14/12/2026, avisale @equipo, v1.6 \u00b7 2026-12-14"), LIMPIO),
]

if __name__ == "__main__":
    correr(medir, CONTROLES)
