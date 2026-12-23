#!/usr/bin/env bash
# Suite DUO — installateur Linux (Jacques Branas, licence GNU GPL v3)
# Lancé par le fichier .run : propose une liste à cocher, puis installe chaque logiciel choisi
# (AppImage extraite : pas besoin de FUSE) avec son raccourci dans le menu des applications.
set -u
cd "$(dirname "$0")"
APPS=()
. ./apps.sh

# ---------- langue
L=$(printf '%s' "${LANG:-${LC_ALL:-fr}}" | cut -c1-2)
case "$L" in fr|en|es|pt|it|de|el|zh|ru|uk|ar|sq) ;; *) L=en ;; esac
eval "T=(\"\${T_${L}[@]}\")"
PICK=${T[0]}; INSTALLING=${T[1]}; DONE=${T[2]}; NONE=${T[3]}; UNINST=${T[4]}
desc() { eval "printf '%s' \"\${D_${L}_$1}\""; }
val() { eval "printf '%s' \"\${$1_$2}\""; }

# ---------- dossiers : tout le système si on est root, sinon l'utilisateur
if [ "$(id -u)" = 0 ]; then
  DEST=/opt/suite-duo; MENU=/usr/share/applications; ICONS=/usr/share/icons/hicolor/256x256/apps
else
  DEST="${XDG_DATA_HOME:-$HOME/.local/share}/suite-duo"; MENU="${XDG_DATA_HOME:-$HOME/.local/share}/applications"; ICONS="${XDG_DATA_HOME:-$HOME/.local/share}/icons/hicolor/256x256/apps"
fi
mkdir -p "$DEST" "$MENU" "$ICONS"

# ---------- choix des logiciels
GUI=""
if [ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ]; then
  if command -v zenity >/dev/null 2>&1; then GUI=zenity; elif command -v kdialog >/dev/null 2>&1; then GUI=kdialog; fi
fi
CHOSEN=""
if [ "${SUITE_DUO_ALL:-}" = 1 ]; then
  CHOSEN="${APPS[*]}"
elif [ "$GUI" = zenity ]; then
  args=(); for a in "${APPS[@]}"; do args+=(TRUE "$a" "$(val NAME "$a") $(val VER "$a")" "$(desc "$a")"); done
  CHOSEN=$(zenity --list --checklist --title="Suite DUO" --text="$PICK" --width=900 --height=520 \
    --column="✔" --column="id" --column="Suite DUO" --column="" --hide-column=2 --print-column=2 --separator=" " "${args[@]}") || exit 0
elif [ "$GUI" = kdialog ]; then
  args=(); for a in "${APPS[@]}"; do args+=("$a" "$(val NAME "$a") $(val VER "$a") — $(desc "$a")" on); done
  CHOSEN=$(kdialog --title "Suite DUO" --separate-output --checklist "$PICK" "${args[@]}" | tr '\n' ' ') || exit 0
elif command -v whiptail >/dev/null 2>&1 && [ -t 0 ]; then
  args=(); for a in "${APPS[@]}"; do args+=("$a" "$(val NAME "$a") $(val VER "$a")" ON); done
  CHOSEN=$(whiptail --title "Suite DUO" --checklist "$PICK" 20 70 10 "${args[@]}" 3>&1 1>&2 2>&3 | tr -d '"') || exit 0
else
  echo "Suite DUO — $PICK"; i=1
  for a in "${APPS[@]}"; do echo "  $i) $(val NAME "$a") $(val VER "$a")"; i=$((i+1)); done
  printf '1 2 3… / Entrée = tout : '; read -r rep || rep=""
  if [ -z "$rep" ]; then CHOSEN="${APPS[*]}"; else for n in $rep; do CHOSEN="$CHOSEN ${APPS[$((n-1))]:-}"; done; fi
fi
[ -z "${CHOSEN// /}" ] && { [ "$GUI" = zenity ] && zenity --info --text="$NONE" || echo "$NONE"; exit 0; }

# ---------- installation
LOG=$(mktemp); TMP=$(mktemp -d -p "$DEST" .extract.XXXXXX); trap 'rm -rf "$TMP"' EXIT
install_one() {
  a=$1; name=$(val NAME "$a"); file=$(val FILE "$a")
  echo "# $INSTALLING $name…"
  rm -rf "$TMP/squashfs-root" "$DEST/$a"
  ( cd "$TMP" && "$OLDPWD/$file" --appimage-extract >/dev/null 2>>"$LOG" ) || { echo "! $name" >>"$LOG"; return; }
  mv "$TMP/squashfs-root" "$DEST/$a"
  icon=$(ls "$DEST/$a"/*.png 2>/dev/null | head -n1); [ -z "$icon" ] && [ -e "$DEST/$a/.DirIcon" ] && icon="$DEST/$a/.DirIcon"
  [ -n "$icon" ] && cp -L "$icon" "$ICONS/suite-duo-$a.png"
  flags=""
  if [ -e "$DEST/$a/chrome-sandbox" ]; then           # logiciel Electron : bac à sable de Chromium
    if [ "$(id -u)" = 0 ]; then chown root:root "$DEST/$a/chrome-sandbox"; chmod 4755 "$DEST/$a/chrome-sandbox"; else flags=" --no-sandbox"; fi
  fi
  cat >"$MENU/suite-duo-$a.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=$name
Comment=$(desc "$a")
Exec="$DEST/$a/AppRun"$flags %U
Icon=suite-duo-$a
Terminal=false
Categories=$(val CAT "$a")
StartupWMClass=$name
EOF
  chmod +x "$MENU/suite-duo-$a.desktop"
}
run_all() { n=0; set -- $CHOSEN; total=$#; for a in "$@"; do install_one "$a"; n=$((n+1)); echo $((n*100/total)); done; }
if [ "$GUI" = zenity ]; then run_all | zenity --progress --title="Suite DUO" --auto-close --percentage=0 --width=480 || true
else run_all | grep '^#' | sed 's/^# //'; fi

# ---------- désinstallation
cat >"$DEST/desinstaller-suite-duo.sh" <<EOF
#!/usr/bin/env bash
rm -f "$MENU"/suite-duo-*.desktop "$ICONS"/suite-duo-*.png
rm -rf "$DEST"
echo "Suite DUO : OK"
EOF
chmod +x "$DEST/desinstaller-suite-duo.sh"
command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database "$MENU" >/dev/null 2>&1 || true
command -v gtk-update-icon-cache >/dev/null 2>&1 && gtk-update-icon-cache -q "$(dirname "$(dirname "$ICONS")")" >/dev/null 2>&1 || true

MSG="$DONE

$UNINST
$DEST/desinstaller-suite-duo.sh"
if grep -q '^!' "$LOG"; then MSG="$MSG

$(grep '^!' "$LOG" | tr '\n' ' ')"; fi
case "$GUI" in zenity) zenity --info --title="Suite DUO" --width=480 --text="$MSG" ;; kdialog) kdialog --title "Suite DUO" --msgbox "$MSG" ;; *) echo; echo "$MSG" ;; esac
rm -f "$LOG"
