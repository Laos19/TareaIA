#!/usr/bin/env bash
# Copia este repositorio (ramas, tags e historial completo) al repositorio que crea GitHub Classroom
# al aceptar la asignación «si784-2026-ii-proyecto». Así el docente ve el código, los workflows,
# los reportes y el historial de contribuciones de ambos integrantes.
#
# Uso:  scripts/classroom/subir-a-classroom.sh https://github.com/UPT-FAING-EPIS/<repo-de-la-asignacion>.git
set -euo pipefail
destino="${1:?Indique la URL del repositorio de la asignación}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git clone --bare "$(git config --get remote.origin.url)" "$tmp/repo.git"
cd "$tmp/repo.git"
# Solo ramas y tags (no refs de pull requests, que GitHub no acepta).
git push "$destino" '+refs/heads/*:refs/heads/*' '+refs/tags/*:refs/tags/*'
echo "Listo: $destino tiene el mismo código, historial, ramas y tags."
