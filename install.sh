#!/usr/bin/env bash
set -e

DEST="/usr/lib/python3/dist-packages/zorin_appearance/Layouts"

echo "Copying layout scripts to $DEST..."
sudo cp layouts/*.py "$DEST/"

echo "Compiling Python files..."
sudo python3 -m compileall "$DEST/"

echo "Holding package to prevent update overwrites..."
sudo apt-mark hold zorin-appearance

echo "Done! Open Zorin Appearance to switch layouts."
