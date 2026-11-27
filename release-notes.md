# wall-clock-24h Release Notes

## 0.3.1 - 2026-11-28

- Cross-fade the dial over 0.5 seconds at noon and midnight when it switches
  between the 0–11 and 12–23 faces, instead of changing instantly. This
  applies to all three editions.
- Add S/M/L size presets (280, 400 and 560 px) to the desktop app menu,
  matching the GNOME widget.
- Document the date on the dial in both READMEs and update the screenshot.

## 0.3.0 - 2026-08-17

- Add a GNOME Shell desktop widget edition that draws the clock on the
  wallpaper. Drag it to move, scroll on it to resize, and right-click it to
  open the settings.
- In the GNOME widget, add a panel menu to toggle the clock between the
  wallpaper and the front of all windows, so it can be dragged when Desktop
  Icons NG is enabled, and to choose an S/M/L size.
- Show the date (MM/DD and weekday) above the hub on all three editions.
- Bring the standalone HTML clock up to date with the desktop app and rename
  it to `wall-clock-24h.html`.
- Describe the three editions at the top of both READMEs, before the install
  steps, and improve the Japanese README wording.

## 0.2.1 - 2026-08-07

- Lengthen the hour, minute and second hands.
- Document installation with `pipx` and add a Japanese README and a
  screenshot.

## 0.2.0 - 2026-08-07

- Switch the menu and the About dialog to English.
- Draw the hour numerals and the time zone with a white outline, and draw the
  numerals above the hands so they stay legible.
- Enlarge the time zone label and lighten the minute hand.

## 0.1.0 - 2026-08-07

- First release: a frameless, translucent 24-hour analog wall clock for the
  desktop, written with PySide6. Morning shows 0–11 and afternoon shows
  12–23, with the current hour highlighted.
- Keep the 0–3 (morning) or 12–15 (afternoon) quarter of the outer ring flat
  and shade only the rest of the dial.
- Add a menu item that shows the version.
