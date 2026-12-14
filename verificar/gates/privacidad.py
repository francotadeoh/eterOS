#!/usr/bin/env python3
"""Privacidad: este repo es público. Nada de lo publicado puede traer un dato de una persona real
ni una clave.

Mira cada archivo publicado (git ls-files) y marca:
  - un teléfono: un número de 10 a 15 dígitos, con o sin +, espacios o guiones, también adentro de
    un link de WhatsApp (wa.me/<número>, ?phone=<número>)
  - un mail que no sea de un dominio de ejemplo (example.com, example.org, example.test)
  - algo con forma de clave: Notion (ntn_, secret_), GitHub (ghp_, github_pat_), Anthropic (sk-ant-),
    Meta (EAA...), Slack (xoxb-, xoxp-), AWS (AKIA...), OpenAI (sk-proj-, sk-), Google (AIza...)

No dice de quién es el dato ni lo copia entero: da archivo, línea y tipo. Un falso positivo se
resuelve reescribiendo el ejemplo con la forma inventada (+5491100000000, @example.test).
"""

import re

from _comun import ENCONTRE, LIMPIO, NO_PUDE, archivos_publicados, correr, leer, reemplazar, sin_cambios

TELEFONO = re.compile(r"(?<![\w.:/#=-])\+?\d(?:[ \-.]?\d){9,14}(?![\w])")
# El lookbehind de arriba deja pasar lo que viene después de / o =, y ahí viven los links de
# WhatsApp: wa.me/<número> y ?phone=<número>. Este los mira aparte.
TELEFONO_EN_LINK = re.compile(r"(?:wa\.me/|[?&]phone=)((?:\+|%2B)?\d{10,15})(?!\d)", re.IGNORECASE)
MAIL = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")
DOMINIOS_DE_EJEMPLO = {"example.com", "example.org", "example.net", "example.test"}
CLAVE = re.compile(
    r"(ntn_[A-Za-z0-9]{20,}|secret_[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}"
    r"|sk-ant-[A-Za-z0-9_-]{20,}|EAA[A-Za-z0-9]{30,}|xox[bp]-[A-Za-z0-9-]{20,}|AKIA[0-9A-Z]{16}"
    r"|(?<![A-Za-z0-9_-])sk-(?:proj-)?[A-Za-z0-9_-]{20,}|(?<![A-Za-z0-9_-])AIza[0-9A-Za-z_-]{35}(?![0-9A-Za-z_-]))"
)
# Números inventados que se usan a propósito en los ejemplos (forma, no persona).
INVENTADOS = re.compile(r"^\+?54\s?9?\s?11\s?0000\s?0{4}\d*$|^\+?549?22100000\d{2}$")
BINARIOS = (".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".ico", ".woff", ".woff2")


def _digitos(s):
    return re.sub(r"\D", "", s)


def medir(raiz):
    publicados = archivos_publicados(raiz)
    if publicados is None:
        return NO_PUDE, ["no pude listar los archivos publicados (git ls-files falló)"]
    hallazgos = []
    for ruta in publicados:
        if ruta.lower().endswith(BINARIOS):
            continue
        texto = leer(raiz, ruta)
        if texto is None:
            continue  # binario u otra codificación: no es texto que un modelo lea
        for n, linea in enumerate(texto.splitlines(), 1):
            for m in TELEFONO.finditer(linea):
                crudo = m.group(0)
                if 10 <= len(_digitos(crudo)) <= 15 and not INVENTADOS.match(crudo.replace("-", "").replace(" ", "")):
                    hallazgos.append(f"{ruta}:{n} algo con forma de teléfono (termina en {_digitos(crudo)[-2:]})")
            for m in TELEFONO_EN_LINK.finditer(linea):
                digitos = _digitos(m.group(1).upper().replace("%2B", "+"))
                if not INVENTADOS.match(digitos):
                    hallazgos.append(f"{ruta}:{n} un teléfono en un link de WhatsApp (termina en {digitos[-2:]})")
            for m in MAIL.finditer(linea):
                if m.group(1).lower() not in DOMINIOS_DE_EJEMPLO:
                    hallazgos.append(f"{ruta}:{n} un mail de @{m.group(1).lower()}")
            for m in CLAVE.finditer(linea):
                hallazgos.append(f"{ruta}:{n} algo con forma de clave ({m.group(0)[:4]}…)")
    return (ENCONTRE if hallazgos else LIMPIO), hallazgos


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
    ("una palabra con sk- adentro o un sk- corto no son claves",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. risk-assessment-checklist-template sk-corta AIzaCorta"),
     LIMPIO),
    ("un mail de ejemplo no cuenta",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. persona@example.test"), LIMPIO),
    ("un número inventado de ejemplo no cuenta",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. +5491100000000"), LIMPIO),
    ("una fecha o una versión no son teléfonos",
     reemplazar("README.md", "Antes de arrancar.", "Antes de arrancar. 2026-12-14 v1.10.3 paso 12"), LIMPIO),
]

if __name__ == "__main__":
    correr(medir, CONTROLES)
