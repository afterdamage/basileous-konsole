"""Generate Konsole .colorscheme files for Basileous Dark and Light."""

def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def mix(a, b, t):
    """Blend colour a toward b by t (0 = a, 1 = b)."""
    a, b = rgb(a), rgb(b)
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))

def fmt(h):
    return ",".join(str(c) for c in rgb(h))

FAINT = 0.35  # how far "faint" (SGR 2 / dim) colours fade toward the background

THEMES = {
    "Dark": {
        "background": "#150c0d", "lighter_background": "#1e1214",
        "foreground": "#eee6e8", "dark_foreground": "#958a8c",
        "bright_foreground": "#ffffff",
        # ANSI 0-7 normal / intense
        "ansi": [
            ("#1e1214", "#958a8c"),  # black   : lighter_background / muted
            ("#ff4d6d", "#ff7a92"),  # red     : blood
            ("#a6f26b", "#bcf590"),  # green   : absinthe
            ("#ffd166", "#ffdc8c"),  # yellow  : gold
            ("#6cb6ff", "#b48cff"),  # blue    : sapphire / amethyst
            ("#ff6ac1", "#ff8fd0"),  # magenta : rose
            ("#4de8e0", "#7aeee8"),  # cyan    : glacier
            ("#d4cacc", "#ffffff"),  # white   : light_foreground / bright_foreground
        ],
    },
    "Light": {
        "background": "#f8f3f3", "lighter_background": "#fffbfb",
        "foreground": "#1c1415", "dark_foreground": "#6f6466",
        "bright_foreground": "#000000",
        "ansi": [
            ("#1c1415", "#6f6466"),  # black   : foreground / muted
            ("#d6234a", "#b01a3c"),  # red     : blood
            ("#3f7d08", "#336806"),  # green   : absinthe
            ("#946500", "#7a5300"),  # yellow  : gold
            ("#1c66cc", "#7c4ddb"),  # blue    : sapphire / amethyst
            ("#c2288a", "#a01f72"),  # magenta : rose
            ("#087a75", "#066461"),  # cyan    : glacier
            ("#e5dbdc", "#fffbfb"),  # white   : darker_background / lighter_background
        ],
    },
}

def build(name, t):
    bg = t["background"]
    out = []

    def sec(title, colour):
        out.append(f"[{title}]\nColor={fmt(colour)}\n")

    sec("Background", bg)
    sec("BackgroundFaint", bg)
    sec("BackgroundIntense", t["lighter_background"])

    for i, (normal, intense) in enumerate(t["ansi"]):
        sec(f"Color{i}", normal)
        sec(f"Color{i}Faint", mix(normal, bg, FAINT))
        sec(f"Color{i}Intense", intense)

    sec("Foreground", t["foreground"])
    sec("ForegroundFaint", t["dark_foreground"])
    sec("ForegroundIntense", t["bright_foreground"])

    out.append(
        "[General]\n"
        "Anchor=0.5,0.5\n"
        "Blur=false\n"
        "ColorRandomization=false\n"
        f"Description=Basileous {name}\n"
        "FillStyle=Tile\n"
        "Opacity=1\n"
        "Wallpaper=\n"
        "WallpaperFlipType=NoFlip\n"
        "WallpaperOpacity=1\n"
    )
    return "\n".join(out)

if __name__ == "__main__":
    import os
    pass
    for name, theme in THEMES.items():
        path = f"Basileous-{name}.colorscheme"
        with open(path, "w") as f:
            f.write(build(name, theme))
        print("wrote", path)
