# -*- coding: utf-8 -*-
"""
gerar_assets.py — Gera os SVGs do README (Frutiger Aero + Windows 7 + MSN + colagem/papel rasgado).

v3: as janelas voltaram a ter TEXTO (nome, status, títulos, barra de endereço, botões).
    O mesmo texto vai no atributo alt/aria-label de cada imagem no README, e o conteúdo
    longo (Sobre mim, certificação, nomes das ferramentas) continua em Markdown real,
    selecionável e legível por IAs.

Uso (na raiz do repositório):
    python scripts/gerar_assets.py               # gera tudo (precisa de internet p/ os ícones)
    python scripts/gerar_assets.py --sem-icones  # só as molduras, mantém os orbs já gerados

Somente biblioteca padrão do Python 3.8+.
"""
import base64, html, random, sys, urllib.request
from pathlib import Path

# ───────────── Paleta ─────────────
IND, LAV, PLA, STR, FLG = "#2B2D42", "#8D99AE", "#EDF2F4", "#EF233C", "#D90429"
FONT = "'Segoe UI', 'Segoe UI Variable', Tahoma, 'Helvetica Neue', Arial, sans-serif"
HAND = "'Segoe Print', 'Comic Sans MS', 'Segoe UI', cursive"

ROOT = Path(__file__).resolve().parent.parent
OUT, ICON_OUT = ROOT / "assets", ROOT / "assets" / "icons"

# ───────────── Textos exibidos nas janelas (edite aqui) ─────────────
NOME       = "Lucas Ramalho"
STATUS     = "(Ocupado) transformando dados em informação"
MENSAGEM   = "♪ Power BI • Power Platform • SQL • Python"
CARGO      = "Assistente de Dados  |  Gestão da Informação"
LOCAL      = "Contatos online (1)  ·  Recife, PE"
SAUDACAO   = ("Olá! Bem-vindo ao meu ", "GitHub!")

# ───────────── Ícones (arquivo, URL, categoria) ─────────────
ICONS = [
    ("power-bi",       "https://cdn.jsdelivr.net/gh/microsoft/PowerBI-Icons@main/SVG/Power-BI.svg", "ms"),
    ("power-automate", "https://cdn.jsdelivr.net/gh/microsoft/PowerBI-Icons@main/SVG/Power-Automate-Colored.svg", "ms"),
    ("power-apps",     "https://cdn.jsdelivr.net/gh/microsoft/PowerBI-Icons@main/SVG/Power-Apps-Colored.svg", "ms"),
    ("dataverse",      "https://cdn.jsdelivr.net/gh/microsoft/PowerBI-Icons@main/SVG/Dataverse-Colored.svg", "ms"),
    ("power-query",    "https://cdn.jsdelivr.net/gh/microsoft/PowerBI-Icons@main/SVG/Power-Query-Colored.svg", "ms"),
    ("dynamics-365",   "https://cdn.jsdelivr.net/gh/DamoBird365/microsoft-cloud-icons@master/icons/dynamics-365/dynamics-365.svg", "ms"),
    ("excel",          "https://cdn.jsdelivr.net/gh/DamoBird365/microsoft-cloud-icons@master/icons/microsoft-365/excel.svg", "ms"),
    ("azure",          "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/azure/azure-original.svg", "ms"),
    ("knime",          "https://cdn.simpleicons.org/knime/FDD500", "data"),
    ("python",         "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg", "data"),
    ("pandas",         "https://cdn.simpleicons.org/pandas/150458", "data"),
    ("r",              "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/r/r-original.svg", "data"),
    ("postgresql",     "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/postgresql/postgresql-original.svg", "data"),
    ("mysql",          "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/mysql/mysql-original.svg", "data"),
    ("sql-server",     "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/microsoftsqlserver/microsoftsqlserver-plain.svg", "data"),
    ("git",            "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg", "prod"),
    ("vscode",         "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/vscode/vscode-original.svg", "prod"),
    ("powershell",     "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/powershell/powershell-original.svg", "prod"),
    ("trello",         "https://cdn.simpleicons.org/trello/0052CC", "prod"),
    ("gimp",           "https://cdn.simpleicons.org/gimp/5C5543", "prod"),
    ("premiere-pro",   "https://skillicons.dev/icons?i=pr", "prod"),
    ("discord",        "https://cdn.simpleicons.org/discord/5865F2", "prod"),
]
TINT = {"ms": ("#B7C0CF", LAV, "#5E6880"), "data": ("#F7A3AD", STR, FLG), "prod": ("#8D93AE", "#4A4E6A", IND)}

