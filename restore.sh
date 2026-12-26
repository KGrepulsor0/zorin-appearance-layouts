#!/usr/bin/env bash
# Reverts install.sh using a backup. Does not uninstall packages.
set -euo pipefail

if [ "$(id -u)" -eq 0 ]; then
    echo "Run without sudo: ./restore.sh BACKUP_DIR" >&2
    exit 1
fi

DEST="/usr/lib/python3/dist-packages/zorin_appearance/Layouts"
BACKUP="${1:-}"

if [ -z "$BACKUP" ] || [ ! -f "$BACKUP/complete" ]; then
    echo "Usage: ./restore.sh BACKUP_DIR" >&2
    echo "Available backups:" >&2
    ls -d "$HOME"/zorin-layouts-backup/*/ 2>/dev/null >&2 || echo "  (none)" >&2
    exit 1
fi

read -r -p "Restore files and settings from $BACKUP? [y/N] " answer
[ "$answer" = "y" ] || exit 1

# Files: remove what install.sh added and put back what was there before.
while IFS= read -r name; do
    [ -n "$name" ] && sudo rm -f -- "$DEST/$name"
done < "$BACKUP/added.txt"
sudo cp -a "$BACKUP/Layouts/." "$DEST/"
sudo chown -R root:root "$DEST"

# Desktop settings.
restore_dir() {
    dconf reset -f "$1"
    dconf load "$1" < "$BACKUP/$2"
}
restore_dir /org/gnome/shell/ shell.dconf
restore_dir /org/gnome/desktop/interface/ interface.dconf
restore_dir /org/gnome/desktop/wm/preferences/ wm.dconf

echo "Restore finished. Log out and log back in."
