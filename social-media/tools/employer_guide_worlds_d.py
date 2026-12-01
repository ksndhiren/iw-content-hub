"""Fourth bank of employer guide design worlds (week 27+). Registered into
employer_guide_worlds.WORLDS alongside banks 1-3.

    posters    - paste-up posters on a brick wall, tape, tear-off tabs
    versus     - a split-screen fight card: two sides and a VS badge
    feed       - a social profile and its posts, a pinned comment
    giftbox    - kraft paper, gift tags on string, a ribbon and bow
    countdown  - mission control: a launch track, flip tiles, console notes
"""
import lanes_common as L
import lane_employer_guide as E
import employer_guide_worlds as A
from employer_guide_worlds_b import logo, icon
from employer_guide_worlds_c import kick, step_label, SERIF

ab, pill, hi_wrap, check, photo = A.ab, A.pill, A.hi_wrap, A.check, E.photo


def _spot(name, size):
    return f"<svg viewBox='0 0 200 200' width='{size}' height='{size}'>{E.SPOTS[name]}</svg>"


# =====================================================================================
#  POSTERS - every place to advertise is a poster pasted on a city wall
# =====================================================================================
P_BRICK, P_MORTAR, P_PAPER, P_INK, P_PINK, P_YEL, P_BLUE = (
    "#B0513B", "#8A3B2A", "#F4EEDD", "#1A1A1A", "#FF3E8A", "#FFE04A", "#2F6BFF")
P_BANDS = [P_PINK, P_YEL, P_BLUE, P_PINK, P_YEL]


def _p_wall():
    return ("<svg style='position:absolute;left:0;top:0;' width='1080' height='1350'><defs>"
            "<pattern id='br' width='120' height='64' patternUnits='userSpaceOnUse'>"
            f"<rect width='120' height='64' fill='{P_MORTAR}'/>"
            f"<rect x='2' y='2' width='116' height='28' rx='2' fill='{P_BRICK}'/>"
            "<rect x='-58' y='34' width='116' height='28' rx='2' fill='#A84B36'/>"
            "<rect x='62' y='34' width='116' height='28' rx='2' fill='#B85A42'/></pattern>"
            "<radialGradient id='vg' cx='50%' cy='40%' r='75%'><stop offset='55%' stop-color='#000' stop-opacity='0'/>"
            "<stop offset='100%' stop-color='#000' stop-opacity='.45'/></radialGradient></defs>"
            "<rect width='1080' height='1350' fill='url(#br)'/><rect width='1080' height='1350' fill='url(#vg)'/></svg>")


def _tape(x, y, w=130, rot=-8):
    return (f"<div style='{ab(x, y, w, 38)}background:rgba(255,252,240,.62);transform:rotate({rot}deg);"
            f"box-shadow:0 2px 4px rgba(0,0,0,.12);'></div>")


def _tabs(x, y, n, w, label, color=P_INK):
    tw = w // n
    tabs = "".join(f"<div style='width:{tw}px;height:120px;border-left:2px dashed rgba(26,26,26,.35);display:flex;"
                   f"align-items:center;justify-content:center;'><span style=\"transform:rotate(-90deg);white-space:nowrap;"
                   f"font-family:'DM Sans';font-weight:800;font-size:15px;letter-spacing:2px;color:{color};\">{label}</span></div>"
                   for _ in range(n))
    return f"<div style='{ab(x, y, w, 120)}display:flex;'>{tabs}</div>"


def posters_cover(g):
    t = _p_wall() + logo(False) + kick(g["kicker"], P_PAPER)
    t += (f"<div style='{ab(56, 186, 640, 900)}background:{P_PAPER};transform:rotate(-2deg);box-shadow:0 24px 40px rgba(0,0,0,.45);'>"
          f"<div style='{ab(0, 0, 640, 26)}background:{P_PINK};'></div>"
          f"<div style='{ab(44, 70, 560)}'>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:66px;line-height:1;letter-spacing:-2px;color:{P_INK};\">{g['title_pre']}</div>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:118px;line-height:.98;letter-spacing:-5px;color:{P_PINK};"
          f"margin-top:6px;\">{g['title_hi']}</div>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:66px;line-height:1.02;letter-spacing:-2px;color:{P_INK};margin-top:6px;\">{g['title_post']}</div>"
          f"<div style='width:120px;height:10px;background:{P_INK};margin:44px 0 30px;'></div>"
          f"<div style=\"font-family:'DM Sans';font-weight:700;font-size:38px;line-height:1.3;color:{P_INK};\">{g['sub']}</div></div>"
          + _tabs(0, 780, 8, 640, f"{g['badge'][0]} {g['badge'][1]}") + "</div>")
    t += _tape(250, 168, 150, -4)
    # photo poster
    t += (f"<div style='{ab(704, 230, 330, 450)}background:{P_PAPER};padding:14px;box-sizing:border-box;transform:rotate(3deg);"
          f"box-shadow:0 20px 34px rgba(0,0,0,.42);'><div style='width:100%;height:100%;background:url({photo(g['cover_photo'])}) center 20%/cover;"
          f"filter:contrast(1.05) saturate(1.05);'></div></div>" + _tape(800, 212, 140, 6))
    # flyer with the count
    n, lab = g["badge"]
    t += (f"<div style='{ab(726, 734, 300, 330)}background:{P_YEL};transform:rotate(-4deg);box-shadow:0 18px 30px rgba(0,0,0,.4);"
          f"display:flex;flex-direction:column;align-items:center;justify-content:center;'>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:190px;line-height:.9;color:{P_INK};\">{n}</div>"
          f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:30px;letter-spacing:6px;color:{P_INK};\">{lab}</div></div>"
          + _tape(820, 716, 120, -10))
    return t + E.footer(g["cta_url"], ink=P_PAPER, swipe_ink=P_YEL)


