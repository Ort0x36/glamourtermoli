"""Simbolo del Glamour ridisegnato in vettoriale dal reel del logo (23/10/2026):
ottagono spezzato in 8 schegge bianche + 4 triangolini interni + 4 schegge diagonali, foglia oro in diagonale."""
import math
CX, CY, R = 46, 54, 37
def T(x, y, k=0, m=1):
    """punto in coordinate unitarie (centro 0,0, raggio 1), specchiato (m=-1) e ruotato di k*90 gradi"""
    x *= m
    for _ in range(k): x, y = -y, x
    return f"{round(CX + x * R, 1)} {round(CY + y * R, 1)}"
def tri(pts, k, m, i):
    a, b, c = (T(*p, k, m) for p in pts)
    return f'<path class="sc" style="--i:{i}" d="M{a}L{b}L{c}Z"/>'
SCH = [(-0.72, -0.72), (-0.05, -0.99), (-0.05, -0.84)]       # scheggia sul lato
PIC = [(-0.22, -0.68), (0.22, -0.68), (0, -0.58)]                    # triangolino sotto il vertice
DIA = [(-0.38, -0.66), (-0.80, -0.27), (-0.54, -0.38)]               # scheggia diagonale interna
def schegge():
    o = []; i = 0
    for k in range(4):
        o.append(tri(SCH, k, 1, i)); i += 1
        o.append(tri(SCH, k, -1, i)); i += 1
        o.append(tri(PIC, k, 1, i)); i += 1
        o.append(tri(DIA, k, 1, i)); i += 1
    return "".join(o)
FOGLIA = '<path class="fo" d="M47 54C49 39 66 22 85 16C83 33 66 50 47 54Z"/>'
def simbolo(extra='', bianco="#fff", uid="g"):
    return (f'<svg viewBox="0 0 100 100" {extra}><defs><linearGradient id="{uid}O" x1="0" y1="1" x2="1" y2="0">'
            f'<stop offset="0" stop-color="#a88a5a"/><stop offset=".6" stop-color="#c9ae7c"/><stop offset="1" stop-color="#e8d6a8"/></linearGradient></defs>'
            f'<g style="fill:{bianco}">{schegge()}</g><g style="fill:url(#{uid}O)">{FOGLIA}</g></svg>')
if __name__ == "__main__":
    S = "/tmp/claude-1000/-home-ortiz-projetos-sentiero/c4d0defb-0e37-4021-9cef-28b8e85d4f26/scratchpad/"
    open(S + "sim.html", "w").write('<body style="margin:0;background:#000;display:flex;gap:20px"><div style="width:440px;height:440px">' + simbolo('width="440" height="440"') +
        '</div><img src="symz.png" style="width:440px;height:440px"></body>')
