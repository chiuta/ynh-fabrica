#!/usr/bin/env bash
# Pregătește un runner EFEMER (GitHub Actions) pentru package_check, urmând pașii din README-ul package_check:
# dependențe, LXD (snap), grup lxd, inițializare cu btrfs, depozitul de imagini YunoHost.
# ATENȚIE: oprește Docker (intră în conflict cu LXD) și deschide FORWARD în iptables.
# Nu rula pe un server real cu Docker: scriptul refuză, cu excepția CI sau a argumentului --yes.
set -euo pipefail

if [ "${CI:-}" != "true" ] && [ "${1:-}" != "--yes" ]; then
  echo "Refuz: acest script oprește Docker și modifică iptables. Rulează-l doar pe un runner efemer (CI=true) sau cu --yes." >&2
  exit 1
fi

sudo apt-get update -qq
sudo apt-get install -y -qq lynx jq btrfs-progs

# Docker și LXD se bat pe rețea (firewall/dnsmasq); pe un runner aruncabil nu avem nevoie de Docker.
sudo systemctl stop docker.socket docker.service containerd 2>/dev/null || true
sudo iptables -P FORWARD ACCEPT || true

sudo snap install lxd 2>/dev/null || sudo snap refresh lxd || true
sudo ln -sf /snap/bin/lxc /usr/local/bin/lxc
sudo ln -sf /snap/bin/lxd /usr/local/bin/lxd
sudo usermod -a -G lxd "$USER"
sudo lxd waitready
sudo lxd init --auto --storage-backend=btrfs --storage-create-loop=15

# restul comenzilor rulează cu grupul lxd (fără repornire de sesiune)
sg lxd -c "lxc remote add yunohost https://repo.yunohost.org/incus --protocol simplestreams --public --accept-certificate" || true
sg lxd -c "lxc remote list"