def posters_step(g, i):
    s = g["steps"][i]
    band = P_BANDS[i % len(P_BANDS)]
    band_ink = "#fff" if band in (P_PINK, P_BLUE) else P_INK
    t = _p_wall() + logo(False) + kick(step_label(g, i, "place"), P_PAPER)
    rows = "".join(f"<div style='display:flex;align-items:center;gap:24px;margin-top:44px;'>"
                   f"<div style='flex:none;width:58px;height:58px;background:{P_INK};display:flex;align-items:center;justify-content:center;'>"
                   f"<svg width='28' height='28' viewBox='0 0 24 24' fill='none' stroke='{P_YEL}' stroke-width='3.4' stroke-linecap='round' "
                   f"stroke-linejoin='round'><path d='M5 12h13M13 6l6 6-6 6'/></svg></div>"
                   f"<div style=\"font-family:Inter;font-weight:700;font-size:40px;line-height:1.2;color:{P_INK};\">{p}</div></div>"
                   for p in s["points"])
    poster = (f"<div style='position:relative;background:{P_PAPER};transform:rotate(-1deg);box-shadow:0 24px 40px rgba(0,0,0,.45);'>"
              f"<div style='height:150px;background:{band};display:flex;align-items:center;padding:0 48px;box-sizing:border-box;gap:26px;'>"
              f"<div style=\"font-family:Inter;font-weight:900;font-size:120px;line-height:1;color:{band_ink};\">{i + 1:02d}</div>"
              f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:24px;letter-spacing:5px;color:{band_ink};\">PLACE TO POST</div></div>"
              f"<div style='padding:56px 48px 130px;'>"
              f"<div style=\"width:720px;font-family:Inter;font-weight:900;font-size:84px;line-height:1.02;letter-spacing:-3px;color:{P_INK};\">"
              f"{hi_wrap(s['title'], s.get('hi'), f'color:{P_PINK};')}</div>"
              f"<div style='width:150px;height:10px;background:{P_INK};margin:40px 0 20px;'></div>{rows}</div></div>")
    # the poster grows with its copy; the tip is a smaller flyer pasted over its foot
    tip = (f"<div style='position:relative;margin:-34px 0 0 94px;width:830px;background:{P_YEL};transform:rotate(1.4deg);"
           f"padding:24px 34px 26px;box-sizing:border-box;box-shadow:0 16px 28px rgba(0,0,0,.42);'>"
           f"<div style='position:absolute;left:350px;top:-16px;width:120px;height:38px;background:rgba(255,252,240,.62);transform:rotate(4deg);'></div>"
           f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:19px;letter-spacing:5px;color:{P_INK};\">TIP</div>"
           f"<div style=\"font-family:Inter;font-weight:800;font-size:29px;line-height:1.24;color:{P_INK};margin-top:6px;\">{s['tip']}</div></div>")
    t += f"<div style='{ab(56, 178, 968)}'>{poster}{tip}</div>"
    t += (f"<div style='{ab(824, 130, 190, 190)}border-radius:50%;background:{P_YEL};border:6px solid {P_INK};transform:rotate(8deg);"
          f"display:flex;align-items:center;justify-content:center;box-shadow:0 12px 22px rgba(0,0,0,.35);'>{_spot(s['icon'], 138)}</div>")
    t += _tape(80, 160, 140, -12)
    return t + E.footer(g["cta_url"], ink=P_PAPER, swipe_ink=P_YEL)


def posters_cta(g):
    t = _p_wall() + logo(False)
    q = hi_wrap(g["cta_title"], g.get("cta_hi", ""), f"color:{P_PINK};")
    rows = "".join(f"<div style='display:flex;align-items:center;gap:22px;padding:24px 0;border-bottom:3px solid {P_INK};'>"
                   f"<span style=\"flex:none;width:58px;height:58px;background:{P_BANDS[k % 5]};display:flex;align-items:center;justify-content:center;"
                   f"font-family:Inter;font-weight:900;font-size:28px;color:{'#fff' if P_BANDS[k % 5] != P_YEL else P_INK};\">{k + 1}</span>"
                   f"<span style=\"font-family:Inter;font-weight:800;font-size:40px;color:{P_INK};\">{s['title']}</span></div>"
                   for k, s in enumerate(g["steps"]))
    t += (f"<div style='{ab(56, 176, 968)}background:{P_PAPER};transform:rotate(1deg);box-shadow:0 24px 40px rgba(0,0,0,.45);"
          f"padding:52px 56px;box-sizing:border-box;'>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:80px;line-height:1.02;letter-spacing:-3px;color:{P_INK};\">{q}</div>"
          f"<div style=\"font-family:'DM Sans';font-weight:700;font-size:30px;color:#5A5348;margin:20px 0 18px;\">{g['cta_sub']}</div>{rows}</div>")
    t += _tape(470, 160, 150, -3)
    return t + pill("Post your internship at", g["cta_url"], P_YEL, P_INK, y=1150, shadow=f"8px 8px 0 {P_INK}")


# =====================================================================================
#  VERSUS - internship in the red corner, graduate scheme in the blue
# =====================================================================================
V_RED, V_BLUE, V_YEL, V_CREAM, V_INK = "#FF4D5A", "#23206B", "#FFD23F", "#FFF6EC", "#14123A"


