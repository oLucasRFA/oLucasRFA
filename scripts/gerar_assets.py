# -*- coding: utf-8 -*-
"""
Gerador dos assets SVG do README (estética Frutiger Aero + Windows 7 + MSN + colagem/papel rasgado).
Paleta: Space Indigo #2B2D42 | Lavender Grey #8D99AE | Platinum #EDF2F4 | Strawberry Red #EF233C | Flag Red #D90429
Todos os SVGs têm superfícies opacas próprias -> funcionam no tema claro e escuro do GitHub.
"""
import random, textwrap, html

IND, LAV, PLA, STR, FLG = "#2B2D42", "#8D99AE", "#EDF2F4", "#EF233C", "#D90429"
FONT = "'Segoe UI', 'Segoe UI Variable', Tahoma, 'Helvetica Neue', Arial, sans-serif"
HAND = "'Segoe Print', 'Comic Sans MS', 'Segoe UI', cursive"
esc = lambda s: html.escape(s, quote=False)

# ---------- defs compartilhados ----------
def defs(uid):
    return f'''<defs>
  <!-- papel: textura de ruído + sombra -->
  <filter id="paper{uid}" x="-6%" y="-10%" width="112%" height="130%">
    <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="7" result="n"/>
    <feColorMatrix in="n" type="matrix" values=".33 .33 .33 0 0 .33 .33 .33 0 0 .33 .33 .33 0 0 0 0 0 0 1" result="g"/>
    <feComponentTransfer in="g" result="s"><feFuncR type="linear" slope=".14" intercept=".86"/><feFuncG type="linear" slope=".14" intercept=".86"/><feFuncB type="linear" slope=".14" intercept=".86"/></feComponentTransfer>
    <feBlend in="SourceGraphic" in2="s" mode="multiply" result="t"/>
    <feComposite in="t" in2="SourceAlpha" operator="in" result="p"/>
    <feGaussianBlur in="SourceAlpha" stdDeviation="3" result="b"/><feOffset in="b" dx="1" dy="3" result="o"/>
    <feFlood flood-color="{IND}" flood-opacity=".45"/><feComposite in2="o" operator="in" result="sh"/>
    <feMerge><feMergeNode in="sh"/><feMergeNode in="p"/></feMerge>
  </filter>
  <filter id="shadow{uid}" x="-5%" y="-10%" width="110%" height="130%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="5"/><feOffset dy="4" result="o"/>
    <feFlood flood-color="#000" flood-opacity=".35"/><feComposite in2="o" operator="in" result="sh"/>
    <feMerge><feMergeNode in="sh"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <!-- vidro Aero da barra de título -->
  <linearGradient id="glass{uid}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#9AA5B8"/><stop offset=".48" stop-color="{LAV}"/>
    <stop offset=".52" stop-color="#5E6680"/><stop offset="1" stop-color="{IND}"/>
  </linearGradient>
  <linearGradient id="body{uid}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{IND}"/><stop offset="1" stop-color="#1E1F2E"/>
  </linearGradient>
  <linearGradient id="red{uid}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#F7606F"/><stop offset=".5" stop-color="{STR}"/><stop offset=".51" stop-color="{FLG}"/><stop offset="1" stop-color="#B00322"/>
  </linearGradient>
  <linearGradient id="btn{uid}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#C9D1DC"/><stop offset=".5" stop-color="{LAV}"/><stop offset=".51" stop-color="#6F7A90"/><stop offset="1" stop-color="#4A5068"/>
  </linearGradient>
  <linearGradient id="shine{uid}" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="bubble{uid}" cx=".35" cy=".3" r=".7">
    <stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".35" stop-color="{PLA}" stop-opacity=".35"/>
    <stop offset=".85" stop-color="{LAV}" stop-opacity=".25"/><stop offset="1" stop-color="{PLA}" stop-opacity=".8"/>
  </radialGradient>
  <pattern id="dots{uid}" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{IND}" opacity=".18"/></pattern>
  <pattern id="lines{uid}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M0 23.5H24" stroke="{LAV}" stroke-width="1" opacity=".35"/></pattern>
</defs>'''

