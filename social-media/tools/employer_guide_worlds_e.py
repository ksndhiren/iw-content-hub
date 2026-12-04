"""Fifth bank of employer guide design worlds (week 28+). Registered into
employer_guide_worlds.WORLDS alongside banks 1-4.

    puzzle      - interlocking jigsaw pieces: the buddy is the piece that fits
    periodic    - a periodic table: every part of the role is an element tile
    greenhouse  - terracotta pots under glass: each habit grows the plant taller
    reportcard  - an end-of-term school report, ticks and a teacher's comment
    recipe      - a recipe card on a gingham cloth: ingredients, method, chef's tip
"""
import lanes_common as L
import lane_employer_guide as E
import employer_guide_worlds as A
from employer_guide_worlds_b import logo
from employer_guide_worlds_c import kick, step_label, SERIF

ab, pill, hi_wrap, check, photo = A.ab, A.pill, A.hi_wrap, A.check, E.photo


def _spot(name, size):
    return f"<svg viewBox='0 0 200 200' width='{size}' height='{size}'>{E.SPOTS[name]}</svg>"


def _photo_div(pid, w, h, extra="", pos="center 30%"):
    return (f"<div style='width:{w}px;height:{h}px;background:url({photo(pid)}) {pos}/cover;{extra}'></div>")


# =====================================================================================
#  PUZZLE - the buddy is the piece that makes the picture fit
# =====================================================================================
Z_BG, Z_TEAL, Z_CORAL, Z_INK, Z_CREAM, Z_SUN = "#DDF3EE", "#12968F", "#FF7A59", "#12302E", "#FFF9F0", "#FFC94A"


def _z_bg():
    # faint jigsaw grid: squares with a knob on two sides
    return ("<svg style='position:absolute;left:0;top:0;' width='1080' height='1350'><defs>"
            "<pattern id='zp' width='180' height='180' patternUnits='userSpaceOnUse'>"
            "<path d='M0 0H70a20 20 0 1 1 40 0H180V70a20 20 0 1 0 0 40V180' fill='none' stroke='#12968F' stroke-opacity='.12' stroke-width='3'/>"
            "</pattern></defs>"
            f"<rect width='1080' height='1350' fill='{Z_BG}'/><rect width='1080' height='1350' fill='url(#zp)'/></svg>")


def _knob(x, y, r, color, border=""):
    return f"<div style='{ab(x - r, y - r, 2 * r, 2 * r)}border-radius:50%;background:{color};{border}'></div>"


