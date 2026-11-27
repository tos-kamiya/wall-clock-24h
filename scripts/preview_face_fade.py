"""Preview the noon/midnight face cross-fade of the desktop clock.

Launches the normal desktop clock, but with a simulated clock that starts a
few seconds before the switch and loops, so the fade can be watched without
waiting until 12:00 or 0:00.

    uv run python scripts/preview_face_fade.py              # noon, real speed
    uv run python scripts/preview_face_fade.py --at 0       # midnight
    uv run python scripts/preview_face_fade.py --speed 0.25 # slow motion
"""

from __future__ import annotations

import argparse
import signal
import sys
import time
from datetime import datetime, timedelta

from PySide6.QtWidgets import QApplication

import wall_clock_24h.app as app


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--at", type=int, choices=(12, 0), default=12,
                        help="switch to preview: 12 (noon) or 0 (midnight); default 12")
    parser.add_argument("--speed", type=float, default=1.0,
                        help="playback speed, e.g. 0.25 for slow motion; default 1")
    parser.add_argument("--lead", type=float, default=3.0,
                        help="seconds shown before the switch; default 3")
    parser.add_argument("--after", type=float, default=4.0,
                        help="seconds shown after the switch before looping; default 4")
    args = parser.parse_args()
    if args.speed <= 0:
        parser.error("--speed must be positive")

    today = datetime.now().replace(minute=0, second=0, microsecond=0)
    switch = today.replace(hour=args.at)
    start = switch - timedelta(seconds=args.lead)
    period = args.lead + args.after
    real_start = time.monotonic()

    class SimulatedDateTime(datetime):
        @classmethod
        def now(cls, tz=None):  # type: ignore[override]
            elapsed = ((time.monotonic() - real_start) * args.speed) % period
            t = start + timedelta(seconds=elapsed)
            t = cls(t.year, t.month, t.day, t.hour, t.minute, t.second, t.microsecond)
            return t.astimezone(tz) if tz is not None else t

    # app.py reads the time only through its module-level ``datetime``.
    app.datetime = SimulatedDateTime

    signal.signal(signal.SIGINT, signal.SIG_DFL)  # let Ctrl+C quit the Qt loop
    qt_app = QApplication(sys.argv)
    window = app.WallClock()
    window.setWindowTitle("24-hour Wall Clock (fade preview)")
    window.show()
    print(f"Previewing the {args.at:02d}:00 switch at {args.speed}x "
          f"(fade {app._FACE_FADE_SECONDS}s); close the window or press Ctrl+C to quit.")
    return qt_app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