# ---------- papel rasgado ----------
def torn(x, y, w, h, sides="tb", amp=4, seed=1):
    """Polígono retangular com bordas rasgadas nos lados indicados (t,r,b,l)."""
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

def tape(cx, cy, w=70, h=20, rot=-8, color=STR, op=.78, seed=3):
    """Fita adesiva (washi tape) com pontas serrilhadas."""
    p = torn(-w/2, -h/2, w, h, "lr", amp=2.5, seed=seed)
    return (f'<g transform="translate({cx},{cy}) rotate({rot})"><path d="{p}" fill="{color}" opacity="{op}"/>'
            f'<path d="M{-w/2+3},{-h/2+4} H{w/2-3}" stroke="#fff" stroke-opacity=".35" stroke-width="2"/></g>')

def win_buttons(xr, y, uid, h=20):
    """Botões minimizar / maximizar / fechar no estilo Windows 7 (alinhados à direita em xr)."""
    cw, mw = 44, 27
    x_close = xr - cw; x_max = x_close - mw; x_min = x_max - mw
    g = f'''<g>
  <rect x="{x_min}" y="{y}" width="{mw}" height="{h}" rx="4" fill="url(#btn{uid})" stroke="{IND}" stroke-opacity=".6"/>
  <rect x="{x_min+9}" y="{y+13}" width="9" height="3" fill="{PLA}"/>
  <rect x="{x_max}" y="{y}" width="{mw}" height="{h}" rx="4" fill="url(#btn{uid})" stroke="{IND}" stroke-opacity=".6"/>
  <rect x="{x_max+8}" y="{y+5}" width="11" height="9" fill="none" stroke="{PLA}" stroke-width="2"/>
  <rect x="{x_close}" y="{y}" width="{cw}" height="{h}" rx="4" fill="url(#red{uid})" stroke="#7A0015" stroke-opacity=".7"/>
  <path d="M{x_close+17},{y+5} l10,10 M{x_close+27},{y+5} l-10,10" stroke="{PLA}" stroke-width="2.4" stroke-linecap="round"/>
</g>'''
    return g

def titlebar(x, y, w, title, uid, h=32, r=10, icon=True):
    """Barra de título Aero (vidro + reflexo animado)."""
    ic = (f'<circle cx="{x+20}" cy="{y+h/2}" r="8" fill="url(#red{uid})" stroke="{PLA}" stroke-width="1.5"/>'
          f'<circle cx="{x+17}" cy="{y+h/2-3}" r="2.5" fill="#fff" opacity=".7"/>') if icon else ""
    return f'''<g>
  <clipPath id="tb{uid}{x}{y}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>
  <rect x="{x}" y="{y}" width="{w}" height="{h+r}" rx="{r}" fill="url(#glass{uid})" clip-path="url(#tb{uid}{x}{y})"/>
  <rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h/2-2}" rx="{r-2}" fill="#fff" opacity=".18"/>
  <rect x="{x-160}" y="{y}" width="160" height="{h}" fill="url(#shine{uid})" clip-path="url(#tb{uid}{x}{y})" opacity=".8">
    <animate attributeName="x" values="{x-160};{x+w};{x+w}" keyTimes="0;.35;1" dur="7s" repeatCount="indefinite"/>
  </rect>
  {ic}
  <text x="{x+36 if icon else x+14}" y="{y+h/2+5}" font-family="{FONT}" font-size="14" font-weight="600" fill="{PLA}" stroke="{IND}" stroke-width="3" stroke-linejoin="round" paint-order="stroke">{esc(title)}</text>
  {win_buttons(x+w-8, y+6, uid)}
</g>'''

def svg(w, h, body, uid, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
            f'<title>{esc(label)}</title>{defs(uid)}{body}</svg>')