def puzzle_cover(g):
    t = _z_bg() + logo(True) + kick(g["kicker"], Z_TEAL)
    t += (f"<div style='{ab(56, 196, 968)}'>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:70px;line-height:1.02;letter-spacing:-2px;color:{Z_INK};\">{g['title_pre']}</div>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:124px;line-height:1;letter-spacing:-5px;color:{Z_TEAL};margin-top:4px;\">{g['title_hi']}</div>"
          f"<div style=\"font-family:'DM Sans';font-weight:700;font-size:36px;line-height:1.3;color:{Z_INK};margin-top:22px;width:968px;\">{g['sub']}</div></div>")
    # two interlocking pieces: coral (count) locks into teal (photo)
    y, h = 600, 540
    t += (f"<div style='{ab(56, y, 400, h)}background:{Z_CORAL};border-radius:28px;box-shadow:0 16px 0 rgba(18,48,46,.16);'></div>"
          f"<div style='{ab(456, y, 568, h)}border-radius:28px;overflow:hidden;box-shadow:0 16px 0 rgba(18,48,46,.16);'>"
          f"{_photo_div(g['cover_photo'], 568, h, 'filter:saturate(1.05);')}</div>"
          + _knob(456, y + h // 2, 62, Z_CORAL)            # the coral knob pushes into the photo piece
          + _knob(56 + 200, y, 54, Z_BG)                  # a socket on top of the coral piece
          + _knob(456 + 284, y + h, 54, Z_TEAL))          # a teal knob hanging under the photo piece
    n, lab = g["badge"]
    t += (f"<div style='{ab(56, y + 120, 400)}text-align:center;'>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:200px;line-height:.9;color:{Z_CREAM};\">{n}</div>"
          f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:32px;letter-spacing:6px;color:{Z_CREAM};margin-top:14px;\">{lab}</div></div>")
    return t + E.footer(g["cta_url"], ink=Z_INK, swipe_ink=Z_TEAL)


def puzzle_step(g, i):
    s = g["steps"][i]
    t = _z_bg() + logo(True) + kick(step_label(g, i, "benefit"), Z_TEAL)
    rows = "".join(f"<div style='display:flex;align-items:center;gap:24px;margin-top:30px;'>"
                   f"<div style='flex:none;position:relative;width:46px;height:46px;border-radius:10px;background:{Z_TEAL};'>"
                   f"<div style='position:absolute;right:-12px;top:11px;width:24px;height:24px;border-radius:50%;background:{Z_TEAL};'></div></div>"
                   f"<div style=\"padding-left:6px;font-family:Inter;font-weight:700;font-size:40px;line-height:1.2;color:{Z_INK};\">{p}</div></div>"
                   for p in s["points"])
    card = (f"<div style='position:relative;background:{Z_CREAM};border-radius:32px;padding:56px 52px 70px;"
            f"box-shadow:0 16px 0 rgba(18,48,46,.14);'>"
            f"<div style='display:flex;align-items:center;gap:22px;'>"
            f"<div style='position:relative;width:110px;height:110px;border-radius:22px;background:{Z_CORAL};display:flex;align-items:center;justify-content:center;"
            f"font-family:Inter;font-weight:900;font-size:62px;color:{Z_CREAM};'>{i + 1}"
            f"<div style='position:absolute;right:-26px;top:31px;width:48px;height:48px;border-radius:50%;background:{Z_CORAL};'></div></div></div>"
            f"<div style=\"margin-top:40px;width:840px;font-family:Inter;font-weight:900;font-size:84px;line-height:1.02;letter-spacing:-3px;color:{Z_INK};\">"
            f"{hi_wrap(s['title'], s.get('hi'), f'color:{Z_TEAL};')}</div>"
            f"<div style='width:140px;height:10px;border-radius:5px;background:{Z_CORAL};margin:34px 0 6px;'></div>{rows}</div>")
    # the tip is the next piece, its knob locking up into the card
    tip = (f"<div style='position:relative;flex:1;background:{Z_TEAL};border-radius:28px;padding:34px 40px 36px;'>"
           f"<div style='position:absolute;left:120px;top:-40px;width:64px;height:64px;border-radius:50%;background:{Z_TEAL};'></div>"
           f"<div style=\"position:relative;font-family:'DM Sans';font-weight:800;font-size:22px;letter-spacing:5px;color:{Z_SUN};\">TIP</div>"
           f"<div style=\"position:relative;font-family:Inter;font-weight:800;font-size:32px;line-height:1.28;color:{Z_CREAM};margin-top:8px;\">{s['tip']}</div></div>")
    pic = (f"<div style='flex:none;position:relative;width:330px;'>"
           f"<div style='position:absolute;left:150px;top:-40px;width:64px;height:64px;border-radius:50%;background:{Z_CORAL};'></div>"
           f"<div style='position:relative;width:330px;height:100%;min-height:300px;border-radius:28px;overflow:hidden;border:8px solid {Z_CORAL};"
           f"background:url({photo(s['photo'])}) center 30%/cover;'></div></div>")
    t += f"<div style='{ab(56, 178, 968)}'>{card}<div style='display:flex;gap:22px;margin-top:22px;min-height:300px;'>{tip}{pic}</div></div>"
    t += (f"<div style='{ab(830, 196, 170, 170)}border-radius:50%;background:#fff;border:6px solid {Z_INK};"
          f"display:flex;align-items:center;justify-content:center;'>{_spot(s['icon'], 124)}</div>")
    return t + E.footer(g["cta_url"], ink=Z_INK, swipe_ink=Z_TEAL)


def puzzle_cta(g):
    t = _z_bg() + logo(True)
    q = hi_wrap(g["cta_title"], g.get("cta_hi", ""), f"color:{Z_TEAL};")
    t += (f"<div style=\"{ab(56, 196, 968)}font-family:Inter;font-weight:900;font-size:86px;line-height:1.02;letter-spacing:-3px;color:{Z_INK};\">{q}</div>"
          f"<div style=\"{ab(56, 400, 940)}font-family:'DM Sans';font-weight:700;font-size:32px;color:{Z_INK};\">{g['cta_sub']}</div>")
    rows = ""
    for k, s in enumerate(g["steps"]):
        col = Z_CORAL if k % 2 == 0 else Z_TEAL
        knob = ""
        rows += (f"<div style='position:relative;display:flex;align-items:center;gap:24px;height:110px;padding:0 34px;margin-bottom:18px;"
                 f"background:{col};border-radius:20px;'>{knob}"
                 f"<span style=\"font-family:Inter;font-weight:900;font-size:40px;color:{Z_CREAM};width:44px;\">{k + 1}</span>"
                 f"<span style=\"font-family:Inter;font-weight:800;font-size:40px;color:{Z_CREAM};\">{s['title']}</span></div>")
    t += f"<div style='{ab(56, 480, 968)}'>{rows}</div>"
    return t + pill("Post your internship at", g["cta_url"], Z_INK, Z_CREAM, y=1150, shadow=f"8px 8px 0 {Z_CORAL}")


# =====================================================================================
#  PERIODIC - the role's building blocks as element tiles
# =====================================================================================
T_BG, T_PANEL, T_TXT, T_MUT = "#121A2C", "#1B2640", "#EEF2FA", "#8A98B8"
T_COLS = ["#FFB120", "#FF6B6B", "#41D98A", "#5FA7E5", "#B58CFF"]


def _t_bg():
    return (f"<div style='position:absolute;inset:0;background:{T_BG};"
            f"background-image:linear-gradient(rgba(138,152,184,.08) 2px,transparent 2px),linear-gradient(90deg,rgba(138,152,184,.08) 2px,transparent 2px);"
            f"background-size:120px 120px;background-position:56px 0;'></div>")


def _tile(k, s, w, h, sym_size, name_size=22, active=True):
    col = T_COLS[k % len(T_COLS)]
    bg = col if active else T_PANEL
    ink = T_BG if active else T_MUT
    bd = "" if active else f"border:3px solid {col};"
    return (f"<div style='flex:none;position:relative;width:{w}px;height:{h}px;border-radius:14px;background:{bg};{bd}'>"
            + (f"<div style=\"position:absolute;left:16px;top:12px;font-family:'DM Sans';font-weight:800;font-size:{max(22, sym_size // 5)}px;color:{ink};\">{k + 1}</div>"
               if sym_size > 50 else "") +
            f"<div style=\"position:absolute;left:0;right:0;top:{int(h * .22)}px;text-align:center;font-family:Inter;font-weight:900;"
            f"font-size:{sym_size}px;line-height:1;letter-spacing:-2px;color:{ink};\">{s['symbol']}</div>"
            f"<div style=\"position:absolute;left:8px;right:8px;bottom:14px;text-align:center;font-family:'DM Sans';font-weight:800;"
            f"font-size:{name_size}px;line-height:1.1;color:{ink};\">{s.get('short', s['title'])}</div></div>")


def periodic_cover(g):
    t = _t_bg() + logo(False) + kick(g["kicker"], T_MUT)
    t += (f"<div style='{ab(56, 196, 968)}'>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:76px;line-height:1.02;letter-spacing:-2px;color:{T_TXT};\">{g['title_pre']}</div>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:120px;line-height:1;letter-spacing:-5px;color:{T_COLS[0]};margin-top:4px;\">{g['title_hi']}</div>"
          f"<div style=\"font-family:'DM Sans';font-weight:700;font-size:36px;color:{T_MUT};margin-top:22px;\">{g['sub']}</div></div>")
    tiles = "".join(_tile(k, s, 178, 210, 80) for k, s in enumerate(g["steps"]))
    t += f"<div style='{ab(56, 590, 968)}display:flex;gap:19px;'>{tiles}</div>"
    n, lab = g["badge"]
    t += (f"<div style='{ab(56, 850, 560, 300)}border-radius:14px;overflow:hidden;border:3px solid {T_COLS[3]};'>"
          f"{_photo_div(g['cover_photo'], 560, 300)}</div>"
          f"<div style=\"{ab(56, 1160)}font-family:'DM Sans';font-weight:700;font-size:22px;color:{T_MUT};\">Fig. 1 - the policy team at work</div>"
          f"<div style='{ab(650, 850, 374, 300)}border-radius:14px;border:3px dashed {T_MUT};display:flex;flex-direction:column;"
          f"align-items:center;justify-content:center;'>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:150px;line-height:.9;color:{T_TXT};\">{n}</div>"
          f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:28px;letter-spacing:6px;color:{T_COLS[0]};margin-top:10px;\">{lab}</div></div>")
    return t + E.footer(g["cta_url"], ink=T_TXT, swipe_ink=T_COLS[0])


def periodic_step(g, i):
    s = g["steps"][i]
    col = T_COLS[i % len(T_COLS)]
    t = _t_bg() + logo(False) + kick(step_label(g, i, "part"), T_MUT)
    # the table strip: this element lit, the rest outlined
    strip = "".join(_tile(k, x, 92, 108, 40, 0, active=(k == i)) for k, x in enumerate(g["steps"]))
    t += f"<div style='{ab(56, 180, 968)}display:flex;gap:12px;'>{strip}</div>"
    big = (f"<div style='flex:none;position:relative;width:300px;height:340px;border-radius:22px;background:{col};'>"
           f"<div style=\"position:absolute;left:24px;top:18px;font-family:'DM Sans';font-weight:800;font-size:40px;color:{T_BG};\">{i + 1}</div>"
           f"<div style='position:absolute;right:22px;top:22px;width:84px;height:84px;border-radius:50%;background:rgba(255,255,255,.55);"
           f"display:flex;align-items:center;justify-content:center;'>{_spot(s['icon'], 66)}</div>"
           f"<div style=\"position:absolute;left:0;right:0;top:110px;text-align:center;font-family:Inter;font-weight:900;font-size:150px;"
           f"line-height:1;letter-spacing:-6px;color:{T_BG};\">{s['symbol']}</div></div>")
    head = (f"<div style=\"flex:1;font-family:Inter;font-weight:900;font-size:74px;line-height:1.04;letter-spacing:-2px;color:{T_TXT};\">"
            f"{hi_wrap(s['title'], s.get('hi'), f'color:{col};')}</div>")
    t += f"<div style='{ab(56, 336, 968)}display:flex;align-items:center;gap:44px;'>{big}{head}</div>"
    rows = "".join(f"<div style='display:flex;align-items:center;gap:24px;margin-top:38px;'>"
                   f"<svg width='46' height='46' viewBox='0 0 46 46' style='flex:none;'><circle cx='23' cy='23' r='20' fill='none' stroke='{col}' stroke-width='3'/>"
                   f"<circle cx='23' cy='23' r='7' fill='{col}'/><circle cx='23' cy='3' r='5' fill='{T_TXT}'/></svg>"
                   f"<span style=\"font-family:Inter;font-weight:700;font-size:43px;line-height:1.2;color:{T_TXT};\">{p}</span></div>"
                   for p in s["points"])
    tip = (f"<div style='margin-top:54px;display:flex;gap:26px;align-items:stretch;background:{T_PANEL};border-radius:18px;padding:28px 32px;'>"
           f"<div style='flex:none;width:8px;border-radius:4px;background:{col};'></div><div>"
           f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:22px;letter-spacing:5px;color:{col};\">LAB NOTE</div>"
           f"<div style=\"font-family:Inter;font-weight:700;font-size:32px;line-height:1.3;color:{T_TXT};margin-top:8px;\">{s['tip']}</div></div></div>")
    t += f"<div style='{ab(56, 700, 968)}'>{rows}{tip}</div>"
    return t + E.footer(g["cta_url"], ink=T_TXT, swipe_ink=col)


def periodic_cta(g):
    t = _t_bg() + logo(False)
    q = hi_wrap(g["cta_title"], g.get("cta_hi", ""), f"color:{T_COLS[0]};")
    t += (f"<div style=\"{ab(56, 196, 968)}font-family:Inter;font-weight:900;font-size:86px;line-height:1.02;letter-spacing:-3px;color:{T_TXT};\">{q}</div>"
          f"<div style=\"{ab(56, 400, 940)}font-family:'DM Sans';font-weight:700;font-size:32px;color:{T_MUT};\">{g['cta_sub']}</div>")
    rows = "".join(f"<div style='display:flex;align-items:center;gap:28px;margin-bottom:18px;'>"
                   f"{_tile(k, s, 108, 108, 46, 0)}"
                   f"<span style=\"font-family:Inter;font-weight:800;font-size:42px;color:{T_TXT};\">{s['title']}</span></div>"
                   for k, s in enumerate(g["steps"]))
    t += f"<div style='{ab(56, 480, 968)}'>{rows}</div>"
    return t + pill("Post your internship at", g["cta_url"], T_COLS[0], T_BG, y=1150, shadow=f"0 0 0 6px {T_PANEL}")


# =====================================================================================
#  GREENHOUSE - mentoring habits as plants that grow taller pot by pot
# =====================================================================================
H_BG, H_DEEP, H_TERRA, H_LEAF, H_CREAM, H_SUN, H_GLASS = (
    "#E6EFE0", "#1F4D3A", "#D9734E", "#5FAF6E", "#FBF7EE", "#FFC94A", "#FFFFFF")


def _h_bg():
    # glasshouse: pane lines over a soft sage wall, sun glow top-right
    return (f"<div style='position:absolute;inset:0;background:radial-gradient(60% 40% at 88% 4%,rgba(255,201,74,.45),transparent 70%),{H_BG};'></div>"
            "<svg style='position:absolute;left:0;top:0;' width='1080' height='1350'>"
            + "".join(f"<line x1='{x}' y1='0' x2='{x}' y2='1350' stroke='#fff' stroke-opacity='.55' stroke-width='4'/>" for x in range(0, 1081, 216))
            + "".join(f"<line x1='0' y1='{y}' x2='1080' y2='{y}' stroke='#fff' stroke-opacity='.4' stroke-width='3'/>" for y in range(160, 1350, 300))
            + "</svg>")


def _pot(h, x, y, active=True, scale=1.0):
    """A terracotta pot at (x, y) = pot top-left, with a stem `h` px tall and leaves."""
    w = int(110 * scale)
    leaf = H_LEAF if active else "#A9C7A6"
    pot = H_TERRA if active else "#D9B3A4"
    leaves = ""
    n = max(1, h // int(56 * scale))
    for k in range(n):
        ly = y - int(30 * scale) - k * int(52 * scale)
        side = -1 if k % 2 == 0 else 1
        lw, lh = int(58 * scale), int(30 * scale)
        lx = x + w // 2 + (0 if side > 0 else -lw)
        rot = -28 if side > 0 else 28
        leaves += (f"<div style='{ab(lx, ly, lw, lh)}background:{leaf};border-radius:{lh}px 0 {lh}px 0;"
                   f"transform:rotate({rot}deg);transform-origin:{'0%' if side > 0 else '100%'} 50%;'></div>")
    stem = f"<div style='{ab(x + w // 2 - 4, y - h, 8, h)}background:{H_DEEP};border-radius:4px;'></div>"
    bud = (f"<div style='{ab(x + w // 2 - int(20 * scale), y - h - int(30 * scale), int(40 * scale), int(40 * scale))}border-radius:50%;"
           f"background:{H_SUN if active else '#E5DDBF'};'></div>")
    body = (f"<div style='{ab(x - 8, y, w + 16, int(22 * scale))}background:{pot};border-radius:6px;filter:brightness(.92);'></div>"
            f"<div style='{ab(x, y + int(20 * scale), w, int(80 * scale))}background:{pot};clip-path:polygon(0 0,100% 0,86% 100%,14% 100%);'></div>")
    return stem + leaves + bud + body


def _pots_row(cur, y, xs, scale=1.0, base=70, grow=60):
    return "".join(_pot(base + grow * k, x, y, active=(cur is None or k <= cur), scale=scale) for k, x in enumerate(xs))


def greenhouse_cover(g):
    t = _h_bg() + logo(True) + kick(g["kicker"], H_DEEP)
    t += (f"<div style='{ab(56, 196, 600)}'>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:76px;line-height:1.02;letter-spacing:-2px;color:{H_DEEP};\">{g['title_pre']}</div>"
          f"<div style=\"{SERIF}font-size:118px;line-height:1;color:{H_TERRA};margin-top:6px;\">{g['title_hi']}</div>"
          f"<div style=\"font-family:'DM Sans';font-weight:700;font-size:36px;line-height:1.3;color:{H_DEEP};margin-top:26px;\">{g['sub']}</div></div>")
    t += (f"<div style='{ab(680, 186, 344, 470)}border-radius:172px 172px 18px 18px;overflow:hidden;border:10px solid {H_GLASS};"
          f"box-shadow:0 18px 34px rgba(31,77,58,.22);'>{_photo_div(g['cover_photo'], 324, 450)}</div>")
    # a bench of five pots, each plant taller than the last
    t += f"<div style='{ab(0, 1080, 1080, 26)}background:{H_DEEP};'></div>"
    t += _pots_row(None, 960, [90, 290, 490, 690, 890], base=80, grow=70)
    n, lab = g["badge"]
    t += (f"<div style='{ab(56, 690, 300)}background:{H_CREAM};border-radius:16px;padding:18px 26px;box-shadow:0 10px 0 rgba(31,77,58,.15);'>"
          f"<span style=\"font-family:Inter;font-weight:900;font-size:60px;color:{H_TERRA};\">{n}</span>"
          f"<span style=\"font-family:'DM Sans';font-weight:800;font-size:26px;letter-spacing:5px;color:{H_DEEP};margin-left:14px;\">{lab}</span></div>")
    return t + E.footer(g["cta_url"], ink=H_DEEP, swipe_ink=H_TERRA)


def greenhouse_step(g, i):
    s = g["steps"][i]
    t = _h_bg() + logo(True) + kick(step_label(g, i, "habit"), H_DEEP)
    # growth track: five small pots, the plant grows as the habits add up
    t += _pots_row(i, 380, [600, 690, 780, 870, 960], scale=.58, base=40, grow=34)
    t += f"<div style='{ab(580, 437, 500, 10)}background:{H_DEEP};border-radius:5px;'></div>"
    t += (f"<div style=\"{ab(56, 196, 500)}font-family:'DM Sans';font-weight:800;font-size:24px;letter-spacing:5px;color:{H_TERRA};\">HABIT {i + 1:02d}</div>"
          f"<div style='{ab(56, 240, 160, 160)}border-radius:50%;background:{H_CREAM};border:5px solid {H_DEEP};display:flex;align-items:center;"
          f"justify-content:center;'>{_spot(s['icon'], 118)}</div>")
    rows = "".join(f"<div style='display:flex;align-items:center;gap:24px;margin-top:38px;'>"
                   f"<div style='flex:none;width:44px;height:26px;background:{H_LEAF};border-radius:26px 0 26px 0;transform:rotate(-20deg);'></div>"
                   f"<span style=\"font-family:Inter;font-weight:700;font-size:44px;line-height:1.2;color:{H_DEEP};\">{p}</span></div>"
                   for p in s["points"])
    body = (f"<div style='background:{H_CREAM};border-radius:30px;padding:58px 52px 64px;box-shadow:0 14px 0 rgba(31,77,58,.14);'>"
            f"<div style=\"font-family:Inter;font-weight:900;font-size:{88 if len(s['title']) <= 20 else 74}px;line-height:1.04;letter-spacing:-3px;color:{H_DEEP};\">"
            f"{hi_wrap(s['title'], s.get('hi'), SERIF + f'color:{H_TERRA};letter-spacing:0;')}</div>{rows}</div>")
    # the tip is a seed packet with a zig-zag top
    packet = (f"<div style='position:relative;margin:38px 0 0 40px;width:888px;background:{H_SUN};padding:50px 44px 40px;"
              f"clip-path:polygon(0 18px,3% 0,6% 18px,9% 0,12% 18px,15% 0,18% 18px,21% 0,24% 18px,27% 0,30% 18px,33% 0,36% 18px,39% 0,42% 18px,45% 0,"
              f"48% 18px,51% 0,54% 18px,57% 0,60% 18px,63% 0,66% 18px,69% 0,72% 18px,75% 0,78% 18px,81% 0,84% 18px,87% 0,90% 18px,93% 0,96% 18px,99% 0,100% 18px,100% 100%,0 100%);'>"
              f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:22px;letter-spacing:5px;color:{H_DEEP};\">SEED OF ADVICE</div>"
              f"<div style=\"font-family:Inter;font-weight:800;font-size:34px;line-height:1.28;color:{H_DEEP};margin-top:8px;\">{s['tip']}</div></div>")
    t += f"<div style='{ab(56, 470, 968)}'>{body}{packet}</div>"
    return t + E.footer(g["cta_url"], ink=H_DEEP, swipe_ink=H_TERRA)


def greenhouse_cta(g):
    t = _h_bg() + logo(True)
    q = hi_wrap(g["cta_title"], g.get("cta_hi", ""), SERIF + f"color:{H_TERRA};letter-spacing:0;")
    t += (f"<div style=\"{ab(56, 196, 968)}font-family:Inter;font-weight:900;font-size:84px;line-height:1.04;letter-spacing:-3px;color:{H_DEEP};\">{q}</div>"
          f"<div style=\"{ab(56, 400, 940)}font-family:'DM Sans';font-weight:700;font-size:32px;color:{H_DEEP};\">{g['cta_sub']}</div>")
    rows = "".join(f"<div style='display:flex;align-items:center;gap:22px;padding:20px 0;border-bottom:3px dashed rgba(31,77,58,.3);'>"
                   f"<span style=\"flex:none;width:58px;height:58px;border-radius:50%;background:{H_LEAF};display:flex;align-items:center;justify-content:center;"
                   f"font-family:Inter;font-weight:900;font-size:28px;color:#fff;\">{k + 1}</span>"
                   f"<span style=\"font-family:Inter;font-weight:800;font-size:40px;color:{H_DEEP};\">{s['title']}</span></div>"
                   for k, s in enumerate(g["steps"]))
    t += f"<div style='{ab(56, 470, 640)}background:{H_CREAM};border-radius:28px;padding:20px 40px;'>{rows}</div>"
    t += f"<div style='{ab(720, 1048, 360, 20)}background:{H_DEEP};'></div>"
    t += _pot(330, 830, 940, scale=1.15)
    return t + pill("Post your internship at", g["cta_url"], H_DEEP, H_CREAM, y=1150, shadow=f"8px 8px 0 {H_TERRA}")


# =====================================================================================
#  REPORTCARD - the review as an end-of-term school report
# =====================================================================================
R_BG, R_PAPER, R_RULE, R_INK, R_RED, R_GOLD, R_BLUE = (
    "#2B4C9B", "#FFFDF6", "#C9DDF0", "#1D2A4A", "#D7263D", "#F5B700", "#2B4C9B")


def _r_bg():
    return (f"<div style='position:absolute;inset:0;background:{R_BG};"
            f"background-image:radial-gradient(rgba(255,255,255,.08) 2px,transparent 2px);background-size:34px 34px;'></div>")


def _paper(x, y, w, h=None, rot=0, inner="", pad="54px 52px"):
    hh = f"height:{h}px;" if h else ""
    return (f"<div style='{ab(x, y, w)}{hh}background:{R_PAPER};transform:rotate({rot}deg);padding:{pad};"
            f"box-shadow:0 22px 40px rgba(0,0,0,.35);"
            f"background-image:linear-gradient({R_PAPER} 0 0);'>"
            f"<div style='position:absolute;left:0;top:0;bottom:0;width:14px;background:{R_RED};opacity:.85;'></div>{inner}</div>")


def _star(x, y, size, text=""):
    pts = "50,4 61,37 96,37 68,58 78,92 50,71 22,92 32,58 4,37 39,37"
    return (f"<div style='{ab(x, y, size, size)}'><svg viewBox='0 0 100 100' width='{size}' height='{size}'>"
            f"<polygon points='{pts}' fill='{R_GOLD}' stroke='#C98F00' stroke-width='3' stroke-linejoin='round'/></svg>"
            f"<div style=\"position:absolute;inset:0;display:flex;align-items:center;justify-content:center;padding-top:{size // 10}px;"
            f"font-family:Inter;font-weight:900;font-size:{size // 4}px;color:{R_INK};\">{text}</div></div>")


def _tick(color=R_RED, size=44):
    return (f"<svg width='{size}' height='{size}' viewBox='0 0 48 48' style='flex:none;'><path d='M8 26l10 11L41 9' fill='none' "
            f"stroke='{color}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/></svg>")


def reportcard_cover(g):
    t = _r_bg() + logo(False) + kick(g["kicker"], "#DCE6FF")
    rows = "".join(f"<div style='display:flex;align-items:center;justify-content:space-between;height:68px;border-bottom:3px solid {R_RULE};'>"
                   f"<span style=\"font-family:Inter;font-weight:700;font-size:32px;color:{R_INK};\">{k + 1}. {s['title']}</span>{_tick(size=40)}</div>"
                   for k, s in enumerate(g["steps"]))
    inner = (f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:22px;letter-spacing:6px;color:{R_RED};\">END OF INTERNSHIP REPORT</div>"
             f"<div style=\"font-family:Inter;font-weight:900;font-size:62px;line-height:1.02;letter-spacing:-2px;color:{R_INK};margin-top:18px;\">{g['title_pre']}</div>"
             f"<div style=\"font-family:Inter;font-weight:900;font-size:92px;line-height:1;letter-spacing:-4px;color:{R_BLUE};width:600px;margin-top:4px;\">{g['title_hi']}</div>"
             f"<div style=\"{SERIF}font-size:42px;line-height:1.2;color:{R_RED};margin-top:20px;width:620px;\">{g['sub']}</div>"
             f"<div style='margin-top:26px;border-top:4px solid {R_INK};'>{rows}</div>")
    t += _paper(56, 176, 968, None, -1, inner)
    # passport-style photo clipped to the corner, with a gold star
    t += (f"<div style='{ab(712, 236, 270, 330)}background:#fff;padding:12px;transform:rotate(4deg);box-shadow:0 10px 20px rgba(0,0,0,.25);'>"
          f"{_photo_div(g['cover_photo'], 246, 306)}</div>"
          f"<div style='{ab(820, 216, 26, 80)}border:6px solid #9AA3B5;border-radius:14px;transform:rotate(4deg);'></div>")
    return t + E.footer(g["cta_url"], ink="#fff", swipe_ink=R_GOLD)


def reportcard_step(g, i):
    s = g["steps"][i]
    t = _r_bg() + logo(False) + kick(step_label(g, i, "part"), "#DCE6FF")
    rows = "".join(f"<div style='display:flex;align-items:center;gap:22px;min-height:100px;border-bottom:3px solid {R_RULE};'>"
                   f"{_tick()}<span style=\"font-family:Inter;font-weight:700;font-size:43px;line-height:1.2;color:{R_INK};padding:12px 0;\">{p}</span></div>"
                   for p in s["points"])
    inner = (f"<div style='display:flex;align-items:center;gap:20px;'>"
             f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:22px;letter-spacing:6px;color:{R_RED};\">SECTION {i + 1} OF {len(g['steps'])}</div>"
             f"<div style='flex:1;height:3px;background:{R_RULE};'></div></div>"
             f"<div style=\"font-family:Inter;font-weight:900;font-size:84px;line-height:1.02;letter-spacing:-3px;color:{R_INK};margin-top:28px;width:700px;\">"
             f"{hi_wrap(s['title'], s.get('hi'), f'color:{R_BLUE};')}</div>"
             f"<div style='margin-top:26px;border-top:4px solid {R_INK};'>{rows}</div>"
             f"<div style='margin-top:34px;border:3px solid {R_RED};border-radius:14px;padding:22px 28px;'>"
             f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:22px;letter-spacing:5px;color:{R_RED};\">MANAGER'S COMMENT</div>"
             f"<div style=\"{SERIF}font-size:44px;line-height:1.22;color:{R_RED};margin-top:6px;\">{s['tip']}</div></div>"
             f"<div style='display:flex;align-items:center;gap:18px;margin-top:40px;'>"
             f"<span style=\"font-family:'DM Sans';font-weight:800;font-size:22px;letter-spacing:5px;color:{R_INK};\">PROGRESS</span>"
             + "".join(f"<svg width='54' height='54' viewBox='0 0 100 100'><polygon points='50,4 61,37 96,37 68,58 78,92 50,71 22,92 32,58 4,37 39,37' "
                       f"fill='{R_GOLD if k <= i else 'none'}' stroke='{'#C98F00' if k <= i else R_RULE}' stroke-width='6' stroke-linejoin='round'/></svg>"
                       for k in range(len(g['steps']))) + "</div>")
    t += _paper(56, 176, 968, None, .6, inner, pad="58px 52px 52px")
    t += (f"<div style='{ab(838, 214, 160, 160)}border-radius:50%;background:#EEF4FF;border:5px solid {R_BLUE};display:flex;"
          f"align-items:center;justify-content:center;transform:rotate(-6deg);'>{_spot(s['icon'], 112)}</div>")
    return t + E.footer(g["cta_url"], ink="#fff", swipe_ink=R_GOLD)


def reportcard_cta(g):
    t = _r_bg() + logo(False)
    q = hi_wrap(g["cta_title"], g.get("cta_hi", ""), f"color:{R_BLUE};")
    rows = "".join(f"<div style='display:flex;align-items:center;justify-content:space-between;height:74px;border-bottom:3px solid {R_RULE};'>"
                   f"<span style=\"font-family:Inter;font-weight:800;font-size:36px;color:{R_INK};\">{s['title']}</span>{_tick(size=42)}</div>"
                   for s in g["steps"])
    inner = (f"<div style=\"font-family:Inter;font-weight:900;font-size:80px;line-height:1.02;letter-spacing:-3px;color:{R_INK};\">{q}</div>"
             f"<div style=\"{SERIF}font-size:40px;color:{R_RED};margin:16px 0 20px;\">{g['cta_sub']}</div>"
             f"<div style='border-top:4px solid {R_INK};'>{rows}</div>")
    t += _paper(56, 176, 968, None, -.6, inner)
    t += _star(860, 900, 160, "A+")
    return t + pill("Post your internship at", g["cta_url"], R_GOLD, R_INK, y=1160, shadow=f"8px 8px 0 {R_INK}")


# =====================================================================================
#  RECIPE - the job description as a recipe card on a gingham cloth
# =====================================================================================
C_RED, C_CARD, C_INK, C_MUST, C_HERB, C_MUT = "#E04E4E", "#FFF8EA", "#3A2A1A", "#E8A33D", "#6B8E4E", "#8C7A66"


def _c_bg():
    return (f"<div style='position:absolute;inset:0;background-color:#fff;"
            f"background-image:linear-gradient(90deg,rgba(224,78,78,.55) 50%,transparent 50%),linear-gradient(rgba(224,78,78,.55) 50%,transparent 50%);"
            f"background-size:90px 90px;'></div>"
            f"<div style='position:absolute;left:0;right:0;bottom:0;height:116px;background:{C_CARD};'></div>")


def _polaroid(pid, x, y, w, h, rot):
    return (f"<div style='{ab(x, y, w + 28, h + 74)}background:#fff;padding:14px 14px 60px;transform:rotate({rot}deg);"
            f"box-shadow:0 14px 26px rgba(0,0,0,.28);'>{_photo_div(pid, w, h)}</div>")


def _card(x, y, w, rot, inner, pad="50px 52px 56px"):
    return (f"<div style='{ab(x, y, w)}background:{C_CARD};transform:rotate({rot}deg);padding:{pad};border-radius:10px;"
            f"box-shadow:0 22px 40px rgba(58,42,26,.35);'>"
            f"<div style='position:absolute;left:0;right:0;top:0;height:16px;background:{C_MUST};border-radius:10px 10px 0 0;'></div>{inner}</div>")


def recipe_cover(g):
    t = _c_bg() + f"<div style='{ab(0, 0, 1080, 168)}background:{C_CARD};'></div>" + logo(True) + kick(g["kicker"], C_RED)
    ing = "".join(f"<div style='display:flex;align-items:center;gap:18px;height:62px;border-bottom:2px dotted {C_MUT};'>"
                  f"<span style='flex:none;width:16px;height:16px;border-radius:50%;background:{C_HERB};'></span>"
                  f"<span style=\"font-family:Inter;font-weight:700;font-size:31px;color:{C_INK};\">{s['title']}</span></div>"
                  for s in g["steps"])
    inner = (f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:22px;letter-spacing:6px;color:{C_RED};\">TODAY'S RECIPE</div>"
             f"<div style=\"font-family:Inter;font-weight:900;font-size:70px;line-height:1.02;letter-spacing:-2px;color:{C_INK};margin-top:14px;\">{g['title_pre']}</div>"
             f"<div style=\"{SERIF}font-size:96px;line-height:1;color:{C_RED};margin-top:4px;\">{g['title_hi']}</div>"
             f"<div style=\"font-family:'DM Sans';font-weight:700;font-size:32px;color:{C_MUT};margin-top:16px;\">{g['sub']}</div>"
             f"<div style='display:flex;gap:30px;margin-top:22px;font-family:\"DM Sans\";font-weight:800;font-size:23px;letter-spacing:2px;color:{C_INK};'>"
             f"<span>SERVES: 1 TEAM</span><span>PREP: 20 MINS</span></div>"
             f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:22px;letter-spacing:5px;color:{C_HERB};margin:34px 0 4px;\">INGREDIENTS</div>"
             f"<div style='width:560px;'>{ing}</div>")
    t += _card(56, 210, 968, -1.2, inner)
    t += (f"<div style='{ab(660, 700, 330, 360)}background:#fff;padding:14px 14px 50px;transform:rotate(5deg);box-shadow:0 14px 26px rgba(0,0,0,.28);'>"
          f"{_photo_div(g['cover_photo'], 302, 296)}</div>"
          f"<div style='{ab(770, 684, 120, 36)}background:rgba(255,252,240,.7);transform:rotate(-4deg);'></div>")
    return t + E.footer(g["cta_url"], ink=C_INK, swipe_ink=C_RED)


def recipe_step(g, i):
    s = g["steps"][i]
    t = _c_bg() + f"<div style='{ab(0, 0, 1080, 168)}background:{C_CARD};'></div>" + logo(True) + kick(step_label(g, i, "step"), C_RED)
    rows = "".join(f"<div style='display:flex;align-items:center;gap:22px;margin-top:34px;'>"
                   f"<div style='flex:none;width:44px;height:44px;border:4px solid {C_HERB};border-radius:8px;display:flex;align-items:center;"
                   f"justify-content:center;'>{check(C_HERB, 26, 4)}</div>"
                   f"<span style=\"font-family:Inter;font-weight:700;font-size:43px;line-height:1.2;color:{C_INK};\">{p}</span></div>"
                   for p in s["points"])
    inner = (f"<div style='display:flex;align-items:center;gap:26px;'>"
             f"<div style=\"flex:none;width:120px;height:120px;border-radius:50%;background:{C_RED};display:flex;align-items:center;justify-content:center;"
             f"{SERIF}font-size:84px;color:{C_CARD};\">{i + 1}</div>"
             f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:24px;letter-spacing:6px;color:{C_RED};\">METHOD</div></div>"
             f"<div style=\"font-family:Inter;font-weight:900;font-size:82px;line-height:1.02;letter-spacing:-3px;color:{C_INK};margin-top:30px;width:860px;\">"
             f"{hi_wrap(s['title'], s.get('hi'), SERIF + f'color:{C_RED};letter-spacing:0;')}</div>"
             f"<div style='width:860px;height:0;border-top:3px dashed {C_MUT};margin:30px 0 4px;'></div>{rows}")
    tip = (f"<div style='position:relative;margin:-10px 0 0 380px;width:580px;background:{C_MUST};padding:30px 34px;transform:rotate(2deg);"
           f"box-shadow:0 14px 24px rgba(58,42,26,.3);'>"
           f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:22px;letter-spacing:5px;color:{C_INK};\">CHEF'S TIP</div>"
           f"<div style=\"font-family:Inter;font-weight:800;font-size:33px;line-height:1.28;color:{C_INK};margin-top:8px;\">{s['tip']}</div></div>")
    t += f"<div style='{ab(56, 210, 968)}'><div style='position:relative;'>{_card(0, 0, 968, -.6, inner).replace('position:absolute;left:0px;top:0px;', 'position:relative;')}</div>{tip}</div>"
    t += _polaroid(s["photo"], 70, 900, 300, 220, -4)
    t += (f"<div style='{ab(836, 236, 160, 160)}border-radius:50%;background:#fff;border:10px solid #EFE4CF;display:flex;align-items:center;"
          f"justify-content:center;box-shadow:0 8px 16px rgba(58,42,26,.2);'>{_spot(s['icon'], 110)}</div>")
    return t + E.footer(g["cta_url"], ink=C_INK, swipe_ink=C_RED)


def recipe_cta(g):
    t = _c_bg() + f"<div style='{ab(0, 0, 1080, 168)}background:{C_CARD};'></div>" + logo(True)
    q = hi_wrap(g["cta_title"], g.get("cta_hi", ""), SERIF + f"color:{C_RED};letter-spacing:0;")
    rows = "".join(f"<div style='display:flex;align-items:center;gap:20px;height:72px;border-bottom:2px dotted {C_MUT};'>"
                   f"<div style='flex:none;width:44px;height:44px;border:4px solid {C_HERB};border-radius:8px;display:flex;align-items:center;"
                   f"justify-content:center;'>{check(C_HERB, 26, 4)}</div>"
                   f"<span style=\"font-family:Inter;font-weight:800;font-size:38px;color:{C_INK};\">{s['title']}</span></div>"
                   for s in g["steps"])
    inner = (f"<div style=\"font-family:Inter;font-weight:900;font-size:80px;line-height:1.04;letter-spacing:-3px;color:{C_INK};\">{q}</div>"
             f"<div style=\"font-family:'DM Sans';font-weight:700;font-size:32px;color:{C_MUT};margin:16px 0 14px;\">{g['cta_sub']}</div>{rows}")
    t += _card(56, 210, 968, 1, inner)
    t += _polaroid(g["cover_photo"], 730, 900, 260, 180, 5)
    return t + pill("Post your internship at", g["cta_url"], C_RED, "#fff", y=1160, shadow=f"8px 8px 0 {C_INK}")


WORLDS_E = {
    "puzzle": (puzzle_cover, puzzle_step, puzzle_cta),
    "periodic": (periodic_cover, periodic_step, periodic_cta),
    "greenhouse": (greenhouse_cover, greenhouse_step, greenhouse_cta),
    "reportcard": (reportcard_cover, reportcard_step, reportcard_cta),
    "recipe": (recipe_cover, recipe_step, recipe_cta),
}
