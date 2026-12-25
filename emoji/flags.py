"""Country and subdivision flags: public flag artwork on waving cloth."""
from pathlib import Path

from emojikit.signs import flag, svg
from . import emoji

ART = Path(__file__).resolve().parent.parent/"assets/flags"
ALIAS = {"ac": "sh-ac", "ta": "sh-ta", "ea": "es", "cp": "fr"}
CODES = """ac ad ae af ag ai al am ao aq ar as at au aw ax az ba bb bd be bf bg bh bi bj bl bm bn bo bq br bs bt bv bw by bz ca cc cd cf cg
ch ci ck cl cm cn co cp cq cr cu cv cw cx cy cz de dg dj dk dm do dz ea ec ee eg eh er es et eu fi fj fk fm fo fr ga gb gd ge gf gg gh gi gl
gm gn gp gq gr gs gt gu gw gy hk hm hn hr ht hu ic id ie il im in io iq ir is it je jm jo jp ke kg kh ki km kn kp kr kw ky kz la lb lc li lk
lr ls lt lu lv ly ma mc md me mf mg mh mk ml mm mn mo mp mq mr ms mt mu mv mw mx my mz na nc ne nf ng ni nl no np nr nu nz om pa pe pf pg ph
pk pl pm pn pr ps pt pw py qa re ro rs ru rw sa sb sc sd se sg sh si sj sk sl sm sn so sr ss st sv sx sy sz ta tc td tf tg th tj tk tl tm tn
to tr tt tv tw tz ua ug um un us uy uz va vc ve vg vi vn vu wf ws xk ye yt za zm zw""".split()


def _art(code):
    return svg(ART/f"{ALIAS.get(code, code)}.svg")


def _nepal(c):
    """Two stacked pennants, cut out of the 4:3 artwork."""
    art = _art("np")
    k = art.shape[1]/640
    x0, x1, y0, y1 = 0, 394, 2, 480
    art = art[int(y0*k):int(y1*k), int(x0*k):int(x1*k)].copy()
    art[art[..., 3] < 255, :3] = 0, 0, 99                # the border runs on past the cut
    v = lambda y: 1 - (y-y0)/(y1-y0)
    flag(c, art, w=1.42, h=1.72, wave=.1, turns=.8, outline=[(0, .96), (v(250), .375), (v(246), 1), (1, .015)])


emoji("🇳🇵")(_nepal)
CODES.remove("np")

for _c in CODES:
    emoji("".join(chr(0x1F1E6 + ord(x) - 97) for x in _c))(lambda c, k=_c: flag(c, _art(k)))

for _c in ("gb-eng", "gb-sct", "gb-wls"):
    emoji("🏴" + "".join(chr(0xE0000 + ord(x)) for x in _c.replace("-", "")) + "\U000E007F")(lambda c, k=_c: flag(c, _art(k)))