# ================= HERO =================
def hero():
    u = "h"; W, H = 900, 350
    b = []
    # base colagem: folha lavanda rasgada + pontilhado
    base = torn(10, 16, 880, 316, "tblr", amp=4, seed=11)
    b.append(f'<path d="{base}" fill="{LAV}" filter="url(#paper{u})"/>')
    b.append(f'<path d="{base}" fill="url(#dots{u})"/>')
    # recortes de papel ao fundo
    b.append(f'<path d="{torn(600, 24, 270, 120, "tblr", 5, 21)}" fill="{PLA}" opacity=".55" transform="rotate(4 735 84)"/>')
    b.append(f'<path d="{torn(24, 230, 220, 90, "tblr", 5, 22)}" fill="{IND}" opacity=".25" transform="rotate(-5 134 275)"/>')
    # bolhas Aero
    for (cx, cy, rr, d) in [(860, 300, 26, 0), (40, 60, 18, 1.2), (575, 28, 12, .6), (885, 170, 14, 2), (30, 205, 10, 1.6)]:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="url(#bubble{u})" stroke="#fff" stroke-opacity=".7">'
                 f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="5s" begin="{d}s" repeatCount="indefinite"/></circle>')
    # ---- janela Messenger ----
    x, y, w, h = 52, 40, 590, 236
    b.append(f'<g filter="url(#shadow{u})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="url(#body{u})" stroke="{PLA}" stroke-opacity=".55"/></g>')
    b.append(titlebar(x, y, w, "Lucas Ramalho — Messenger", u))
    # avatar com moldura brilhante
    ax, ay = x+26, y+56
    b.append(f'<rect x="{ax-4}" y="{ay-4}" width="128" height="128" rx="16" fill="url(#btn{u})" stroke="{PLA}" stroke-width="1.5"/>')
    b.append(f'<rect x="{ax+4}" y="{ay+4}" width="112" height="112" rx="10" fill="url(#red{u})"/>')
    b.append(f'<text x="{ax+60}" y="{ay+78}" text-anchor="middle" font-family="{FONT}" font-size="46" font-weight="700" fill="{PLA}">LR</text>')
    b.append(f'<rect x="{ax+6}" y="{ay+6}" width="108" height="48" rx="9" fill="#fff" opacity=".18"/>')
    # nome + status
    tx = x+176
    b.append(f'<text x="{tx}" y="{y+90}" font-family="{FONT}" font-size="30" font-weight="700" fill="{PLA}">Lucas Ramalho</text>')
    b.append(f'<circle cx="{tx+7}" cy="{y+113}" r="6" fill="{STR}" stroke="{PLA}" stroke-width="1.5"><animate attributeName="opacity" values="1;.45;1" dur="2s" repeatCount="indefinite"/></circle>')
    b.append(f'<text x="{tx+20}" y="{y+118}" font-family="{FONT}" font-size="14" fill="{LAV}">(Ocupado) transformando dados em informação</text>')
    # mensagem pessoal
    b.append(f'<rect x="{tx}" y="{y+132}" width="388" height="34" rx="6" fill="{PLA}" opacity=".1" stroke="{LAV}" stroke-opacity=".5"/>')
    b.append(f'<text x="{tx+12}" y="{y+154}" font-family="{FONT}" font-size="14" font-style="italic" fill="{PLA}">♪ Power BI • Power Platform • SQL • Python</text>')
    b.append(f'<text x="{tx}" y="{y+192}" font-family="{FONT}" font-size="13" fill="{LAV}">Assistente de Dados  |  Gestão da Informação</text>')
    # rodapé da janela
    b.append(f'<path d="M{x+1},{y+h-26} H{x+w-1}" stroke="{LAV}" stroke-opacity=".35"/>')
    b.append(f'<text x="{x+16}" y="{y+h-9}" font-family="{FONT}" font-size="11" fill="{LAV}">Contatos online (1)  ·  Recife, PE</text>')
    # ---- cartão polaroid com mini gráfico (colagem) ----
    pc = []
    pc.append(f'<path d="{torn(0, 0, 196, 214, "tblr", 3, 31)}" fill="{PLA}" filter="url(#paper{u})"/>')
    pc.append(f'<rect x="14" y="14" width="168" height="140" fill="{IND}"/>')
    pc.append(f'<rect x="14" y="14" width="168" height="140" fill="url(#lines{u})"/>')
    bars = [(34, 70), (64, 48), (94, 92), (124, 62), (154, 112)]
    for i, (bx, bh) in enumerate(bars):
        col = STR if i == 4 else LAV
        pc.append(f'<rect x="{bx}" y="{142-bh}" width="18" height="{bh}" rx="3" fill="{col}">'
                  f'<animate attributeName="height" values="0;{bh}" dur=".9s" begin="{i*.15}s" fill="freeze"/>'
                  f'<animate attributeName="y" values="142;{142-bh}" dur=".9s" begin="{i*.15}s" fill="freeze"/></rect>')
    pc.append(f'<polyline points="43,64 73,86 103,44 133,74 163,26" fill="none" stroke="{PLA}" stroke-width="2.5" stroke-linejoin="round"/>')
    pc.append(f'<circle cx="163" cy="26" r="4" fill="{PLA}"/>')
    pc.append(f'<text x="98" y="190" text-anchor="middle" font-family="{HAND}" font-size="20" fill="{IND}">insights ✦</text>')
    b.append(f'<g transform="translate(672 52) rotate(5 98 107)">{"".join(pc)}</g>')
    b.append(tape(770, 54, 84, 22, -6, LAV, .85, 41))
    # ---- faixa de saudação rasgada ----
    sg = (f'<path d="{torn(0, 0, 500, 54, "tblr", 3.5, 51)}" fill="{PLA}" filter="url(#paper{u})"/>'
          f'<text x="250" y="36" text-anchor="middle" font-family="{FONT}" font-size="25" font-weight="800" fill="{IND}">Olá! Bem-vindo ao meu <tspan fill="{FLG}">GitHub!</tspan></text>')
    b.append(f'<g transform="translate(330 268) rotate(-2.5 250 27)">{sg}</g>')
    b.append(tape(338, 282, 64, 20, -40, STR, .8, 61))
    b.append(tape(822, 288, 64, 20, 30, STR, .8, 62))
    b.append(tape(62, 44, 72, 20, -35, PLA, .7, 63))
    # brilhos
    for (sx, sy, s) in [(300, 300, 1), (300, 30, .8), (875, 92, .7)]:
        b.append(f'<path transform="translate({sx} {sy}) scale({s})" d="M0,-12 C2,-3 3,-2 12,0 C3,2 2,3 0,12 C-2,3 -3,2 -12,0 C-3,-2 -2,-3 0,-12Z" fill="{STR}">'
                 f'<animate attributeName="opacity" values="1;.3;1" dur="3s" repeatCount="indefinite"/></path>')
    return svg(W, H, "".join(b), u, "Lucas Ramalho — Assistente de Dados. Olá! Bem-vindo ao meu GitHub!")