def _vs(x, y, size, rot=-8):
    return (f"<div style='{ab(x, y, size, size)}border-radius:50%;background:{V_YEL};border:8px solid {V_INK};"
            f"display:flex;align-items:center;justify-content:center;transform:rotate({rot}deg);box-shadow:0 14px 0 {V_INK};'>"
            f"<span style=\"font-family:Inter;font-weight:900;font-style:italic;font-size:{int(size * .42)}px;letter-spacing:-4px;"
            f"color:{V_INK};\">VS</span></div>")


def versus_cover(g):
    t = (f"<div style='position:absolute;inset:0;background:{V_BLUE};'></div>"
         f"<div style='position:absolute;inset:0;background:{V_RED};clip-path:polygon(0 0,100% 0,100% 30%,0 74%);'></div>"
         + logo(False) + kick(g["kicker"], "#fff"))
    t += (f"<div style='{ab(56, 210, 620)}'>"
          f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:24px;letter-spacing:6px;color:{V_INK};\">IN THE RED CORNER</div>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:112px;line-height:.95;letter-spacing:-5px;color:#fff;margin-top:8px;\">{g['title_pre']}</div></div>")
    t += (f"<div style='{ab(380, 780, 644)}text-align:right;'>"
          f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:24px;letter-spacing:6px;color:{V_YEL};\">IN THE BLUE CORNER</div>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:100px;line-height:.95;letter-spacing:-4px;color:#fff;margin-top:8px;\">{g['title_post']}</div></div>")
    t += (f"<div style='{ab(720, 190, 300, 300)}border-radius:50%;border:10px solid #fff;background:url({photo(g['cover_photo'])}) center/cover;"
          f"box-shadow:0 18px 34px rgba(0,0,0,.3);'></div>")
    t += (f"<div style='{ab(70, 790, 260, 260)}border-radius:50%;border:10px solid #fff;background:url({photo(g['cover_inset'])}) center 25%/cover;"
          f"box-shadow:0 18px 34px rgba(0,0,0,.3);'></div>")
    t += _vs(430, 520, 220)
    t += (f"<div style='{ab(380, 1088, 644)}text-align:right;'><span style=\"display:inline-block;background:#fff;border-radius:40px;"
          f"padding:16px 30px;font-family:'DM Sans';font-weight:800;font-size:30px;color:{V_INK};\">{g['sub']}</span></div>")
    return t + E.footer(g["cta_url"], ink="#fff", swipe_ink=V_YEL)


def versus_step(g, i):
    s = g["steps"][i]
    t = (f"<div style='position:absolute;inset:0;background:{V_CREAM};'></div>" + logo() + kick(step_label(g, i, "check"), V_INK))
    t += (f"<div style=\"{ab(56, 180, 760)}font-family:Inter;font-weight:900;font-size:80px;line-height:1.02;letter-spacing:-3px;color:{V_INK};\">"
          f"{hi_wrap(s['title'], s.get('hi'), SERIF + f'color:{V_RED};')}</div>")
    t += icon(s["icon"], 150, 874, 160, "#fff", border=f"5px solid {V_INK}")

    def side(x, bg, label, text, lab_ink):
        return (f"<div style='{ab(x, 380, 460, 600)}background:{bg};border-radius:30px;border:6px solid {V_INK};box-sizing:border-box;"
                f"padding:44px 40px;box-shadow:10px 10px 0 {V_INK};'>"
                f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:22px;letter-spacing:5px;color:{lab_ink};\">{label}</div>"
                f"<div style='width:70px;height:7px;background:{lab_ink};margin:18px 0 30px;'></div>"
                f"<div style=\"font-family:Inter;font-weight:800;font-size:54px;line-height:1.14;letter-spacing:-1.5px;color:#fff;\">{text}</div></div>")
    t += side(56, V_RED, "INTERNSHIP", s["a"], V_INK) + side(548, V_BLUE, "GRADUATE SCHEME", s["b"], V_YEL)
    t += _vs(455, 830, 170, -6)
    t += (f"<div style='{ab(56, 1030, 968)}background:{V_YEL};border:6px solid {V_INK};border-radius:24px;box-sizing:border-box;"
          f"padding:20px 32px;'><div style=\"font-family:'DM Sans';font-weight:800;font-size:19px;letter-spacing:5px;color:{V_INK};\">THE CALL</div>"
          f"<div style=\"font-family:Inter;font-weight:800;font-size:29px;line-height:1.24;color:{V_INK};margin-top:6px;\">{s['tip']}</div></div>")
    return t + E.footer(g["cta_url"], ink=V_INK, swipe_ink=V_RED)


def versus_cta(g):
    t = (f"<div style='position:absolute;inset:0;background:{V_BLUE};'></div>"
         f"<div style='position:absolute;inset:0;background:{V_RED};clip-path:polygon(0 0,100% 0,100% 12%,0 34%);'></div>" + logo(False))
    q = hi_wrap(g["cta_title"], g.get("cta_hi", ""), SERIF + f"color:{V_YEL};")
    t += (f"<div style=\"{ab(56, 400, 968)}font-family:Inter;font-weight:900;font-size:84px;line-height:1.04;letter-spacing:-3px;color:#fff;\">{q}</div>"
          f"<div style=\"{ab(56, 600, 900)}font-family:'DM Sans';font-weight:600;font-size:30px;color:#D6D4FF;\">{g['cta_sub']}</div>")
    rows = "".join(f"<div style='display:flex;align-items:center;gap:20px;margin-bottom:26px;'>"
                   f"<span style='flex:none;width:28px;height:28px;border-radius:50%;background:{V_RED};border:4px solid #fff;'></span>"
                   f"<span style='flex:none;width:28px;height:28px;border-radius:50%;background:{V_YEL};border:4px solid #fff;'></span>"
                   f"<span style=\"font-family:Inter;font-weight:800;font-size:42px;color:#fff;\">{s['title']}</span></div>"
                   for s in g["steps"])
    t += f"<div style='{ab(56, 690, 968)}'>{rows}</div>"
    t += _vs(820, 170, 190, 8)
    return t + pill("Post your internship at", g["cta_url"], V_YEL, V_INK, y=1150, shadow="8px 8px 0 #fff")


