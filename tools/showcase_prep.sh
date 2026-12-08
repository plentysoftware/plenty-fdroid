#!/bin/bash
# Gets the emulator ready for one app's showcase pictures (the Showcase workflow runs this before showcase.py):
# something to show for the apps that don't take it from the test household.
#   bash tools/showcase_prep.sh <slug> <apk>
slug="$1"
case "$slug" in
  weather)
    # Townsville, so the Bureau of Meteorology's forecast, radar and warnings show
    adb emu geo fix 146.8169 -19.2590 || true
    # an Australian region (the emulator starts as US English, which shows Fahrenheit): the system locale, then the
    # screen's software restarted to take it
    adb root >/dev/null 2>&1 || true
    adb shell "setprop persist.sys.locale en-AU; setprop persist.sys.language en; setprop persist.sys.country AU" || true
    adb shell "stop; start" || true
    adb wait-for-device
    for i in $(seq 1 60); do
      [ "$(adb shell getprop sys.boot_completed | tr -d '\r')" = "1" ] && break
      sleep 2
    done
    sleep 10
    ;;
  gallery)
    # a dozen photos to look at (free-to-use photos from picsum.photos), in the camera folder
    mkdir -p /tmp/photos
    for i in $(seq 1 12); do
      curl -sL --max-time 30 "https://picsum.photos/seed/plenty$i/1200/1600.jpg" -o "/tmp/photos/PXL_2026112${i}_09410$i.jpg" || true
    done
    adb shell mkdir -p /sdcard/DCIM/Camera
    for f in /tmp/photos/*.jpg; do [ -s "$f" ] && adb push "$f" /sdcard/DCIM/Camera/ >/dev/null; done
    adb shell content call --method scan_volume --uri content://media --arg external_primary >/dev/null 2>&1 || true
    sleep 5
    ;;
esac
exit 0