# ================= SOBRE MIM (janela de conversa) =================
ABOUT = [
    ["Sou Lucas Ramalho, Bacharel em Gestão da Informação e atualmente **Assistente de Dados**.",
     "No dia a dia trabalho com análise e tratamento de dados, modelagem e visualização em Power BI, além de automações e integrações no ecossistema Microsoft Power Platform (Power Automate, Dataverse e Dynamics 365)."],
    ["Meu foco é transformar dados dispersos em informação confiável: extração e limpeza (SQL, Python, KNIME), consolidação de bases e construção de indicadores que apoiam a tomada de decisão."],
    ["Tenho hobbies que envolvem jogos, tecnologia e explorar o uso de IAs nos meus processos de trabalho.",
     "Aqui no meu perfil você encontrará diversos projetos que fiz para praticar e aprofundar minhas habilidades em dados."],
]
def rich(line):
    """Converte **negrito** em tspan."""
    out, parts = "", line.split("**")
    for i, p in enumerate(parts):
        out += f'<tspan font-weight="700" fill="{FLG}">{esc(p)}</tspan>' if i % 2 else esc(p)
    return out

def about():
    u = "a"; W = 900; x, w = 34, 832
    lines_y = []; y = 0
    body = []
    cy = 128  # início das mensagens (relativo ao canvas)
    for msg in ABOUT:
        body.append(f'<text x="{x+24}" y="{cy}" font-family="{FONT}" font-size="13" font-weight="700" fill="{IND}" fill-opacity=".7">Lucas diz:</text>')
        cy += 22
        for para in msg:
            for ln in textwrap.wrap(para, 108):
                body.append(f'<text x="{x+40}" y="{cy}" font-family="{FONT}" font-size="14.5" fill="{IND}">{rich(ln)}</text>')
                cy += 21
            cy += 4
        cy += 14
    H = cy + 96
    h = H - 58
    b = []
    # folha rasgada atrás + fitas
    b.append(f'<path d="{torn(14, 10, 872, H-24, "tblr", 4, 71)}" fill="{LAV}" filter="url(#paper{u})" transform="rotate(-.8 450 {H/2})"/>')
    b.append(f'<path d="{torn(14, 10, 872, H-24, "tblr", 4, 71)}" fill="url(#dots{u})" transform="rotate(-.8 450 {H/2})"/>')
    # janela
    b.append(f'<g filter="url(#shadow{u})"><rect x="{x}" y="28" width="{w}" height="{h}" rx="10" fill="{PLA}" stroke="{IND}" stroke-opacity=".5"/></g>')
    b.append(f'<rect x="{x}" y="28" width="{w}" height="{h}" rx="10" fill="url(#lines{u})"/>')
    b.append(titlebar(x, 28, w, "Conversa — Sobre mim", u))
    # cabeçalho "Para:"
    b.append(f'<rect x="{x+1}" y="60" width="{w-2}" height="34" fill="{LAV}" opacity=".25"/>')
    b.append(f'<text x="{x+24}" y="82" font-family="{FONT}" font-size="13" fill="{IND}"><tspan font-weight="700">Para:</tspan> Visitante &lt;voce@github.com&gt;   <tspan fill="{FLG}">● </tspan>Lucas está digitando…</text>')
    b += body
    # caixa de digitação + botão Enviar
    iy = H - 82
    b.append(f'<rect x="{x+20}" y="{iy}" width="{w-150}" height="36" rx="6" fill="#fff" stroke="{LAV}"/>')
    b.append(f'<text x="{x+34}" y="{iy+23}" font-family="{FONT}" font-size="13" fill="{LAV}">Digite sua mensagem…</text>')
    
    b.append(f'<rect x="{x+30}" y="{iy+10}" width="1.5" height="16" fill="{IND}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>')
    b.append(f'<rect x="{x+w-118}" y="{iy}" width="98" height="36" rx="6" fill="url(#red{u})" stroke="#7A0015" stroke-opacity=".6"/>')
    b.append(f'<rect x="{x+w-116}" y="{iy+2}" width="94" height="15" rx="5" fill="#fff" opacity=".22"/>')
    b.append(f'<text x="{x+w-69}" y="{iy+23}" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="{PLA}">Enviar</text>')
    # fitas
    b.append(tape(60, 30, 80, 22, -30, STR, .8, 81))
    b.append(tape(842, H-26, 80, 22, -30, STR, .8, 82))
    flat = " ".join(p.replace("**", "") for m in ABOUT for p in m)
    return svg(W, H, "".join(b), u, "Sobre mim: " + flat)