esc = lambda s: html.escape(s, quote=True)

# ═════════════ ORB Aero (camadas dos tutoriais) ═════════════
def orb_svg(slug, data_uri, cat, label):
    light, base, dark = TINT[cat]; u = slug.replace("-", "")
    icon = f'<image href="{data_uri}" x="27" y="25" width="42" height="42" preserveAspectRatio="xMidYMid meet"/>' if data_uri else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96" role="img" aria-label="{esc(label)}">
<title>{esc(label)}</title>
<defs>
  <radialGradient id="b{u}" cx=".5" cy=".68" r=".62"><stop offset="0" stop-color="#fff"/><stop offset=".38" stop-color="{PLA}"/><stop offset=".72" stop-color="{light}"/><stop offset=".9" stop-color="{base}"/><stop offset="1" stop-color="{dark}"/></radialGradient>
  <linearGradient id="r{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".55" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <linearGradient id="k{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".5" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="#fff" stop-opacity=".6"/></linearGradient>
  <filter id="g{u}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3.5"/></filter>
  <filter id="s{u}" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="2.5"/></filter>
  <filter id="w{u}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>
  <clipPath id="c{u}"><circle cx="48" cy="45" r="37"/></clipPath>
</defs>
<circle cx="48" cy="45" r="40" fill="{base}" opacity=".45" filter="url(#g{u})"/>
<ellipse cx="48" cy="88" rx="26" ry="4.5" fill="{IND}" opacity=".45" filter="url(#s{u})"/>
<circle cx="48" cy="45" r="37" fill="url(#b{u})"/>
<circle cx="48" cy="45" r="35.5" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="3"/>
<ellipse cx="48" cy="70" rx="24" ry="12" fill="{base}" opacity=".35" filter="url(#w{u})" clip-path="url(#c{u})"/>
{icon}
<ellipse cx="48" cy="25" rx="26" ry="16" fill="url(#r{u})" opacity=".85"/>
<circle cx="48" cy="45" r="37" fill="none" stroke="url(#k{u})" stroke-width="1.2"/>
<circle cx="48" cy="45" r="37.6" fill="none" stroke="{dark}" stroke-opacity=".55" stroke-width=".8"/>
</svg>'''

def fetch_data_uri(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (readme-assets)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = r.read(); ctype = (r.headers.get("Content-Type") or "").lower()
    if b"<svg" in data[:800] or "svg" in ctype: mime = "image/svg+xml"
    elif data[:8] == b"\x89PNG\r\n\x1a\n": mime = "image/png"
    else: mime = ctype.split(";")[0] or "image/png"
    return f"data:{mime};base64," + base64.b64encode(data).decode()

# ═════════════ Peças compartilhadas ═════════════
def defs(u):
    return f'''<defs>
  <filter id="paper{u}" x="-6%" y="-20%" width="112%" height="150%">
    <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="7" result="n"/>
    <feColorMatrix in="n" type="matrix" values=".33 .33 .33 0 0 .33 .33 .33 0 0 .33 .33 .33 0 0 0 0 0 0 1" result="g"/>
    <feComponentTransfer in="g" result="s"><feFuncR type="linear" slope=".14" intercept=".86"/><feFuncG type="linear" slope=".14" intercept=".86"/><feFuncB type="linear" slope=".14" intercept=".86"/></feComponentTransfer>
    <feBlend in="SourceGraphic" in2="s" mode="multiply" result="t"/><feComposite in="t" in2="SourceAlpha" operator="in" result="p"/>
    <feGaussianBlur in="SourceAlpha" stdDeviation="3" result="b"/><feOffset in="b" dx="1" dy="3" result="o"/>
    <feFlood flood-color="{IND}" flood-opacity=".45"/><feComposite in2="o" operator="in" result="sh"/>
    <feMerge><feMergeNode in="sh"/><feMergeNode in="p"/></feMerge>
  </filter>
  <filter id="shadow{u}" x="-5%" y="-10%" width="110%" height="130%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="5"/><feOffset dy="4" result="o"/>
    <feFlood flood-color="#000" flood-opacity=".35"/><feComposite in2="o" operator="in" result="sh"/>
    <feMerge><feMergeNode in="sh"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <linearGradient id="glass{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9AA5B8"/><stop offset=".48" stop-color="{LAV}"/><stop offset=".52" stop-color="#5E6680"/><stop offset="1" stop-color="{IND}"/></linearGradient>
  <linearGradient id="body{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{IND}"/><stop offset="1" stop-color="#1E1F2E"/></linearGradient>
  <linearGradient id="red{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7606F"/><stop offset=".5" stop-color="{STR}"/><stop offset=".51" stop-color="{FLG}"/><stop offset="1" stop-color="#B00322"/></linearGradient>
  <linearGradient id="btn{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9D1DC"/><stop offset=".5" stop-color="{LAV}"/><stop offset=".51" stop-color="#6F7A90"/><stop offset="1" stop-color="#4A5068"/></linearGradient>
  <linearGradient id="shine{u}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <radialGradient id="bubble{u}" cx=".35" cy=".3" r=".7"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".35" stop-color="{PLA}" stop-opacity=".35"/><stop offset=".85" stop-color="{LAV}" stop-opacity=".25"/><stop offset="1" stop-color="{PLA}" stop-opacity=".8"/></radialGradient>
  <pattern id="dots{u}" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{IND}" opacity=".18"/></pattern>
  <pattern id="lines{u}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M0 23.5H24" stroke="{LAV}" opacity=".35"/></pattern>
</defs>'''

def torn(x, y, w, h, sides="tb", amp=4, seed=1):
    """Retângulo com bordas rasgadas nos lados indicados (t, r, b, l)."""
    r = random.Random(seed)
    def edge(p0, p1, rough):
        (ax, ay), (bx, by) = p0, p1
        L = max(abs(bx-ax), abs(by-ay)); pts = []; t = 0
        while t < L:
            f = t / L; px, py = ax+(bx-ax)*f, ay+(by-ay)*f
            if rough:
                d = r.uniform(-amp, amp)
                if ay == by: py += d
                else: px += d
            pts.append((px, py)); t += r.uniform(5, 13) if rough else L
        return pts
    tl, tr, br, bl = (x, y), (x+w, y), (x+w, y+h), (x, y+h)
    pts = edge(tl, tr, 't' in sides) + edge(tr, br, 'r' in sides) + edge(br, bl, 'b' in sides) + edge(bl, tl, 'l' in sides)
    return "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + " Z"

def tape(cx, cy, w=70, h=20, rot=-8, color=STR, op=.8, seed=3):
    p = torn(-w/2, -h/2, w, h, "lr", amp=2.5, seed=seed)
    return (f'<g transform="translate({cx},{cy}) rotate({rot})"><path d="{p}" fill="{color}" opacity="{op}"/>'
            f'<path d="M{-w/2+3},{-h/2+4} H{w/2-3}" stroke="#fff" stroke-opacity=".35" stroke-width="2"/></g>')

def text(x, y, s, size=14, fill=PLA, weight=400, anchor="start", italic=False, outline=None, font=FONT, extra=""):
    """Texto com contorno opcional (paint-order) para legibilidade sobre vidro."""
    st = f' stroke="{outline}" stroke-width="3" stroke-linejoin="round" paint-order="stroke"' if outline else ""
    it = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}"{it}{st}{extra}>{s}</text>')

def win_buttons(xr, y, u, h=20):
    cw, mw = 44, 27; xc = xr-cw; xm = xc-mw; xn = xm-mw
    return f'''<rect x="{xn}" y="{y}" width="{mw}" height="{h}" rx="4" fill="url(#btn{u})" stroke="{IND}" stroke-opacity=".6"/>
<rect x="{xn+9}" y="{y+13}" width="9" height="3" fill="{PLA}"/>
<rect x="{xm}" y="{y}" width="{mw}" height="{h}" rx="4" fill="url(#btn{u})" stroke="{IND}" stroke-opacity=".6"/>
<rect x="{xm+8}" y="{y+5}" width="11" height="9" fill="none" stroke="{PLA}" stroke-width="2"/>
<rect x="{xc}" y="{y}" width="{cw}" height="{h}" rx="4" fill="url(#red{u})" stroke="#7A0015" stroke-opacity=".7"/>
<path d="M{xc+17},{y+5} l10,10 M{xc+27},{y+5} l-10,10" stroke="{PLA}" stroke-width="2.4" stroke-linecap="round"/>'''

def titlebar(x, y, w, u, title, h=32, r=10):
    return f'''<clipPath id="tb{u}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>
<rect x="{x}" y="{y}" width="{w}" height="{h+r}" rx="{r}" fill="url(#glass{u})" clip-path="url(#tb{u})"/>
<rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h/2-2}" rx="{r-2}" fill="#fff" opacity=".18"/>
<rect x="{x-160}" y="{y}" width="160" height="{h}" fill="url(#shine{u})" clip-path="url(#tb{u})">
  <animate attributeName="x" values="{x-160};{x+w};{x+w}" keyTimes="0;.35;1" dur="7s" repeatCount="indefinite"/></rect>
