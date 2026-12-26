## Compatibility

Tested on **Zorin OS 18.2 Core**. Other versions have not been tested.

## Installation

```bash
git clone https://github.com/claudiovilarim/zorin-appearance-layouts.git
cd zorin-appearance-layouts
./install.sh
```

Do not run it with `sudo`; you will be asked for your password when needed.
The script:

- backs up your desktop settings and the original `Layouts` folder;
- installs `gnome-shell-extension-zorin-dash` if it is missing;
- copies the layouts into Zorin Appearance.

If `zorin-dash` was just installed, log out and log back in before switching layouts.

## Restoring a backup

Backups are stored in `~/zorin-layouts-backup/`, one folder per installation.

```bash
ls ~/zorin-layouts-backup/
./restore.sh ~/zorin-layouts-backup/BACKUP_FOLDER
```

Confirm with `y`, then log out and log back in. This restores files and settings
but does not uninstall packages.

> **Warning:** the restore script has not been fully tested yet.

If you have run the installer more than once, later backups already include the
added layouts. Use the oldest one.


## Disclaimer

Independent community project, not affiliated with or endorsed by Zorin Group.
Use at your own risk.