# ================= BARRA DE TÍTULO DE SEÇÃO (topo de janela Explorer) =================
def section_top(title, path, fname, seed):
    u = "s" + fname[:3]; W, H = 900, 92
    b = []
    b.append(f'<path d="{torn(6, 4, 888, 84, "tlr", 3.5, seed)}" fill="{LAV}" filter="url(#paper{u})"/>')
    b.append(titlebar(20, 14, 860, title, u))
    # barra de endereço estilo Windows Explorer
    b.append(f'<rect x="20" y="46" width="860" height="38" fill="{IND}"/>')
    b.append(f'<circle cx="40" cy="65" r="10" fill="url(#btn{u})" stroke="{PLA}" stroke-opacity=".6"/><path d="M43,60 l-5,5 l5,5" fill="none" stroke="{PLA}" stroke-width="2"/>')
    b.append(f'<circle cx="64" cy="65" r="10" fill="url(#btn{u})" stroke="{PLA}" stroke-opacity=".6"/><path d="M61,60 l5,5 l-5,5" fill="none" stroke="{PLA}" stroke-width="2"/>')
    b.append(f'<rect x="84" y="53" width="620" height="24" rx="4" fill="{PLA}" stroke="{LAV}"/>')
    b.append(f'<text x="96" y="70" font-family="{FONT}" font-size="13" fill="{IND}">{esc(path)}</text>')
    b.append(f'<rect x="714" y="53" width="156" height="24" rx="4" fill="{PLA}" opacity=".9" stroke="{LAV}"/>')
    b.append(f'<text x="726" y="70" font-family="{FONT}" font-size="12" font-style="italic" fill="{LAV}">Pesquisar…</text>')
    b.append(f'<circle cx="853" cy="64" r="5" fill="none" stroke="{IND}" stroke-width="1.6"/><path d="M857,68 l4,4" stroke="{IND}" stroke-width="1.8"/>')
    b.append(tape(860, 12, 70, 20, 28, STR, .8, seed+5))
    return svg(W, H, "".join(b), u, title)

