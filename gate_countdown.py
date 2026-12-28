"""Live GATE 2027 countdown wallpaper for GNOME on Linux (standard library only)."""

from __future__ import annotations

import html
import shutil
import subprocess
import time
from datetime import date, datetime
from pathlib import Path

# IIT Madras has announced the exam window (6–21 February 2027), but the
# individual CSE paper date has not been announced. Count to the window's start.
EXAM_START = datetime(2027, 2, 6)
UPDATE_SECONDS = 60
WALLPAPER_DIR = Path.home() / ".local/share/gate-countdown"

QUOTES = [
    "जिस दिन मन न करे, उसी दिन पढ़ना सबसे ज़रूरी है।",
    "समय किसी का इंतज़ार नहीं करता; परीक्षा तय समय पर होती है।",
    "सपना बड़ा है, तो बहाने छोटे करने होंगे।",
    "किस्मत के भरोसे मत बैठो; अपनी तैयारी पर भरोसा रखो।",
    "दुनिया को दिखाने से पहले, खुद को साबित करो।",
    "हर बार जब आलस चुनते हो, लक्ष्य से एक कदम दूर हो जाते हो।",
    "रोज़ थोड़ा आगे बढ़ना, कभी-कभार बहुत आगे बढ़ने से बेहतर है।",
    "गलत जवाब हार नहीं, सही जवाब तक पहुँचने का रास्ता है।",
    "रटकर सवाल पहचानोगे; समझकर उन्हें हल करोगे।",
    "दूसरों की रफ़्तार मत देखो; अपनी मंज़िल की ओर चलते रहो।",
    "जो विषय आज मुश्किल लगता है, वही कल तुम्हारी ताकत बन सकता है।",
    "एक बार पढ़ना शुरुआत है; बार-बार दोहराना महारत है।",
    "लेक्चर देखने से नहीं, सवाल हल करने से तैयारी का पता चलता है।",
    "खुद पर भरोसा रखो, और अपनी गलतियों से सीखते रहो।",
    "थक जाना स्वाभाविक है; हार मानना ज़रूरी नहीं।",
    "आज का एक ईमानदार घंटा, कल के पछतावे से बेहतर है।",
    "मॉक टेस्ट में गलतियाँ पहचानो, ताकि परीक्षा में उन्हें न दोहराओ।",
    "नतीजा देर से मिले, फिर भी मेहनत जारी रखो।",
    "लक्ष्य तुम्हारा है, तो तैयारी की ज़िम्मेदारी भी तुम्हारी है।",
    "जब मन भटके, लक्ष्य याद करो और अगला सवाल हल करो।",
]


def make_svg(now: datetime) -> str:
    remaining = max(0, int((EXAM_START - now).total_seconds()))
    days, rem = divmod(remaining, 86400)
    hours, rem = divmod(rem, 3600)
    minutes = rem // 60
    # Select one quote per six-hour block; countdown itself refreshes each minute.
    six_hour_slot = int(now.timestamp() // (6 * 60 * 60))
    safe_quote = html.escape(QUOTES[six_hour_slot % len(QUOTES)])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0b1120"/><stop offset="1" stop-color="#172b42"/></linearGradient><radialGradient id="glow"><stop stop-color="#075985" stop-opacity=".42"/><stop offset="1" stop-color="#075985" stop-opacity="0"/></radialGradient></defs>
<rect width="1920" height="1080" fill="url(#bg)"/><circle cx="1510" cy="190" r="670" fill="url(#glow)"/>
<path d="M150 0v1080M1770 0v1080" stroke="#38bdf8" stroke-opacity=".12" stroke-width="2"/>
<g text-anchor="middle" font-family="Noto Sans Devanagari, Nirmala UI, sans-serif">
<text x="960" y="210" fill="#38bdf8" font-size="30" font-weight="bold" letter-spacing="5">GATE 2027  •  COMPUTER SCIENCE</text>
<text x="960" y="345" fill="#fbbf24" font-size="48" font-weight="bold">आपका लक्ष्य: 70+ अंक</text>
<g fill="#38bdf8" font-size="112" font-weight="bold">
<text x="550" y="545">{days:03d}</text><text x="960" y="545">{hours:02d}</text><text x="1370" y="545">{minutes:02d}</text></g>
<g fill="#94a3b8" font-size="27"><text x="550" y="600">दिन</text><text x="960" y="600">घंटे</text><text x="1370" y="600">मिनट</text></g>
<text x="960" y="715" fill="#38bdf8" font-size="24" font-weight="bold">लक्ष्य पर नज़र • तैयारी में दम</text>
<text x="960" y="790" fill="#f1f5f9" font-size="34" font-weight="bold">{safe_quote}</text>
<text x="960" y="970" fill="#94a3b8" font-size="20">GATE 2027 परीक्षा अवधि: 6–21 फ़रवरी  •  अभी उलटी गिनती 6 फ़रवरी तक</text>
</g></svg>'''


def set_gnome_wallpaper(svg_path: Path) -> None:
    uri = svg_path.as_uri()
    subprocess.run(
        ["gsettings", "set", "org.gnome.desktop.background", "picture-uri", uri],
        check=True,
    )
    subprocess.run(
        ["gsettings", "set", "org.gnome.desktop.background", "picture-uri-dark", uri],
        check=True,
    )
    subprocess.run(
        ["gsettings", "set", "org.gnome.desktop.background", "picture-options", "zoom"],
        check=True,
    )


def main() -> None:
    if shutil.which("gsettings") is None:
        raise SystemExit("GNOME gsettings was not found. This wallpaper program is for GNOME on Linux.")
    WALLPAPER_DIR.mkdir(parents=True, exist_ok=True)
    print("GATE countdown wallpaper is running. Press Ctrl+C to stop.")
    try:
        while True:
            now = datetime.now()
            # A new file URL makes GNOME reload the updated image each minute.
            svg_path = WALLPAPER_DIR / f"wallpaper-{int(time.time())}.svg"
            svg_path.write_text(make_svg(now), encoding="utf-8")
            set_gnome_wallpaper(svg_path)
            cutoff = time.time() - 2 * 86400
            for old_file in WALLPAPER_DIR.glob("wallpaper-*.svg"):
                if old_file != svg_path and old_file.stat().st_mtime < cutoff:
                    old_file.unlink(missing_ok=True)
            time.sleep(UPDATE_SECONDS - (int(time.time()) % UPDATE_SECONDS))
    except KeyboardInterrupt:
        print("\nStopped. The last countdown image remains as your desktop wallpaper.")


if __name__ == "__main__":
    main()