# =====================================================================================
#  FEED - the job description is a profile, each section is a post
# =====================================================================================
F_BG1, F_BG2, F_INK, F_PINK, F_VIO, F_MUT = "#FFE6EF", "#ECE6FF", "#2A1838", "#FF3F8E", "#7B5CFF", "#8C7F9B"
F_TILES = ["linear-gradient(135deg,#FF3F8E,#FF8A5B)", "linear-gradient(135deg,#7B5CFF,#38B6FF)",
           "linear-gradient(135deg,#FFB120,#FF5E62)", "linear-gradient(135deg,#00C2A8,#7B5CFF)",
           "linear-gradient(135deg,#FF3F8E,#7B5CFF)"]


def _f_bg():
    return f"<div style='position:absolute;inset:0;background:linear-gradient(160deg,{F_BG1},{F_BG2});'></div>"


def _ring(pid, size, x=None, y=None):
    pos = ab(x, y) if x is not None else "position:relative;"
    return (f"<div style='{pos}flex:none;width:{size}px;height:{size}px;border-radius:50%;padding:{max(4, size // 22)}px;box-sizing:border-box;"
            f"background:conic-gradient(from 200deg,{F_PINK},#FFB120,{F_VIO},{F_PINK});'>"
            f"<div style='width:100%;height:100%;border-radius:50%;border:{max(3, size // 30)}px solid #fff;box-sizing:border-box;"
            f"background:url({photo(pid)}) center 20%/cover;'></div></div>")


def _f_icons(ink=F_INK, size=40):
    sw = 2.4
    heart = (f"<svg width='{size}' height='{size}' viewBox='0 0 24 24'><path d='M12 21s-8-4.6-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 6.4-8 11-8 11z' "
             f"fill='{F_PINK}'/></svg>")
    chat = (f"<svg width='{size}' height='{size}' viewBox='0 0 24 24' fill='none' stroke='{ink}' stroke-width='{sw}' stroke-linejoin='round'>"
            f"<path d='M4 5h16v11H9l-5 4z'/></svg>")
    send = (f"<svg width='{size}' height='{size}' viewBox='0 0 24 24' fill='none' stroke='{ink}' stroke-width='{sw}' stroke-linejoin='round'>"
            f"<path d='M21 3L3 10l7 3 3 7z'/><path d='M10 13l11-10'/></svg>")
    save = (f"<svg width='{size}' height='{size}' viewBox='0 0 24 24' fill='{F_VIO}' stroke='{F_VIO}' stroke-width='{sw}' stroke-linejoin='round'>"
            f"<path d='M6 3h12v18l-6-5-6 5z'/></svg>")
    return heart, chat, send, save