def section_bottom(status, fname, seed):
    u = "b" + fname[:3]; W, H = 900, 50
    b = []
    b.append(f'<path d="{torn(6, 2, 888, 44, "blr", 3.5, seed)}" fill="{LAV}" filter="url(#paper{u})"/>')
    b.append(f'<rect x="20" y="6" width="860" height="28" rx="0" fill="{IND}"/>')
    b.append(f'<path d="M20,6 H880 V26 Q880,34 872,34 H28 Q20,34 20,26 Z" fill="{IND}"/>')
    b.append(f'<text x="34" y="25" font-family="{FONT}" font-size="12" fill="{PLA}">{esc(status)}</text>')
    b.append(f'<g transform="translate(830 12)"><rect width="16" height="16" rx="3" fill="url(#red{u})"/><rect x="2" y="2" width="12" height="6" rx="2" fill="#fff" opacity=".3"/></g>')
    b.append(tape(42, 42, 66, 18, -12, PLA, .75, seed+3))
    return svg(W, H, "".join(b), u, status)

# ================= ETIQUETAS (recortes) =================
def sticker(text, bg, fg, rot, seed, fname):
    u = "k" + fname[:4]; W, H = 340, 46
    g = (f'<path d="{torn(10, 8, 300, 30, "tblr", 2.5, seed)}" fill="{bg}" filter="url(#paper{u})"/>'
         f'<text x="26" y="29" font-family="{FONT}" font-size="14" font-weight="800" letter-spacing="1.5" fill="{fg}">{esc(text)}</text>')
    return svg(W, H, f'<g transform="rotate({rot} 160 23)">{g}</g>' + tape(18, 14, 38, 14, -40, STR if bg != STR else PLA, .8, seed+1), u, text)

# ================= DIVISOR =================
def divider():
    u = "d"; W, H = 900, 40
    b = [f'<path d="{torn(0, 10, 900, 18, "tb", 4, 91)}" fill="{LAV}" filter="url(#paper{u})"/>',
         f'<path d="{torn(120, 20, 660, 8, "tb", 2.5, 92)}" fill="{STR}"/>',
         f'<path d="{torn(0, 10, 900, 18, "tb", 4, 91)}" fill="url(#dots{u})"/>']
    for cx in (60, 450, 840):
        b.append(f'<circle cx="{cx}" cy="19" r="7" fill="url(#bubble{u})" stroke="#fff" stroke-opacity=".8"/>')
    return svg(W, H, "".join(b), u, "divisor")

