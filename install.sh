#!/usr/bin/env bash
# Backs up the current setup, installs zorin-dash if missing and copies the layouts.
set -euo pipefail

if [ "$(id -u)" -eq 0 ]; then
    echo "Run without sudo: ./install.sh (you will be asked for your password when needed)." >&2
    exit 1
fi

cd "$(dirname "$(readlink -f "$0")")"

DEST="/usr/lib/python3/dist-packages/zorin_appearance/Layouts"
REQUIRED_PACKAGES=(
    gnome-shell-extension-zorin-dash
    gnome-shell-extension-zorin-hide-activities-move-clock
)

[ -d "$DEST" ] || { echo "Directory not found: $DEST" >&2; exit 1; }
ls layouts/*.py >/dev/null 2>&1 || { echo "No files found in layouts/*.py" >&2; exit 1; }

is_installed() {
    dpkg-query -W -f='${Status}' "$1" 2>/dev/null | grep -q "install ok installed"
}

# ---- 1. Backup -------------------------------------------------------------
if ! command -v dconf >/dev/null; then
    echo "Installing dconf-cli, required for the backup..."
    sudo apt-get install --no-remove dconf-cli
fi

mkdir -p "$HOME/zorin-layouts-backup"
BACKUP="$(mktemp -d "$HOME/zorin-layouts-backup/$(date +%Y%m%d-%H%M%S)-XXXX")"
echo "Creating backup in $BACKUP..."
dconf dump /org/gnome/shell/ > "$BACKUP/shell.dconf"
dconf dump /org/gnome/desktop/interface/ > "$BACKUP/interface.dconf"
dconf dump /org/gnome/desktop/wm/preferences/ > "$BACKUP/wm.dconf"
cp -a "$DEST" "$BACKUP/Layouts"
for file in layouts/*.py; do
    name="$(basename "$file")"
    [ -e "$DEST/$name" ] || echo "$name"
done > "$BACKUP/added.txt"
touch "$BACKUP/complete"   # only exists if the whole backup succeeded

# ---- 2. Dependencies -------------------------------------------------------
MISSING=()
for package in "${REQUIRED_PACKAGES[@]}"; do
    is_installed "$package" || MISSING+=("$package")
done

if [ "${#MISSING[@]}" -eq 0 ]; then
    echo "All required extensions are already installed."
else
    echo "Installing: ${MISSING[*]}"
    sudo apt-get update
    sudo apt-get install --no-remove "${MISSING[@]}"
    echo "IMPORTANT: log out and log back in before using the layouts."
fi

# ---- 3. Layouts ------------------------------------------------------------
echo "Copying layout scripts to $DEST..."
sudo cp layouts/*.py "$DEST/"

echo "Compiling Python files..."
sudo python3 -m compileall "$DEST/"

echo "Done! Open Zorin Appearance to switch layouts."
echo "To undo: ./restore.sh \"$BACKUP\""
