"""Builds the SVG images used by the GitHub profile README (light and dark versions).

Run from this folder:  python build_assets.py
Edit the PROJECTS, LINKS and BADGES lists below, then run it again.
"""
import os
import textwrap
from html import escape

FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"

THEMES = {
    "light": {"bg": "#F3F5FA", "line": "#D9DFEC", "ink": "#121A2E", "muted": "#55607A", "accent": "#2B59C3"},
    "dark": {"bg": "#131924", "line": "#2A3344", "ink": "#E8ECF4", "muted": "#A3ADC2", "accent": "#8EA8FF"},
}

ICONS = {
    "chart": "M2 21h20M5 21V11M10 21V4M15 21v-7M20 21V8",
    "calendar": "M5 5h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2zM3 10h18M8 3v4M16 3v4M9 15l2 2 4-4",
    "book": "M6 3h11a2 2 0 0 1 2 2v16H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zM8 8h7M8 12h7M8 16h4",
    "water": "M12 3c2.5 3 4 5 4 7a4 4 0 0 1-8 0c0-2 1.5-4 4-7zM2 17c2-2 4-2 6 0s4 2 6 0 4-2 6 0M2 21c2-2 4-2 6 0s4 2 6 0 4-2 6 0",
    "shield": "M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6zM9 12l2 2 4-4",
    "mail": "M4 5h16a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zM3 7l9 6 9-6",
    "globe": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z",
}
LINKEDIN = ("M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05"
            "c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13z"
            "m1.78 13.02H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45"
            "c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z")

PROJECTS = [
    ("chelsea", "chart", "Data", "Chelsea Season Analytics",
     "Python ETL from Understat and FBref into a PostgreSQL star schema, with a Power BI dashboard of all 59 games."),
    ("felda-booking", "calendar", "Web app", "FELDA Training Centre Booking",
     "One booking platform for five training centres and 112 facilities, built during my internship."),
    ("logbook", "book", "Web app", "Internship Logbook",
     "A personal Flask app I use to keep a daily internship logbook, with a calendar and an entry editor."),
    ("flood", "water", "Embedded", "Flood Detection System",
     "STM32 water level sensors that send live readings over an ESP32 to a ThingSpeak dashboard."),
    ("bruteforce", "shield", "Security", "Brute Force Detection",
     "Custom Suricata IPS rules that flag repeated failed logins and block the attacker, tested on DVWA."),
]

LINKS = [("linkedin", "LinkedIn", None), ("email", "Email", "mail")]

BADGES = [("industrial-training", "Industrial Training"), ("group-leader", "Group Leader")]


def text_w(s, size, bold=False):
    """Rough text width for the system sans fonts GitHub renders with."""
    per = 0.56 if bold else 0.53
    return len(s) * size * per


def svg(w, h, label, body):
    t = escape(label)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>\n')


def banner(c):
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="1.3"/>' for x in range(860, 1261, 22) for y in range(22, 245, 22))
    traces = ('<path d="M880 66h120l22 22h110M880 154h66l22-22h154l22 22h60M968 220h110l22-22h96" fill="none" '
              f'stroke="{c["accent"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>'
              f'<g fill="{c["accent"]}"><circle cx="1132" cy="88" r="5"/><circle cx="1220" cy="154" r="5"/>'
              '<circle cx="1196" cy="198" r="5"/><circle cx="880" cy="66" r="5"/><circle cx="880" cy="154" r="5"/>'
              '<circle cx="968" cy="220" r="5"/></g>')
    fade = ('<defs><clipPath id="c"><rect width="1280" height="260" rx="14"/></clipPath>'
            f'<linearGradient id="f" x1="0" x2="1"><stop offset="0" stop-color="{c["bg"]}"/>'
            f'<stop offset="1" stop-color="{c["bg"]}" stop-opacity="0"/></linearGradient></defs>')
    body = (fade + '<g clip-path="url(#c)">'
            f'<rect width="1280" height="260" fill="{c["bg"]}"/>'
            f'<g fill="{c["accent"]}" opacity=".25">{dots}</g>{traces}'
            '<rect x="840" width="140" height="260" fill="url(#f)"/>'
            f'<rect x=".5" y=".5" width="1279" height="259" rx="14" fill="none" stroke="{c["line"]}"/>'
            f'<text x="64" y="122" font-family="{FONT}" font-size="64" font-weight="700" fill="{c["ink"]}">Hakeem Nazri</text>'
            f'<text x="66" y="172" font-family="{FONT}" font-size="26" fill="{c["accent"]}">'
            'Data · Embedded systems · IC design · Security</text>'
            f'<text x="66" y="210" font-family="{FONT}" font-size="18" fill="{c["muted"]}">Computer Engineering, UTeM · Putrajaya, Malaysia</text>'
            '</g>')
    return svg(1280, 260, "Hakeem Nazri. Computer engineering: data, embedded systems, IC design and security", body)