# ================= RODAPÉ (barra de tarefas) =================
def footer():
    u = "f"; W, H = 900, 110
    b = []
    b.append(f'<path d="{torn(0, 6, 900, 50, "t", 6, 101)}" fill="{LAV}" filter="url(#paper{u})"/>')
    b.append(f'<path d="{torn(0, 6, 900, 50, "t", 6, 101)}" fill="url(#dots{u})"/>')
    b.append(f'<text x="450" y="38" text-anchor="middle" font-family="{HAND}" font-size="18" fill="{IND}">Obrigado pela visita! ✦</text>')
    # barra de tarefas Aero
    b.append(f'<rect x="0" y="54" width="900" height="50" rx="8" fill="url(#glass{u})"/>')
    b.append(f'<rect x="2" y="56" width="896" height="20" rx="7" fill="#fff" opacity=".15"/>')
    # orbe "Iniciar"
    b.append(f'<circle cx="34" cy="79" r="20" fill="url(#red{u})" stroke="{PLA}" stroke-width="1.5"/>')
    b.append(f'<ellipse cx="34" cy="70" rx="13" ry="8" fill="#fff" opacity=".35"/>')
    b.append(f'<path transform="translate(34 80) scale(.75)" d="M0,-12 C2,-3 3,-2 12,0 C3,2 2,3 0,12 C-2,3 -3,2 -12,0 C-3,-2 -2,-3 0,-12Z" fill="{PLA}"/>')
    # botões fixados
    icons = [
        f'<rect x="-8" y="0" width="4" height="8" fill="{PLA}"/><rect x="-2" y="-6" width="4" height="14" fill="{PLA}"/><rect x="4" y="-3" width="4" height="11" fill="{STR}"/>',
        f'<rect x="-9" y="-7" width="18" height="12" rx="3" fill="{PLA}"/><path d="M-4,5 l-2,5 l6,-5z" fill="{PLA}"/><circle cx="-4" cy="-1" r="1.4" fill="{IND}"/><circle cx="0" cy="-1" r="1.4" fill="{IND}"/><circle cx="4" cy="-1" r="1.4" fill="{IND}"/>',
        f'<path d="M-10,-6 h7 l2,3 h11 v12 h-20z" fill="{PLA}"/><rect x="-10" y="-1" width="20" height="10" fill="{LAV}"/>',
        f'<rect x="-9" y="-8" width="18" height="16" rx="2" fill="none" stroke="{PLA}" stroke-width="2"/><path d="M-5,-2 l4,3 l-4,3" stroke="{PLA}" stroke-width="2" fill="none"/>',
    ]
    for i, ic in enumerate(icons):
        bx = 74 + i*56
        act = i == 1
        b.append(f'<rect x="{bx}" y="60" width="48" height="38" rx="5" fill="{"#fff" if act else IND}" opacity="{.22 if act else .45}" stroke="{PLA}" stroke-opacity=".4"/>')
        b.append(f'<g transform="translate({bx+24} 80)">{ic}</g>')
    # bandeja
    b.append(f'<path d="M716,62 V96" stroke="{PLA}" stroke-opacity=".3"/>')
    b.append(f'<text x="730" y="84" font-family="{FONT}" font-size="12" font-weight="600" fill="{PLA}">PT-BR</text>')
    b.append(f'<circle cx="790" cy="79" r="5" fill="{STR}"><animate attributeName="opacity" values="1;.4;1" dur="2s" repeatCount="indefinite"/></circle>')
    b.append(f'<text x="872" y="76" text-anchor="end" font-family="{FONT}" font-size="12" font-weight="600" fill="{PLA}">feito com</text>')
    b.append(f'<text x="872" y="92" text-anchor="end" font-family="{FONT}" font-size="12" fill="{PLA}">dados &amp; ♥</text>')
    return svg(W, H, "".join(b), u, "Obrigado pela visita!")

files = {
    "hero.svg": hero(),
    "about.svg": about(),
    "divider.svg": divider(),
    "footer.svg": footer(),
    "cert-top.svg": section_top("Certificações", "C:\\Lucas\\Certificações", "cert", 111),
    "cert-bottom.svg": section_bottom("1 item  •  Microsoft Learn", "cert", 121),
    "tools-top.svg": section_top("Ferramentas e Aplicativos que constantemente uso", "C:\\Lucas\\Ferramentas", "tools", 131),
    "tools-bottom.svg": section_bottom("22 itens  •  Microsoft • Dados • Produtividade", "tools", 141),
    "label-microsoft.svg": sticker("MICROSOFT & POWER PLATFORM", IND, PLA, -1.5, 151, "lmic"),
    "label-dados.svg": sticker("DADOS & BANCOS DE DADOS", STR, PLA, 1.2, 161, "ldad"),
    "label-produtividade.svg": sticker("PRODUTIVIDADE & CRIAÇÃO", PLA, IND, -1, 171, "lpro"),
}
for n, c in files.items():
    c = c.replace("&amp;", "&").replace("&", "&amp;").replace("&amp;lt;", "&lt;").replace("&amp;gt;", "&gt;")
    open(f"assets/{n}", "w", encoding="utf-8").write(c)
print("ok", list(files))