<circle cx="{x+20}" cy="{y+h/2}" r="8" fill="url(#red{u})" stroke="{PLA}" stroke-width="1.5"/>
<circle cx="{x+17}" cy="{y+h/2-3}" r="2.5" fill="#fff" opacity=".7"/>
{text(x+36, y+h/2+5, esc(title), 14, PLA, 600, outline=IND)}
{win_buttons(x+w-8, y+6, u)}'''

def svg(w, h, body, u, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
            f'<title>{esc(label)}</title>{defs(u)}{body}</svg>')

def star(x, y, s=1, c=STR):
    return (f'<path transform="translate({x} {y}) scale({s})" d="M0,-12 C2,-3 3,-2 12,0 C3,2 2,3 0,12 C-2,3 -3,2 -12,0 C-3,-2 -2,-3 0,-12Z" fill="{c}">'
            f'<animate attributeName="opacity" values="1;.3;1" dur="3s" repeatCount="indefinite"/></path>')

def bubble(cx, cy, r, u, d=0):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#bubble{u})" stroke="#fff" stroke-opacity=".7">'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="5s" begin="{d}s" repeatCount="indefinite"/></circle>')

# ═════════════ HERO — janela do Messenger com texto ═════════════
def hero():
    u = "h"; b = []
    base = torn(10, 16, 880, 316, "tblr", 4, 11)
    b += [f'<path d="{base}" fill="{LAV}" filter="url(#paper{u})"/>', f'<path d="{base}" fill="url(#dots{u})"/>',
          f'<path d="{torn(600, 24, 270, 120, "tblr", 5, 21)}" fill="{PLA}" opacity=".55" transform="rotate(4 735 84)"/>',
          f'<path d="{torn(24, 230, 220, 90, "tblr", 5, 22)}" fill="{IND}" opacity=".25" transform="rotate(-5 134 275)"/>']
    for a in [(860, 300, 26, 0), (40, 60, 18, 1.2), (575, 28, 12, .6), (885, 170, 14, 2), (30, 205, 10, 1.6)]:
        b.append(bubble(*a[:3], u, a[3]))
    x, y, w, h = 52, 40, 590, 236
    b.append(f'<g filter="url(#shadow{u})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="url(#body{u})" stroke="{PLA}" stroke-opacity=".55"/></g>')
    b.append(titlebar(x, y, w, u, f"{NOME} — Messenger"))
    ax, ay = x+26, y+56
    b += [f'<rect x="{ax-4}" y="{ay-4}" width="128" height="128" rx="16" fill="url(#btn{u})" stroke="{PLA}" stroke-width="1.5"/>',
          f'<rect x="{ax+4}" y="{ay+4}" width="112" height="112" rx="10" fill="url(#red{u})"/>',
          text(ax+60, ay+78, "LR", 46, PLA, 700, "middle"),
          f'<rect x="{ax+6}" y="{ay+6}" width="108" height="48" rx="9" fill="#fff" opacity=".18"/>']
    tx = x+176
    b += [text(tx, y+90, esc(NOME), 30, PLA, 700),
          f'<circle cx="{tx+7}" cy="{y+113}" r="6" fill="{STR}" stroke="{PLA}" stroke-width="1.5"><animate attributeName="opacity" values="1;.45;1" dur="2s" repeatCount="indefinite"/></circle>',
          text(tx+20, y+118, esc(STATUS), 14, LAV),
          f'<rect x="{tx}" y="{y+132}" width="388" height="34" rx="6" fill="{PLA}" opacity=".1" stroke="{LAV}" stroke-opacity=".5"/>',
          text(tx+12, y+154, esc(MENSAGEM), 14, PLA, italic=True),
          text(tx, y+192, esc(CARGO), 13, LAV),
          f'<path d="M{x+1},{y+h-26} H{x+w-1}" stroke="{LAV}" stroke-opacity=".35"/>',
          text(x+16, y+h-9, esc(LOCAL), 11, LAV)]
    # polaroid
    pc = [f'<path d="{torn(0, 0, 196, 214, "tblr", 3, 31)}" fill="{PLA}" filter="url(#paper{u})"/>',
          f'<rect x="14" y="14" width="168" height="140" fill="{IND}"/><rect x="14" y="14" width="168" height="140" fill="url(#lines{u})"/>']
    for i, (bx, bh) in enumerate([(34, 70), (64, 48), (94, 92), (124, 62), (154, 112)]):
        pc.append(f'<rect x="{bx}" y="{142-bh}" width="18" height="{bh}" rx="3" fill="{STR if i == 4 else LAV}">'
                  f'<animate attributeName="height" values="0;{bh}" dur=".9s" begin="{i*.15}s" fill="freeze"/>'
                  f'<animate attributeName="y" values="142;{142-bh}" dur=".9s" begin="{i*.15}s" fill="freeze"/></rect>')
    pc += [f'<polyline points="43,64 73,86 103,44 133,74 163,26" fill="none" stroke="{PLA}" stroke-width="2.5" stroke-linejoin="round"/>',
           f'<circle cx="163" cy="26" r="4" fill="{PLA}"/>', text(98, 190, "insights ✦", 20, IND, anchor="middle", font=HAND)]
    b.append(f'<g transform="translate(672 52) rotate(5 98 107)">{"".join(pc)}</g>')
    b.append(tape(770, 54, 84, 22, -6, LAV, .85, 41))
    # faixa de saudação rasgada
    a, g = SAUDACAO
    sg = (f'<path d="{torn(0, 0, 500, 54, "tblr", 3.5, 51)}" fill="{PLA}" filter="url(#paper{u})"/>'
          + text(250, 36, f'{esc(a)}<tspan fill="{FLG}">{esc(g)}</tspan>', 25, IND, 800, "middle"))
    b.append(f'<g transform="translate(330 268) rotate(-2.5 250 27)">{sg}</g>')
    b += [tape(338, 282, 64, 20, -40, STR, .8, 61), tape(822, 288, 64, 20, 30, STR, .8, 62), tape(62, 44, 72, 20, -35, PLA, .7, 63),
          star(300, 300), star(300, 30, .8), star(875, 92, .7)]
    label = f"{NOME} — {STATUS}. {MENSAGEM}. {CARGO}. {a}{g}"
    return svg(900, 350, "".join(b), u, label)

# ═════════════ Topo / base de janela (o conteúdo fica no Markdown) ═════════════
def win_top(kind, title, info, seed, name):
    """kind='msn': barra 'Para:' + digitando | kind='explorer': endereço + pesquisa."""
    u = "t" + name; b = []
    p = torn(6, 4, 888, 84, "tlr", 3.5, seed)
    b += [f'<path d="{p}" fill="{LAV}" filter="url(#paper{u})"/>', f'<path d="{p}" fill="url(#dots{u})"/>',
          titlebar(20, 14, 860, u, title), f'<rect x="20" y="46" width="860" height="38" fill="{IND}"/>']
    if kind == "explorer":
        b += [f'<circle cx="40" cy="65" r="10" fill="url(#btn{u})" stroke="{PLA}" stroke-opacity=".6"/><path d="M43,60 l-5,5 l5,5" fill="none" stroke="{PLA}" stroke-width="2"/>',
              f'<circle cx="64" cy="65" r="10" fill="url(#btn{u})" stroke="{PLA}" stroke-opacity=".6"/><path d="M61,60 l5,5 l-5,5" fill="none" stroke="{PLA}" stroke-width="2"/>',
              f'<rect x="84" y="53" width="620" height="24" rx="4" fill="{PLA}" stroke="{LAV}"/>',
              f'<path d="M94,59 h8 l2,3 h10 v9 h-20z" fill="{STR}"/>', text(122, 70, esc(info), 13, IND),
              f'<rect x="714" y="53" width="156" height="24" rx="4" fill="{PLA}" stroke="{LAV}"/>',
              text(726, 70, "Pesquisar…", 12, LAV, italic=True),
              f'<circle cx="853" cy="64" r="5" fill="none" stroke="{IND}" stroke-width="1.6"/><path d="M857,68 l4,4" stroke="{IND}" stroke-width="1.8"/>']
    else:
        b += [text(36, 70, f'<tspan font-weight="700">Para:</tspan> {esc(info)}', 13, PLA)]
        for i, c in enumerate([STR, LAV, PLA, LAV]):
            cx = 640 + i*34
            b.append(f'<circle cx="{cx}" cy="65" r="11" fill="url(#btn{u})" stroke="{PLA}" stroke-opacity=".6"/><circle cx="{cx}" cy="65" r="5" fill="{c}"/>')
        b += [f'<circle cx="790" cy="65" r="5" fill="{STR}"><animate attributeName="opacity" values="1;.35;1" dur="1.6s" repeatCount="indefinite"/></circle>',
              text(800, 70, "digitando…", 12, LAV, italic=True)]
    b.append(tape(860, 12, 70, 20, 28, STR, .8, seed+5))
    return svg(900, 92, "".join(b), u, f"{title} — {info}")

def win_bottom(kind, status, seed, name):
    u = "b" + name; b = []
    p = torn(6, 2, 888, 60, "blr", 3.5, seed)
    b += [f'<path d="{p}" fill="{LAV}" filter="url(#paper{u})"/>', f'<path d="{p}" fill="url(#dots{u})"/>']
    if kind == "msn":
        b += [f'<path d="M20,6 H880 V40 Q880,48 872,48 H28 Q20,48 20,40 Z" fill="{IND}"/>',
              f'<rect x="32" y="13" width="720" height="28" rx="5" fill="{PLA}" stroke="{LAV}"/>',
              f'<rect x="42" y="20" width="1.6" height="14" fill="{IND}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>',
              text(50, 32, esc(status), 13, LAV),
              f'<rect x="764" y="13" width="104" height="28" rx="5" fill="url(#red{u})" stroke="#7A0015" stroke-opacity=".6"/>',
              f'<rect x="766" y="15" width="100" height="11" rx="4" fill="#fff" opacity=".25"/>',
              text(816, 32, "Enviar", 14, PLA, 700, "middle")]
    else:
        b += [f'<path d="M20,6 H880 V30 Q880,38 872,38 H28 Q20,38 20,30 Z" fill="{IND}"/>',
              text(34, 27, esc(status), 12, PLA),
              f'<g transform="translate(846 14)"><rect width="16" height="16" rx="3" fill="url(#red{u})"/><rect x="2" y="2" width="12" height="6" rx="2" fill="#fff" opacity=".3"/></g>']
    b.append(tape(46, 56, 66, 18, -12, PLA, .75, seed+3))
    return svg(900, 70, "".join(b), u, status)

def divider():
    u = "d"; b = [f'<path d="{torn(0, 10, 900, 18, "tb", 4, 91)}" fill="{LAV}" filter="url(#paper{u})"/>',
                  f'<path d="{torn(120, 20, 660, 8, "tb", 2.5, 92)}" fill="{STR}"/>',
                  f'<path d="{torn(0, 10, 900, 18, "tb", 4, 91)}" fill="url(#dots{u})"/>']
    b += [f'<circle cx="{cx}" cy="19" r="7" fill="url(#bubble{u})" stroke="#fff" stroke-opacity=".8"/>' for cx in (60, 450, 840)]
    return svg(900, 40, "".join(b), u, "divisor")

def tape_icon(color, seed):
    return svg(60, 24, tape(30, 12, 52, 16, -8, color, .9, seed), "f" + str(seed), "fita")

def footer():
    u = "ft"; b = []
    p = torn(0, 6, 900, 50, "t", 6, 101)
    b += [f'<path d="{p}" fill="{LAV}" filter="url(#paper{u})"/>', f'<path d="{p}" fill="url(#dots{u})"/>',
          text(450, 38, "Obrigado pela visita! ✦", 18, IND, anchor="middle", font=HAND),
          f'<rect x="0" y="54" width="900" height="50" rx="8" fill="url(#glass{u})"/>',
          f'<rect x="2" y="56" width="896" height="20" rx="7" fill="#fff" opacity=".15"/>',
          f'<circle cx="34" cy="79" r="20" fill="url(#red{u})" stroke="{PLA}" stroke-width="1.5"/>',
          f'<ellipse cx="34" cy="70" rx="13" ry="8" fill="#fff" opacity=".35"/>', star(34, 80, .75, PLA)]
    icons = [f'<rect x="-8" y="0" width="4" height="8" fill="{PLA}"/><rect x="-2" y="-6" width="4" height="14" fill="{PLA}"/><rect x="4" y="-3" width="4" height="11" fill="{STR}"/>',
             f'<rect x="-9" y="-7" width="18" height="12" rx="3" fill="{PLA}"/><path d="M-4,5 l-2,5 l6,-5z" fill="{PLA}"/>',
             f'<path d="M-10,-6 h7 l2,3 h11 v12 h-20z" fill="{PLA}"/><rect x="-10" y="-1" width="20" height="10" fill="{LAV}"/>',
             f'<rect x="-9" y="-8" width="18" height="16" rx="2" fill="none" stroke="{PLA}" stroke-width="2"/><path d="M-5,-2 l4,3 l-4,3" stroke="{PLA}" stroke-width="2" fill="none"/>']
    for i, ic in enumerate(icons):
        bx = 74 + i*56; act = i == 1
        b.append(f'<rect x="{bx}" y="60" width="48" height="38" rx="5" fill="{"#fff" if act else IND}" opacity="{.22 if act else .45}" stroke="{PLA}" stroke-opacity=".4"/><g transform="translate({bx+24} 80)">{ic}</g>')
    b += [f'<path d="M716,62 V96" stroke="{PLA}" stroke-opacity=".3"/>', text(730, 84, "PT-BR", 12, PLA, 600),
          f'<circle cx="790" cy="79" r="5" fill="{STR}"><animate attributeName="opacity" values="1;.4;1" dur="2s" repeatCount="indefinite"/></circle>',
          text(872, 76, "feito com", 12, PLA, 600, "end"), text(872, 92, "dados &amp; ♥", 12, PLA, anchor="end")]
    return svg(900, 110, "".join(b), u, "Obrigado pela visita! Feito com dados e ♥")

# ═════════════ Execução ═════════════
def main():
    OUT.mkdir(exist_ok=True); ICON_OUT.mkdir(exist_ok=True)
    files = {
        "hero.svg": hero(), "divider.svg": divider(), "footer.svg": footer(),
        "msn-top.svg": win_top("msn", "Conversa — Sobre mim", "Visitante <voce@github.com>", 111, "msn"),
        "msn-bottom.svg": win_bottom("msn", "Digite sua mensagem…", 121, "msn"),
        "cert-top.svg": win_top("explorer", "Certificações", "C:\\Lucas\\Certificações", 131, "cert"),
        "cert-bottom.svg": win_bottom("explorer", "1 item  •  Microsoft Learn", 141, "cert"),
        "tools-top.svg": win_top("explorer", "Ferramentas e Aplicativos que constantemente uso", "C:\\Lucas\\Ferramentas", 151, "tools"),
        "tools-bottom.svg": win_bottom("explorer", "22 itens  •  Microsoft  •  Dados  •  Produtividade", 161, "tools"),
        "tape-indigo.svg": tape_icon(IND, 171), "tape-red.svg": tape_icon(STR, 181), "tape-lavender.svg": tape_icon(LAV, 191),
    }
    for n, c in files.items():
        (OUT / n).write_text(c, encoding="utf-8")
    for old in ("explorer-top.svg", "explorer-bottom.svg"):   # arquivos da v2 que não são mais usados
        (OUT / old).unlink(missing_ok=True)
    print(f"✔ {len(files)} molduras geradas em {OUT}")

    if "--sem-icones" in sys.argv:
        return
    ok = 0
    for slug, url, cat in ICONS:
        try:
            uri = fetch_data_uri(url); ok += 1; st = "✔"
        except Exception as e:
            uri, st = None, f"✘ ({e.__class__.__name__}) — orb gerado sem ícone"
        (ICON_OUT / f"{slug}.svg").write_text(orb_svg(slug, uri, cat, slug), encoding="utf-8")
        print(f"  {st} {slug}")
    print(f"✔ {ok}/{len(ICONS)} orbs com ícone em {ICON_OUT}")

if __name__ == "__main__":
    main()