def feed_cover(g):
    t = _f_bg() + logo() + kick(g["kicker"], F_INK)
    n, lab = g["badge"]
    pts = sum(len(s["points"]) for s in g["steps"])
    stat = lambda v, k: (f"<div style='text-align:center;'><div style=\"font-family:Inter;font-weight:900;font-size:44px;color:{F_INK};\">{v}</div>"
                         f"<div style=\"font-family:'DM Sans';font-weight:700;font-size:21px;color:{F_MUT};\">{k}</div></div>")
    t += (f"<div style='{ab(56, 178, 968, 470)}background:#fff;border-radius:40px;box-shadow:0 24px 50px rgba(42,24,56,.12);'>"
          + _ring(g["cover_photo"], 200, 48, 48)
          + f"<div style='{ab(290, 70, 640)}display:flex;justify-content:space-around;'>"
          + stat(n, lab.lower()) + stat(pts, "tips") + stat(1, "template") + "</div>"
          + f"<div style='{ab(300, 186, 620, 62)}border-radius:16px;background:{F_VIO};display:flex;align-items:center;justify-content:center;"
            f"font-family:Inter;font-weight:800;font-size:26px;color:#fff;'>Save template</div>"
          + f"<div style='{ab(48, 280, 880)}'>"
            f"<div style=\"font-family:Inter;font-weight:900;font-size:58px;line-height:1.02;letter-spacing:-2px;color:{F_INK};\">{g['title_pre']}</div>"
            f"<div style=\"{SERIF}font-size:80px;line-height:1.05;color:{F_PINK};\">{g['title_hi']}</div>"
            f"<div style=\"font-family:'DM Sans';font-weight:600;font-size:26px;color:{F_MUT};margin-top:6px;\">{g['sub']}</div></div></div>")
    tiles = ""
    for k in range(6):
        x, y = 56 + (k % 3) * 328, 680 + (k // 3) * 268
        if k < 5:
            s = g["steps"][k]
            tiles += (f"<div style='{ab(x, y, 312, 252)}border-radius:26px;background:{F_TILES[k]};padding:22px;box-sizing:border-box;"
                      f"box-shadow:0 12px 26px rgba(42,24,56,.14);'>"
                      f"<div style='width:72px;height:72px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;'>"
                      f"{_spot(s['icon'], 56)}</div>"
                      f"<div style=\"{ab(22, 150, 268)}font-family:Inter;font-weight:900;font-size:29px;line-height:1.08;color:#fff;\">{s['title']}</div></div>")
        else:
            tiles += (f"<div style='{ab(x, y, 312, 252)}border-radius:26px;background:url({photo(g['cover_inset'])}) center 30%/cover;"
                      f"box-shadow:0 12px 26px rgba(42,24,56,.14);'></div>")
    return t + tiles + E.footer(g["cta_url"], ink=F_INK, swipe_ink=F_PINK)


def feed_step(g, i):
    s = g["steps"][i]
    t = _f_bg() + logo() + kick(step_label(g, i, "section"), F_INK)
    heart, chat, send, save = _f_icons()
    rows = "".join(f"<div style='display:flex;align-items:flex-start;gap:18px;margin-top:22px;'>"
                   f"<div style='flex:none;margin-top:6px;'>{check(F_VIO, 38, 3.4)}</div>"
                   f"<div style=\"font-family:Inter;font-weight:700;font-size:39px;line-height:1.22;color:{F_INK};\">{p}</div></div>"
                   for p in s["points"])
    t += (f"<div style='{ab(56, 168, 968, 860)}background:#fff;border-radius:40px;box-shadow:0 24px 50px rgba(42,24,56,.12);overflow:hidden;'>"
          f"<div style='{ab(36, 26, 900, 80)}display:flex;align-items:center;gap:18px;'>{_ring(s.get('photo', g['cover_photo']), 76)}"
          f"<div style='flex:1;'><div style=\"font-family:Inter;font-weight:800;font-size:27px;color:{F_INK};\">Job description</div>"
          f"<div style=\"font-family:'DM Sans';font-weight:600;font-size:20px;color:{F_MUT};\">Section {i + 1} of {len(g['steps'])}</div></div>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:34px;color:{F_MUT};letter-spacing:2px;\">···</div></div>"
          f"<div style='{ab(0, 126, 968, 330)}background:{F_TILES[i % 5]};'>"
          f"<div style=\"{ab(48, 0, 640, 330)}display:flex;align-items:center;font-family:Inter;font-weight:900;font-size:78px;line-height:1.02;"
          f"letter-spacing:-3px;color:#fff;\"><div>{hi_wrap(s['title'], s.get('hi'), SERIF)}</div></div>"
          f"<div style='{ab(726, 65, 200, 200)}border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;"
          f"box-shadow:0 12px 24px rgba(0,0,0,.15);'>{_spot(s['icon'], 150)}</div></div>"
          f"<div style='{ab(40, 480, 888)}display:flex;align-items:center;gap:26px;'>{heart}{chat}{send}<div style='flex:1;'></div>{save}</div>"
          f"<div style=\"{ab(44, 546, 880)}font-family:'DM Sans';font-weight:800;font-size:23px;color:{F_INK};\">Liked by your next hire</div>"
          f"<div style='{ab(44, 584, 880)}'>{rows}</div></div>")
    t += (f"<div style='{ab(56, 1052, 968)}display:flex;align-items:flex-start;gap:18px;'>{_ring(g['cover_inset'], 72)}"
          f"<div style='flex:1;background:#fff;border-radius:8px 30px 30px 30px;padding:18px 28px;box-shadow:0 10px 24px rgba(42,24,56,.10);'>"
          f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:18px;letter-spacing:3px;color:{F_PINK};\">PINNED COMMENT</div>"
          f"<div style=\"font-family:Inter;font-weight:700;font-size:27px;line-height:1.25;color:{F_INK};margin-top:4px;\">{s['tip']}</div></div></div>")
    return t + E.footer(g["cta_url"], ink=F_INK, swipe_ink=F_PINK)


def feed_cta(g):
    t = (f"<div style='position:absolute;inset:0;background:linear-gradient(150deg,{F_PINK},{F_VIO});'></div>" + logo(False))
    q = hi_wrap(g["cta_title"], g.get("cta_hi", ""), SERIF + "color:#FFE36E;")
    t += (f"<div style=\"{ab(56, 196, 968)}font-family:Inter;font-weight:900;font-size:84px;line-height:1.04;letter-spacing:-3px;color:#fff;\">{q}</div>"
          f"<div style=\"{ab(56, 400, 900)}font-family:'DM Sans';font-weight:600;font-size:30px;color:#FFE1F0;\">{g['cta_sub']}</div>")
    rows = "".join(f"<div style='display:flex;align-items:center;gap:24px;padding:18px 24px;background:rgba(255,255,255,.95);border-radius:26px;margin-bottom:16px;'>"
                   f"<div style='flex:none;width:76px;height:76px;border-radius:20px;background:{F_TILES[k % 5]};'></div>"
                   f"<span style=\"flex:1;font-family:Inter;font-weight:800;font-size:38px;color:{F_INK};\">{s['title']}</span>"
                   f"{_f_icons(size=34)[3]}</div>" for k, s in enumerate(g["steps"]))
    t += f"<div style='{ab(56, 480, 968)}'>{rows}</div>"
    return t + pill("Post your internship at", g["cta_url"], "#FFE36E", F_INK, y=1150, shadow=f"8px 8px 0 {F_INK}")


# =====================================================================================
#  GIFTBOX - the welcome pack: kraft paper, gift tags on string, a red ribbon
# =====================================================================================
G_KRAFT, G_INK, G_RED, G_TAG, G_MINT = "#D3AD7C", "#3A2716", "#C8263A", "#FFF6E3", "#BDE4D4"


def _g_bg():
    return (f"<div style='position:absolute;inset:0;background:{G_KRAFT};"
            f"background-image:repeating-linear-gradient(97deg,rgba(255,255,255,.05) 0 3px,transparent 3px 11px),"
            f"radial-gradient(circle at 20% 15%,rgba(255,255,255,.18),transparent 55%);'></div>")


def _bow(x, y, s=1.0, rot=0):
    w = int(220 * s)
    return (f"<svg style='{ab(x, y)}transform:rotate({rot}deg);' width='{w}' height='{int(150 * s)}' viewBox='0 0 220 150'>"
            f"<path d='M110 70C80 20 20 10 22 50s60 40 88 20z' fill='{G_RED}' stroke='#8E1626' stroke-width='5'/>"
            f"<path d='M110 70c30-50 90-60 88-20s-60 40-88 20z' fill='{G_RED}' stroke='#8E1626' stroke-width='5'/>"
            f"<path d='M100 78l-30 66 22-8 14 14 4-72zM120 78l30 66-22-8-14 14-4-72z' fill='#A81D30'/>"
            f"<circle cx='110' cy='72' r='18' fill='#E0364B' stroke='#8E1626' stroke-width='5'/></svg>")


def _tag_shape():
    return "clip-path:polygon(9% 0,100% 0,100% 100%,9% 100%,0 88%,0 12%);"


def giftbox_cover(g):
    t = _g_bg() + logo() + kick(g["kicker"], G_INK)
    t += (f"<div style='{ab(56, 190, 560)}'>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:58px;line-height:1.02;letter-spacing:-2px;color:{G_INK};\">{g['title_pre']}</div>"
          f"<div style=\"{SERIF}font-size:98px;line-height:1;color:{G_RED};margin-top:6px;\">{g['title_hi']}</div>"
          f"<div style=\"font-family:'DM Sans';font-weight:700;font-size:30px;line-height:1.3;color:{G_INK};margin-top:24px;\">{g['sub']}</div></div>")
    # photo, tied on with string
    t += (f"<div style='{ab(662, 210, 362, 470)}background:#fff;padding:14px 14px 56px;box-sizing:border-box;transform:rotate(4deg);"
          f"box-shadow:0 18px 32px rgba(58,39,22,.35);'><div style='width:100%;height:100%;background:url({photo(g['cover_photo'])}) center 25%/cover;'></div></div>")
    # the box
    t += (f"<div style='{ab(96, 840, 560, 300)}background:#F0E4CE;border:6px solid {G_INK};border-radius:10px;'></div>"
          f"<div style='{ab(346, 840, 60, 300)}background:{G_RED};border-left:6px solid {G_INK};border-right:6px solid {G_INK};'></div>"
          f"<div style='{ab(66, 790, 620, 70)}background:#F7EEDC;border:6px solid {G_INK};border-radius:10px;transform:rotate(-7deg);transform-origin:left bottom;'></div>")
    for k, (name, x, y, rot, sz) in enumerate([("mail", 150, 640, -12, 170), ("idcard", 300, 600, 6, 180), ("heart", 470, 650, 14, 150)]):
        t += f"<div style='{ab(x, y)}transform:rotate({rot}deg);'>{_spot(name, sz)}</div>"
    t += _bow(270, 760, 1.0)
    # tag with the count
    n, lab = g["badge"]
    t += (f"<svg style='{ab(640, 820)}' width='120' height='120'><path d='M10 10 C 60 40, 70 80, 110 110' stroke='{G_INK}' stroke-width='4' fill='none'/></svg>"
          f"<div style='{ab(720, 900, 300, 210)}background:{G_TAG};{_tag_shape()}transform:rotate(-6deg);display:flex;align-items:center;justify-content:center;gap:16px;'>"
          f"<span style=\"font-family:Inter;font-weight:900;font-size:120px;color:{G_RED};\">{n}</span>"
          f"<span style=\"font-family:'DM Sans';font-weight:800;font-size:30px;letter-spacing:4px;color:{G_INK};\">{lab}</span></div>")
    return t + E.footer(g["cta_url"], ink=G_INK, swipe_ink=G_RED)


def giftbox_step(g, i):
    s = g["steps"][i]
    t = _g_bg() + logo() + kick(step_label(g, i, "item"), G_INK)
    rows = "".join(f"<div style='display:flex;align-items:center;gap:26px;margin-top:40px;'>"
                   f"<div style='flex:none;width:28px;height:28px;background:{G_RED};transform:rotate(45deg);'></div>"
                   f"<div style=\"font-family:Inter;font-weight:700;font-size:43px;line-height:1.22;color:{G_INK};\">{p}</div></div>"
                   for p in s["points"])
    t += (f"<div style='{ab(56, 180, 968, 800)}background:{G_TAG};{_tag_shape()}box-shadow:0 20px 36px rgba(58,39,22,.3);'>"
          f"<div style='{ab(46, 380, 40, 40)}border-radius:50%;background:{G_KRAFT};box-shadow:inset 0 3px 6px rgba(0,0,0,.3);'></div>"
          f"<div style='{ab(130, 64)}display:inline-block;border:4px solid {G_RED};border-radius:8px;padding:6px 16px;"
          f"font-family:\"DM Sans\";font-weight:800;font-size:22px;letter-spacing:5px;color:{G_RED};transform:rotate(-3deg);'>ITEM {i + 1:02d}</div>"
          f"<div style=\"{ab(130, 150, 600)}font-family:Inter;font-weight:900;font-size:80px;line-height:1.02;letter-spacing:-3px;color:{G_INK};\">"
          f"{hi_wrap(s['title'], s.get('hi'), SERIF + f'color:{G_RED};')}</div>"
          f"<div style='{ab(748, 60, 180, 180)}border-radius:50%;background:{G_MINT};display:flex;align-items:center;justify-content:center;'>{_spot(s['icon'], 136)}</div>"
          f"<div style='{ab(130, 390, 800)}'>{rows}</div></div>")
    # string from the hole
    t += (f"<svg style='{ab(0, 520)}' width='120' height='200'><path d='M76 80 C 30 90, 20 140, 0 190' stroke='{G_INK}' stroke-width='4' fill='none'/></svg>")
    # ribbon band carries the tip
    t += (f"<div style='{ab(0, 1030, 1080, 150)}background:{G_RED};box-shadow:0 10px 20px rgba(58,39,22,.25);'>"
          f"<div style='{ab(250, 26, 770)}'>"
          f"<div style=\"font-family:'DM Sans';font-weight:800;font-size:19px;letter-spacing:5px;color:#FFD6DC;\">A NOTE FROM US</div>"
          f"<div style=\"font-family:Inter;font-weight:800;font-size:28px;line-height:1.22;color:#fff;margin-top:6px;\">{s['tip']}</div></div></div>")
    t += _bow(20, 1018, .95, -8)
    return t + E.footer(g["cta_url"], ink=G_INK, swipe_ink=G_RED)


def giftbox_cta(g):
    t = (f"<div style='position:absolute;inset:0;background:{G_RED};'></div>"
         f"<div style='{ab(780, 0, 90, 1350)}background:{G_TAG};opacity:.92;'></div>" + logo(False))
    q = hi_wrap(g["cta_title"], g.get("cta_hi", ""), SERIF + f"color:{G_TAG};")
    t += (f"<div style=\"{ab(56, 196, 700)}font-family:Inter;font-weight:900;font-size:84px;line-height:1.04;letter-spacing:-3px;color:#fff;\">{q}</div>"
          f"<div style=\"{ab(56, 420, 700)}font-family:'DM Sans';font-weight:600;font-size:30px;color:#FFD6DC;\">{g['cta_sub']}</div>")
    rows = "".join(f"<div style='display:flex;align-items:center;gap:20px;padding:22px 26px;background:{G_TAG};{_tag_shape()}margin-bottom:18px;"
                   f"padding-left:66px;'><span style=\"font-family:Inter;font-weight:900;font-size:34px;color:{G_RED};\">{k + 1:02d}</span>"
                   f"<span style=\"font-family:Inter;font-weight:800;font-size:38px;color:{G_INK};\">{s['title']}</span></div>"
                   for k, s in enumerate(g["steps"]))
    t += f"<div style='{ab(56, 520, 680)}'>{rows}</div>"
    t += _bow(715, 120, 1.0)
    return t + pill("Post your internship at", g["cta_url"], G_TAG, G_INK, y=1150, shadow=f"8px 8px 0 {G_INK}")


# =====================================================================================
#  COUNTDOWN - mission control: hiring is a launch, each stage is a T-minus
# =====================================================================================
K_BG, K_PANEL, K_GREEN, K_AMB, K_TXT, K_MUT = "#0A0F1F", "#131B35", "#39FF9F", "#FFB120", "#E9EEFF", "#7D88B0"
# Unquoted family names: MONO is dropped into both single- and double-quoted style
# attributes, and quoted names broke the single-quoted ones (the NOTE box).
MONO = "font-family:JetBrains Mono,SFMono-Regular,Menlo,Consolas,monospace;"


def _k_bg():
    return (f"<div style='position:absolute;inset:0;background:radial-gradient(120% 90% at 80% 0%,#18244A,{K_BG} 60%);"
            f"background-image:linear-gradient(rgba(125,136,176,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(125,136,176,.07) 1px,transparent 1px),"
            f"radial-gradient(120% 90% at 80% 0%,#18244A,{K_BG} 60%);background-size:54px 54px,54px 54px,100% 100%;'></div>")


def _flip(text, x, y, w, h, size):
    return (f"<div style='{ab(x, y, w, h)}border-radius:18px;background:linear-gradient(180deg,#1E2850 0 50%,#172042 50% 100%);"
            f"box-shadow:0 14px 26px rgba(0,0,0,.45),inset 0 0 0 2px rgba(255,255,255,.06);display:flex;align-items:center;justify-content:center;'>"
            f"<div style='{ab(0, h // 2 - 1, w, 3)}background:{K_BG};'></div>"
            f"<span style=\"{MONO}font-weight:700;font-size:{size}px;color:{K_AMB};letter-spacing:2px;\">{text}</span></div>")


def _track(g, cur, y):
    n = len(g["steps"])
    x0, x1 = 90, 990
    seg = (x1 - x0) / (n - 1)
    out = f"<div style='{ab(x0, y + 22, x1 - x0, 4)}background:#2A3560;'></div>"
    if cur > 0:
        out += f"<div style='{ab(x0, y + 22, int(seg * cur), 4)}background:{K_GREEN};'></div>"
    for k, s in enumerate(g["steps"]):
        cx = int(x0 + seg * k)
        col = K_GREEN if k < cur else (K_AMB if k == cur else "#2A3560")
        glow = f"box-shadow:0 0 18px {col};" if k <= cur else ""
        out += (f"<div style='{ab(cx - 24, y, 48, 48)}border-radius:50%;background:{K_BG};border:5px solid {col};box-sizing:border-box;{glow}'></div>"
                f"<div style=\"{ab(cx - 90, y + 60, 180)}text-align:center;{MONO}font-weight:700;font-size:18px;color:{col if k <= cur else K_MUT};\">"
                f"{s['when']}</div>")
    return out


def countdown_cover(g):
    t = _k_bg() + logo(False) + kick(g["kicker"], K_MUT)
    n, lab = g["badge"]
    t += (f"<div style=\"{ab(56, 196)}{MONO}font-weight:700;font-size:26px;letter-spacing:6px;color:{K_GREEN};\">T-MINUS</div>"
          + _flip(f"0{n}" if len(str(n)) == 1 else str(n), 56, 244, 300, 220, 150)
          + f"<div style=\"{ab(380, 320)}{MONO}font-weight:700;font-size:42px;letter-spacing:6px;color:{K_TXT};\">{lab}</div>")
    t += (f"<div style='{ab(56, 520, 968)}'>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:64px;line-height:1.04;letter-spacing:-2px;color:{K_TXT};\">{g['title_pre']}</div>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:136px;line-height:1;letter-spacing:-6px;color:{K_AMB};\">{g['title_hi']}</div>"
          f"<div style=\"font-family:Inter;font-weight:900;font-size:136px;line-height:1;letter-spacing:-6px;color:{K_TXT};\">{g['title_post']}</div>"
          f"<div style=\"{MONO}font-size:28px;color:{K_MUT};margin-top:22px;\">&gt; {g['sub']}</div></div>")
    # radar
    t += (f"<div style='{ab(700, 150, 330, 330)}border-radius:50%;border:3px solid rgba(57,255,159,.5);"
          f"background:conic-gradient(from 20deg,rgba(57,255,159,.35),rgba(57,255,159,0) 25%);'>"
          f"<div style='{ab(55, 55, 214, 214)}border-radius:50%;border:2px solid rgba(57,255,159,.35);'></div>"
          f"<div style='{ab(110, 110, 104, 104)}border-radius:50%;border:2px solid rgba(57,255,159,.35);'></div>"
          f"<div style='{ab(155, 155, 14, 14)}border-radius:50%;background:{K_GREEN};box-shadow:0 0 14px {K_GREEN};'></div>"
          f"<div style='{ab(232, 86, 14, 14)}border-radius:50%;background:{K_AMB};box-shadow:0 0 14px {K_AMB};'></div></div>")
    t += _track(g, -1, 1060)
    return t + E.footer(g["cta_url"], ink=K_TXT, swipe_ink=K_GREEN)


def countdown_step(g, i):
    s = g["steps"][i]
    t = _k_bg() + logo(False) + kick(step_label(g, i, "stage"), K_MUT)
    t += _track(g, i, 176)
    t += _flip(s["when"], 56, 330, 420, 150, 62)
    t += (f"<div style='{ab(874, 316, 150, 150)}border-radius:50%;background:{K_PANEL};border:3px solid {K_GREEN};"
          f"display:flex;align-items:center;justify-content:center;box-shadow:0 0 26px rgba(57,255,159,.35);'>{_spot(s['icon'], 104)}</div>")
    t += (f"<div style=\"{ab(56, 520, 968)}font-family:Inter;font-weight:900;font-size:82px;line-height:1.02;letter-spacing:-3px;color:{K_TXT};\">"
          f"{hi_wrap(s['title'], s.get('hi'), f'color:{K_AMB};')}</div>")
    rows = "".join(f"<div style='display:flex;align-items:center;gap:24px;padding:26px 28px;background:{K_PANEL};border-radius:20px;margin-bottom:18px;'>"
                   f"<span style=\"flex:none;{MONO}font-weight:700;font-size:20px;color:{K_BG};background:{K_GREEN};border-radius:8px;padding:6px 12px;\">GO</span>"
                   f"<span style=\"font-family:Inter;font-weight:700;font-size:40px;color:{K_TXT};\">{p}</span></div>"
                   for p in s["points"])
    t += f"<div style='{ab(56, 640, 968)}'>{rows}</div>"
    t += (f"<div style='{ab(56, 1040, 968)}border:2px solid rgba(57,255,159,.45);border-radius:18px;padding:20px 28px;box-sizing:border-box;"
          f"background:rgba(57,255,159,.06);{MONO}font-size:26px;line-height:1.35;color:{K_GREEN};'>"
          f"<span style='color:{K_AMB};font-weight:700;'>&gt; NOTE:</span> {s['tip']}</div>")
    return t + E.footer(g["cta_url"], ink=K_TXT, swipe_ink=K_GREEN)


def countdown_cta(g):
    t = _k_bg() + logo(False)
    q = hi_wrap(g["cta_title"], g.get("cta_hi", ""), f"color:{K_AMB};")
    t += (f"<div style=\"{ab(56, 196, 968)}font-family:Inter;font-weight:900;font-size:88px;line-height:1.02;letter-spacing:-3px;color:{K_TXT};\">{q}</div>"
          f"<div style=\"{ab(56, 410, 900)}{MONO}font-size:28px;color:{K_MUT};\">&gt; {g['cta_sub']}</div>")
    rows = "".join(f"<div style='display:flex;align-items:center;gap:24px;padding:24px 28px;background:{K_PANEL};border-radius:20px;margin-bottom:16px;'>"
                   f"<span style=\"flex:none;width:170px;{MONO}font-weight:700;font-size:26px;color:{K_AMB};\">{s['when']}</span>"
                   f"<span style=\"flex:1;font-family:Inter;font-weight:800;font-size:37px;color:{K_TXT};\">{s['title']}</span>"
                   f"<span style='flex:none;width:16px;height:16px;border-radius:50%;background:{K_GREEN};box-shadow:0 0 12px {K_GREEN};'></span></div>"
                   for s in g["steps"])
    t += f"<div style='{ab(56, 500, 968)}'>{rows}</div>"
    return t + pill("Post your internship at", g["cta_url"], K_AMB, K_BG, y=1150, shadow=f"0 0 30px rgba(255,177,32,.45)")


WORLDS_D = {
    "posters": (posters_cover, posters_step, posters_cta),
    "versus": (versus_cover, versus_step, versus_cta),
    "feed": (feed_cover, feed_step, feed_cta),
    "giftbox": (giftbox_cover, giftbox_step, giftbox_cta),
    "countdown": (countdown_cover, countdown_step, countdown_cta),
}
