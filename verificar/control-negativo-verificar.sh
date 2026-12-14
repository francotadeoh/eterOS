#!/usr/bin/env bash
# El control negativo del agregador. verificar.sh junta estados, y un agregador que junta mal
# dice "está todo bien" cuando no vio. Este script lo corre contra gates de mentira, en una
# carpeta temporal, y exige el estado correcto en cada caso. Exit 0 si todos dan lo esperado.

set -u
origen="$(cd "$(dirname "$0")" && pwd)/verificar.sh"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/verificar/gates"
cp "$origen" "$tmp/verificar/"

gate() {  # gate <nombre> <exit normal> <exit de --controles>
  printf 'import sys\nsys.exit(%s if sys.argv[1:] == ["--controles"] else %s)\n' "$3" "$2" \
    > "$tmp/verificar/gates/$1.py"
}
gate_instancia() {  # gate_instancia <nombre> <exit de --controles>: sin ruta, sale 2 a propósito
  printf 'import sys\nMIDE = "una instancia"\nsys.exit(%s if sys.argv[1:] == ["--controles"] else 2)\n' "$2" \
    > "$tmp/verificar/gates/$1.py"
}
# Los gates obligatorios salen de verificar.sh mismo: si la lista cambia, este control la sigue.
obligatorios=$(sed -n 's/^OBLIGATORIOS=(\(.*\))$/\1/p' "$origen")
vaciar() { rm -f "$tmp"/verificar/gates/*.py; }
limpiar() {  # deja los obligatorios como gates de mentira limpios: cada caso suma los suyos
  local g
  vaciar
  for g in $obligatorios; do gate "$g" 0 0; done
}

fallas=0
esperar() {  # esperar <estado> <descripción>
  bash "$tmp/verificar/verificar.sh" >/dev/null 2>&1
  r=$?
  if [ "$r" -eq "$1" ]; then echo "  [ok ] $2: $r"
  else echo "  [MAL] $2: esperaba $1, dio $r"; fallas=1
  fi
}

limpiar; gate a 0 0;                       esperar 0 "todos limpios da limpio"
limpiar; gate a 0 0; gate b 1 0;           esperar 1 "un hallazgo y el resto limpio da 1"
limpiar; gate a 2 0; gate b 1 0; gate c 0 0; esperar 2 "el 2 pisa al 1 y al 0"
limpiar; gate a 1 0; gate z 2 0;           esperar 2 "el 2 pisa aunque llegue último"
limpiar; gate a 0 1;                       esperar 2 "un gate cuyos controles no fallan es un 2"
limpiar; gate a 7 0;                       esperar 2 "un exit raro no se lee como hallazgo"
limpiar; gate _ayuda 1 1; gate a 0 0;      esperar 0 "los archivos con _ no son gates"
limpiar; gate a 0 0; gate_instancia i 0;   esperar 0 "un gate de instancia no mide el repo, solo sus controles"
limpiar; gate a 0 0; gate_instancia i 1;   esperar 2 "un gate de instancia cuyos controles no fallan es un 2"
vaciar;                                    esperar 2 "sin gates no hay verde"
vaciar; gate a 0 0;                        esperar 2 "sin los gates obligatorios no hay verde, aunque haya otro"

# Un PR no puede apagar un gate que mide el repo: ni borrándolo, ni renombrándolo con _, ni
# declarándolo de instancia.
if [ -z "$obligatorios" ]; then
  echo "  [MAL] verificar.sh no declara OBLIGATORIOS=(...): no hay gates que no se puedan apagar"; fallas=1
else
  # El caso de la auditoría es privacidad; si un día sale de la lista, se prueba con el primero.
  case " $obligatorios " in *" privacidad "*) o=privacidad ;; *) o=$(echo $obligatorios | cut -d" " -f1) ;; esac
  limpiar; rm "$tmp/verificar/gates/$o.py";  esperar 2 "falta un gate obligatorio ($o)"
  limpiar; mv "$tmp/verificar/gates/$o.py" "$tmp/verificar/gates/_$o.py"
                                             esperar 2 "un gate obligatorio renombrado con _ ($o)"
  limpiar; gate_instancia "$o" 0;            esperar 2 "un gate obligatorio que se declara de instancia ($o)"
fi

exit "$fallas"
