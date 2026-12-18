#!/usr/bin/env bash
# Arranque de UT3 en la carpeta hotel-hadoop. Solo ajusta volúmenes vacíos.
set -euo pipefail
cd "$(dirname "$0")"
for par in namenode:name datanode:data; do
  servicio=${par%:*}
  ruta=/tmp/hadoop-root/dfs/${par#*:}
  ejecutar() { docker compose run --rm --no-deps -T --entrypoint bash "$servicio" -c "$1" bash "$ruta"; }
  if ! ejecutar 'id; ls -ld "$1"; test -w "$1"'; then
    propietario=$(ejecutar 'printf "%s:%s" "$(id -u)" "$(id -g)"')
    [[ $propietario =~ ^[0-9]+:[0-9]+$ ]]
    docker compose run --rm --no-deps -T --user 0 --entrypoint bash "$servicio" -c '
      set -eu
      test -d "$1"
      contenido=$(ls -A "$1")
      if [ -n "$contenido" ]; then echo "Volumen con datos: revisar permisos sin reformatear" >&2; exit 1; fi
      chown "$2" "$1"
    ' bash "$ruta" "$propietario"
    ejecutar 'test -w "$1"'
  fi
done
if ! docker compose run --rm --no-deps -T --entrypoint bash namenode -c 'test -s /tmp/hadoop-root/dfs/name/current/VERSION'; then
  for par in namenode:name datanode:data; do
    ruta=/tmp/hadoop-root/dfs/${par#*:}
    docker compose run --rm --no-deps -T --entrypoint bash "${par%:*}" -c '
      set -eu
      contenido=$(ls -A "$1")
      if [ -n "$contenido" ]; then echo "Hay datos sin metadatos completos. No se formatea." >&2; exit 1; fi
    ' bash "$ruta"
  done
  docker compose run --rm --no-deps -T namenode hdfs namenode -format -nonInteractive
fi
docker compose up -d
