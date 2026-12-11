#!/bin/sh
# Crée workspace/target : copie de target-template, transformée en repo Git autonome.
set -eu
ROOT=$(cd "$(dirname "$0")/.." && pwd)
DEST="$ROOT/workspace/target"
GIT="git -c user.name=iow-setup -c user.email=iow@localhost"

if [ -d "$DEST/.git" ]; then
  echo "cible déjà initialisée : $DEST"
  exit 0
fi

mkdir -p "$DEST"
cp -R "$ROOT/target-template/." "$DEST/"
cd "$DEST"
git init -q -b main
$GIT add -A
$GIT commit -q -m "initial target"
echo "cible initialisée : $DEST"
