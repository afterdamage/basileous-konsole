# Basileous for Konsole

Dark and light [Basileous](https://basileous.com) colour schemes for KDE's Konsole terminal.

| Scheme | Background | Foreground | Accent |
|---|---|---|---|
| Basileous Dark | `#150c0d` stain | `#eee6e8` | `#ff4d6d` blood |
| Basileous Light | `#f8f3f3` stained cream | `#1c1415` | `#d6234a` blood |

## Install

```bash
git clone https://github.com/afterdamage/basileous-konsole
mkdir -p ~/.local/share/konsole
cp basileous-konsole/Basileous-*.colorscheme ~/.local/share/konsole/
```

Then open **Settings → Edit Current Profile → Appearance** and pick *Basileous Dark* or *Basileous Light*. Restart Konsole if they don't show up in the list.

## Palette mapping

| ANSI slot | Dark (normal → intense) | Light (normal → intense) |
|---|---|---|
| 0 black | `#1e1214` → `#958a8c` | `#1c1415` → `#6f6466` |
| 1 red (blood) | `#ff4d6d` → `#ff7a92` | `#d6234a` → `#b01a3c` |
| 2 green (absinthe) | `#a6f26b` → `#bcf590` | `#3f7d08` → `#336806` |
| 3 yellow (gold) | `#ffd166` → `#ffdc8c` | `#946500` → `#7a5300` |
| 4 blue (sapphire → amethyst) | `#6cb6ff` → `#b48cff` | `#1c66cc` → `#7c4ddb` |
| 5 magenta (rose) | `#ff6ac1` → `#ff8fd0` | `#c2288a` → `#a01f72` |
| 6 cyan (glacier) | `#4de8e0` → `#7aeee8` | `#087a75` → `#066461` |
| 7 white | `#d4cacc` → `#ffffff` | `#e5dbdc` → `#fffbfb` |

Faint (dim) variants are each colour blended 35% toward the background.

Konsole only has the 16 ANSI slots and no selection colour setting, so ember (orange), brown, accent and selection from the full Basileous palette aren't used here.

## Regenerating

The schemes are generated from the palette in `tools/generate.py`. After you edit it, run this from the repo root:

```bash
python3 tools/generate.py
```

## License

MIT — see [LICENSE](LICENSE).
