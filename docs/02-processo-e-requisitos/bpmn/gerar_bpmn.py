"""Desenha o processo de fiscalização da OS/OFB em BPMN 2.0 (SVG).

Gera três figuras: a parte 1 como era na v1.0.0 (as-is), a parte 1 na Release 2.0
(to-be) e a parte 2, que é igual nas duas versões. O que mudou na 2.0 sai em rosa.

Uso, na raiz do repositório:
    python3 docs/02-processo-e-requisitos/bpmn/gerar_bpmn.py docs/02-processo-e-requisitos/bpmn
"""
import sys, pathlib, html

W, LANE_X, POOL_W, HEAD_W = 1664, 0, 40, 150
LANES = ["Gestor do\ncontrato", "Contratada", "Fiscal técnico\nou requisitante", "Fiscal\nadministrativo"]
LH = 165
H = LH * len(LANES)
FLOW_X = POOL_W + HEAD_W
TW, TH = 158, 84
INK, BODY, NEW, NEW_FILL = "#1B1626", "#4B4459", "#BE185D", "#FDE7F3"
FONT = "Arial, Helvetica, sans-serif"

def cy(lane):
    return lane * LH + LH / 2

class D:
    def __init__(self, titulo):
        self.el, self.titulo = [], titulo
    def add(self, s):
        self.el.append(s)
    def text(self, x, y, s, size=20, anchor="middle", weight="normal", color=INK, italic=False):
        linhas = s.split("\n")
        y0 = y - (len(linhas) - 1) * size * 0.6
        for i, l in enumerate(linhas):
            st = ' font-style="italic"' if italic else ""
            self.add(f'<text x="{x:.1f}" y="{y0 + i * size * 1.2:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}" dominant-baseline="central"{st}>{html.escape(l)}</text>')
    def task(self, x, lane, label, novo=False):
        y = cy(lane)
        f, s = (NEW_FILL, NEW) if novo else ("#FFFFFF", INK)
        self.add(f'<rect x="{x - TW/2:.1f}" y="{y - TH/2:.1f}" width="{TW}" height="{TH}" rx="12" fill="{f}" stroke="{s}" stroke-width="2.5"/>')
        self.text(x, y, label, 20)
    def gateway(self, x, lane, pergunta, novo=False, dy_label=-56):
        y = cy(lane); r = 32
        f, s = (NEW_FILL, NEW) if novo else ("#FFFFFF", INK)
        self.add(f'<polygon points="{x},{y-r} {x+r},{y} {x},{y+r} {x-r},{y}" fill="{f}" stroke="{s}" stroke-width="2.5"/>')
        k = 11
        self.add(f'<path d="M{x-k},{y-k} L{x+k},{y+k} M{x+k},{y-k} L{x-k},{y+k}" stroke="{s}" stroke-width="4" stroke-linecap="round"/>')
        self.text(x, y + dy_label, pergunta, 18, weight="bold", color=s)
    def start(self, x, lane, label=None):
        y = cy(lane)
        self.add(f'<circle cx="{x}" cy="{y}" r="20" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>')
        if label: self.text(x, y + 44, label, 16, color=BODY)
    def end(self, x, lane, label=None, novo=False):
        y = cy(lane); s = NEW if novo else INK
        f = NEW_FILL if novo else "#FFFFFF"
        self.add(f'<circle cx="{x}" cy="{y}" r="20" fill="{f}" stroke="{s}" stroke-width="6"/>')
        if label: self.text(x, y + 46, label, 16, color=s)
    def link(self, x, lane, letra, lancar, label=None):
        y = cy(lane)
        self.add(f'<circle cx="{x}" cy="{y}" r="21" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
        self.add(f'<circle cx="{x}" cy="{y}" r="16" fill="none" stroke="{INK}" stroke-width="2"/>')
        f = INK if lancar else "#FFFFFF"
        self.add(f'<path d="M{x-8},{y-4} L{x+1},{y-4} L{x+1},{y-9} L{x+9},{y} L{x+1},{y+9} L{x+1},{y+4} L{x-8},{y+4} Z" fill="{f}" stroke="{INK}" stroke-width="1.5"/>')
        self.text(x, y - 36, letra, 18, weight="bold")
        if label: self.text(x, y + 46, label, 16, color=BODY)
    def timer(self, x, y):
        self.add(f'<circle cx="{x}" cy="{y}" r="19" fill="#FFFFFF" stroke="{NEW}" stroke-width="2.5" stroke-dasharray="6 4"/>')
        self.add(f'<circle cx="{x}" cy="{y}" r="14" fill="#FFFFFF" stroke="{NEW}" stroke-width="2" stroke-dasharray="5 3"/>')
        self.add(f'<circle cx="{x}" cy="{y}" r="9" fill="#FFFFFF" stroke="{NEW}" stroke-width="1.8"/>')
        self.add(f'<path d="M{x},{y-6} L{x},{y} L{x+5},{y+3}" stroke="{NEW}" stroke-width="1.8" fill="none" stroke-linecap="round"/>')
    def flow(self, pts, novo=False, label=None, lx=None, ly=None, anchor="start"):
        c = NEW if novo else BODY
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        mk = "seta-nova" if novo else "seta"
        self.add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.5" stroke-linejoin="round" marker-end="url(#{mk})"/>')
        if label: self.text(lx, ly, label, 17, anchor=anchor, weight="bold", color=c)
    def note(self, x, y, w, h, texto, alvo):
        self.add(f'<path d="M{x+18},{y} L{x},{y} L{x},{y+h} L{x+18},{y+h}" fill="none" stroke="{BODY}" stroke-width="2"/>')
        self.text(x + 12, y + h / 2, texto, 16, anchor="start", color=BODY, italic=True)
        ax, ay = alvo
        self.add(f'<path d="M{x+w},{y+h/2} L{ax},{ay}" stroke="{BODY}" stroke-width="2" stroke-dasharray="3 5" fill="none"/>')
    def svg(self):
        lanes = []
        lanes.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>')
        lanes.append(f'<rect x="0" y="0" width="{POOL_W}" height="{H}" fill="#DCD3E3" stroke="{INK}" stroke-width="2.5"/>')
        lanes.append(f'<text transform="translate({POOL_W/2},{H/2}) rotate(-90)" font-family="{FONT}" font-size="18" font-weight="bold" fill="{INK}" text-anchor="middle" dominant-baseline="central">{html.escape(self.titulo)}</text>')
        for i, nome in enumerate(LANES):
            y = i * LH
            lanes.append(f'<rect x="{POOL_W}" y="{y}" width="{HEAD_W}" height="{LH}" fill="#EEE9F3" stroke="{INK}" stroke-width="1.5"/>')
            if i:
                lanes.append(f'<line x1="{POOL_W}" y1="{y}" x2="{W}" y2="{y}" stroke="{INK}" stroke-width="1.5"/>')
        cab = D(""); [cab.text(POOL_W + HEAD_W / 2, cy(i), n, 18, weight="bold") for i, n in enumerate(LANES)]
        defs = (f'<defs><marker id="seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="{BODY}"/></marker>'
                f'<marker id="seta-nova" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="{NEW}"/></marker></defs>')
        corpo = "\n".join(lanes + cab.el + self.el)
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}\n{corpo}\n</svg>\n'

G, C, F, A = 0, 1, 2, 3
hw, hh = TW / 2, TH / 2

def parte1(nova):
    d = D("Fiscalização da OS/OFB · parte 1 de 2")
    if nova:
        d.start(222, G, "Início")
        d.flow([(242, cy(G)), (330 - hw, cy(G))])
        d.task(330, G, "Preparar\nOS/OFB", novo=True)
        d.flow([(330 + hw, cy(G)), (474 - 32, cy(G))], novo=True)
        d.gateway(474, G, "Cabe no saldo e\nna vigência?", novo=True, dy_label=-54)
        d.flow([(506, cy(G)), (640 - hw, cy(G))], novo=True, label="sim", lx=514, ly=cy(G) - 14)
        d.flow([(474, cy(G) + 32), (474, 152), (330, 152), (330, cy(G) + hh)], novo=True,
               label="não: ajustar", lx=466, ly=cy(G) + 57, anchor="end")
    else:
        d.start(345, G, "Início")
        d.flow([(365, cy(G)), (640 - hw, cy(G))])
    d.task(640, G, "Emitir\nOS/OFB")
    d.flow([(640, cy(G) + hh), (640, cy(C) - hh)])
    d.task(640, C, "Entregar\nobjeto")
    d.flow([(640, cy(C) + hh), (640, cy(F) - hh)])
    d.task(640, F, "Receber\nprovisório")
    d.note(415, cy(F) - 26, 112, 52, "Só o fiscal\ntécnico.", (640 - hw, cy(F)))
    if nova:
        tx, ty = 700, cy(C) - hh
        d.flow([(tx, ty - 19), (tx, 146), (870, 146), (870, cy(G) + hh)], novo=True)
        d.timer(tx, ty)
        d.text(tx + 26, ty - 4, "Prazo\nvencido", 16, anchor="start", weight="bold", color=NEW)
        d.task(870, G, "Cobrar a\ncontratada", novo=True)
        d.flow([(870 + hw, cy(G)), (1010 - 20, cy(G))], novo=True)
        d.end(1010, G, "Ocorrência\nregistrada", novo=True)
    d.flow([(640 + hw, cy(F)), (830 - hw, cy(F))])
    d.task(830, F, "Avaliar\nqualidade")
    d.flow([(830 + hw, cy(F)), (1000 - 32, cy(F))])
    d.gateway(1000, F, "Conforme?", dy_label=52)
    d.flow([(1000, cy(F) - 32), (1000, cy(C) + hh)], label="não", lx=1008, ly=cy(F) - 52)
    d.task(1000, C, "Corrigir a\nentrega")
    d.flow([(1000 - hw, cy(C)), (760, cy(C)), (760, 345), (690, 345), (690, cy(F) - hh)])
    d.flow([(1032, cy(F)), (1150, cy(F)), (1150, cy(A) - hh)], label="sim", lx=1040, ly=cy(F) - 14)
    d.task(1150, A, "Avaliar\naderência")
    d.flow([(1150 + hw, cy(A)), (1320 - 32, cy(A))])
    d.gateway(1320, A, "Aderente?", dy_label=52)
    d.flow([(1320, cy(A) - 32), (1320, cy(C)), (1000 + hw, cy(C))], label="não", lx=1328, ly=cy(A) - 52)
    d.flow([(1352, cy(A)), (1450 - 21, cy(A))], label="sim", lx=1360, ly=cy(A) - 14)
    d.link(1450, A, "A", True, "segue na\nparte 2")
    return d

def parte2():
    d = D("Fiscalização da OS/OFB · parte 2 de 2")
    o = 70
    d.link(230 + o, F, "A", False, "vem da\nparte 1")
    d.flow([(251 + o, cy(F)), (400 + o - hw, cy(F))])
    d.task(400 + o, F, "Receber\ndefinitivo")
    d.flow([(400 + o + hw, cy(F)), (620 + o, cy(F)), (620 + o, cy(G) + hh)])
    d.task(620 + o, G, "Verificar\nglosa/sanção")
    d.note(375, cy(G) - 26, 200, 52, "Também pode ser feito\npelo fiscal administrativo.", (620 + o - hw, cy(G)))
    d.flow([(620 + o + hw, cy(G)), (860 + o - hw, cy(G))])
    d.task(860 + o, G, "Autorizar\nfaturamento")
    d.flow([(860 + o, cy(G) + hh), (860 + o, cy(C) - hh)])
    d.task(860 + o, C, "Registrar\nnota fiscal")
    d.flow([(860 + o, cy(C) + hh), (860 + o, cy(A) - hh)])
    d.task(860 + o, A, "Conferir\nregularidades")
    d.flow([(860 + o + hw, cy(A)), (1090 + o - 32, cy(A))])
    d.gateway(1090 + o, A, "Documentos\nem dia?", dy_label=-56)
    d.flow([(1090 + o, cy(A) + 32), (1090 + o, 642), (860 + o, 642), (860 + o, cy(A) + hh)],
           label="não: pendência documental", lx=1100 + o, ly=630)
    d.flow([(1122 + o, cy(A)), (1290 + o - hw, cy(A))], label="sim", lx=1130 + o, ly=cy(A) - 14)
    d.task(1290 + o, A, "Registrar\npagamento")
    d.flow([(1290 + o + hw, cy(A)), (1470 + o - 20, cy(A))])
    d.end(1470 + o, A, "Ordem paga")
    return d

out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
(out / "as-is-parte1.svg").write_text(parte1(False).svg(), encoding="utf-8")
(out / "to-be-parte1.svg").write_text(parte1(True).svg(), encoding="utf-8")
(out / "parte2.svg").write_text(parte2().svg(), encoding="utf-8")
print("Figuras geradas em", out)
