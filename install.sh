#!/bin/sh
set -e

REPO_URL="https://github.com/bbassett/stoplight.git"
INSTALL_DIR="/home/stoplight/stoplight"
SERVICE_NAME="stoplight.service"

echo "Installing dependencies..."
sudo apt-get update
sudo apt-get install -y git python3-gpiozero

if [ -d "$INSTALL_DIR/.git" ]; then
    echo "Updating existing checkout at $INSTALL_DIR..."
    git -C "$INSTALL_DIR" fetch --depth 1 origin main
    git -C "$INSTALL_DIR" reset --hard origin/main
else
    echo "Cloning repo into $INSTALL_DIR..."
    sudo rm -rf "$INSTALL_DIR"
    git clone --depth 1 "$REPO_URL" "$INSTALL_DIR"
    sudo chown -R "$(whoami)":"$(whoami)" "$INSTALL_DIR"
fi

echo "Installing systemd service..."
sudo cp "$INSTALL_DIR/$SERVICE_NAME" "/etc/systemd/system/$SERVICE_NAME"
sudo systemctl daemon-reload
sudo systemctl enable "$SERVICE_NAME"
sudo systemctl restart "$SERVICE_NAME"

echo "Done. Status:"
sudo systemctl status "$SERVICE_NAME" --no-pager