def card(c, icon, tag, title, desc):
    lines = textwrap.wrap(desc, 58)[:2]
    tw = text_w(tag, 12) + 24
    body = (f'<rect x="6.5" y="6.5" width="487" height="159" rx="12" fill="{c["bg"]}" stroke="{c["line"]}"/>'
            f'<rect x="30" y="26" width="40" height="40" rx="10" fill="none" stroke="{c["accent"]}" stroke-opacity=".5"/>'
            f'<path d="{ICONS[icon]}" transform="translate(38 34)" fill="none" stroke="{c["accent"]}" '
            'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="{470 - tw:.1f}" y="30.5" width="{tw:.1f}" height="23" rx="11.5" fill="none" '
            f'stroke="{c["accent"]}" stroke-opacity=".6"/>'
            f'<text x="{470 - tw / 2:.1f}" y="46.5" text-anchor="middle" font-family="{FONT}" font-size="12" '
            f'fill="{c["accent"]}">{escape(tag)}</text>'
            f'<text x="30" y="102" font-family="{FONT}" font-size="22" font-weight="700" fill="{c["ink"]}">{escape(title)}</text>')
    for i, line in enumerate(lines):
        body += (f'<text x="30" y="{128 + i * 20}" font-family="{FONT}" font-size="15" '
                 f'fill="{c["muted"]}">{escape(line)}</text>')
    return svg(500, 172, f"{title}. {desc}", body)


def pill(c, key, label, icon):
    w = round(text_w(label, 15, True) + 72)
    mark = (f'<path d="{LINKEDIN}" transform="translate(20 14) scale(.6667)" fill="{c["ink"]}"/>' if key == "linkedin"
            else f'<path d="{ICONS[icon]}" transform="translate(20 10)" fill="none" stroke="{c["ink"]}" '
                 'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>')
    body = (f'<rect x="4.5" y="4.5" width="{w - 9}" height="35" rx="17.5" fill="none" stroke="{c["ink"]}" stroke-opacity=".5"/>'
            f'{mark}<text x="46" y="27.5" font-family="{FONT}" font-size="15" font-weight="600" fill="{c["ink"]}">{escape(label)}</text>')
    return svg(w, 44, label, body), w


def badge(c, label):
    w = round(text_w(label, 11, True) + 18)
    body = (f'<rect x=".5" y=".5" width="{w - 1}" height="19" rx="9.5" fill="{c["accent"]}" fill-opacity=".12" '
            f'stroke="{c["accent"]}" stroke-opacity=".5"/>'
            f'<text x="{w / 2:.1f}" y="14" text-anchor="middle" font-family="{FONT}" font-size="11" '
            f'font-weight="600" fill="{c["accent"]}">{escape(label)}</text>')
    return svg(w, 20, label, body), w


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    sizes = {}
    for mode, c in THEMES.items():
        suffix = "" if mode == "light" else "-dark"
        write(os.path.join(here, "assets", f"banner-{mode}.svg"), banner(c))
        for slug, icon, tag, title, desc in PROJECTS:
            write(os.path.join(here, "assets", "cards", f"{slug}{suffix}.svg"), card(c, icon, tag, title, desc))
        for key, label, icon in LINKS:
            content, w = pill(c, key, label, icon)
            sizes[key] = w
            write(os.path.join(here, "assets", "links", f"{key}{suffix}.svg"), content)
        for key, label in BADGES:
            content, w = badge(c, label)
            sizes[key] = w
            write(os.path.join(here, "assets", "badges", f"{key}{suffix}.svg"), content)
    for key, w in sizes.items():
        print(f"{key}: width {w}")


if __name__ == "__main__":
    main()
