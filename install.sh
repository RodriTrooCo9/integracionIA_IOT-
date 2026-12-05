#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 2 || "$1" != --project ]]; then
    echo 'Uso: bash install.sh --project /ruta/al/proyecto'
    exit 2
fi

source_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
target_root="$(cd -- "$2" && pwd)"

if [[ ! -f "$target_root/AGENTS.md" ]]; then
    cp -n -- "$source_root/AGENTS.md" "$target_root/AGENTS.md"
fi
mkdir -p -- "$target_root/.agents/skills"
for skill_name in marco-teorico-sistemas tesis-capitulo-3-metodologia; do
    skill_path=".agents/skills/$skill_name"
    if mkdir -- "$target_root/$skill_path" 2>/dev/null; then
        cp -R -- "$source_root/$skill_path/." "$target_root/$skill_path/"
    fi

    if [[ ! -f "$target_root/$skill_path/SKILL.md" ]]; then
        echo "No se pudo instalar la habilidad en $target_root/$skill_path" >&2
        exit 1
    fi
    echo "Habilidad disponible en $target_root/$skill_path"
done
