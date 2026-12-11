#!/bin/sh
# Plante un bug dans la cible, le commit (c'est le « pré-loop » que le rollback doit restaurer), puis relance la cible.
set -eu
ROOT=$(cd "$(dirname "$0")/.." && pwd)
DEST="$ROOT/workspace/target"
BUG="${1:-}"
SRC="$ROOT/bugs/$BUG.py"
GIT="git -c user.name=iow-setup -c user.email=iow@localhost"

if [ -z "$BUG" ] || [ ! -f "$SRC" ]; then
  echo "usage : make break BUG=<nom>  —  bugs disponibles :"
  ls "$ROOT/bugs" | sed 's/\.py$//; s/^/  /'
  exit 1
fi
[ -d "$DEST/.git" ] || sh "$ROOT/scripts/setup_target.sh"

cp "$SRC" "$DEST/app.py"
cd "$DEST"
$GIT add app.py
$GIT commit -q -m "plant bug: $BUG"
docker restart iow-target >/dev/null 2>&1 || echo "(cible non démarrée : lance make up)"
echo "bug '$BUG' planté et commité"
