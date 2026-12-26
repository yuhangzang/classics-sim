"""Compact vector diagram for Section 4:
Why M + N - 2C = Delta * ||p - q||^2 vanishes to second order at c = (0:0:1).
"""

from __future__ import annotations

LABELS = {
    "zh": {
        "aria": "向量几何解释：在顶点 c 处 p 与 q 重合于 -h3；离开 c 一小步后，p 与 q 各自偏出一阶小量，差向量 p-q 为一阶小量，其长度平方 Q 必从二阶开始",
        "a_title": "(a) 在 c=(0:0:1) 附近：p 与 q 从同一点出发",
        "b_title": "(b) 为什么 M + N − 2C 自动从二阶开始",
        "origin": "原点 0",
        "base": '在 <tspan font-style="italic">c</tspan> 处：<tspan font-style="italic">p</tspan> = <tspan font-style="italic">q</tspan> = −<tspan font-style="italic">h</tspan><tspan dy="2" font-size="10">3</tspan>',
        "step_p": '+ <tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">1</tspan><tspan dy="-2" font-style="italic">h</tspan><tspan dy="2" font-size="9">1</tspan>',
        "step_q": '+ <tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">2</tspan><tspan dy="-2" font-style="italic">h</tspan><tspan dy="2" font-size="9">2</tspan>',
        "diff": '差向量 <tspan font-style="italic">p</tspan> − <tspan font-style="italic">q</tspan> = <tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">1</tspan><tspan dy="-2" font-style="italic">h</tspan><tspan dy="2" font-size="9">1</tspan><tspan dy="-2"> − </tspan><tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">2</tspan><tspan dy="-2" font-style="italic">h</tspan><tspan dy="2" font-size="9">2</tspan>',
        "diff_order": "（一阶小量）",
        "b1": '<tspan font-style="italic">N</tspan> = Δ‖<tspan font-style="italic">p</tspan>‖<tspan dy="-4" font-size="10">2</tspan><tspan dy="4">， </tspan><tspan font-style="italic">M</tspan> = Δ‖<tspan font-style="italic">q</tspan>‖<tspan dy="-4" font-size="10">2</tspan><tspan dy="4">， </tspan><tspan font-style="italic">C</tspan> = Δ⟨<tspan font-style="italic">p, q</tspan>⟩',
        "b2": '<tspan font-style="italic">Q</tspan> = <tspan font-style="italic">M</tspan> + <tspan font-style="italic">N</tspan> − 2<tspan font-style="italic">C</tspan> = Δ‖<tspan font-style="italic">p</tspan> − <tspan font-style="italic">q</tspan>‖<tspan dy="-4" font-size="10">2</tspan>',
        "b3": "一阶小量的平方 ⇒ 从二阶项开始",
        "b4": "不含 u₃，恒有 Q(c) = 0 且一次项为零",
    },
    "en": {
        "aria": "Vector geometry of tangency: at c=(0:0:1) both p and q equal -h3; stepping away produces a first-order difference p-q whose squared norm Q starts at second order",
        "a_title": "(a) Near c=(0:0:1): p and q start at −h₃",
        "b_title": "(b) Why M + N − 2C starts at order two",
        "origin": "origin 0",
        "base": 'at <tspan font-style="italic">c</tspan>: <tspan font-style="italic">p</tspan> = <tspan font-style="italic">q</tspan> = −<tspan font-style="italic">h</tspan><tspan dy="2" font-size="10">3</tspan>',
        "step_p": '+ <tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">1</tspan><tspan dy="-2" font-style="italic">h</tspan><tspan dy="2" font-size="9">1</tspan>',
        "step_q": '+ <tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">2</tspan><tspan dy="-2" font-style="italic">h</tspan><tspan dy="2" font-size="9">2</tspan>',
        "diff": '<tspan font-style="italic">p</tspan> − <tspan font-style="italic">q</tspan> = <tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">1</tspan><tspan dy="-2" font-style="italic">h</tspan><tspan dy="2" font-size="9">1</tspan><tspan dy="-2"> − </tspan><tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">2</tspan><tspan dy="-2" font-style="italic">h</tspan><tspan dy="2" font-size="9">2</tspan>',
        "diff_order": "(1st order)",
        "b1": '<tspan font-style="italic">N</tspan> = Δ‖<tspan font-style="italic">p</tspan>‖<tspan dy="-4" font-size="10">2</tspan><tspan dy="4">, </tspan><tspan font-style="italic">M</tspan> = Δ‖<tspan font-style="italic">q</tspan>‖<tspan dy="-4" font-size="10">2</tspan><tspan dy="4">, </tspan><tspan font-style="italic">C</tspan> = Δ⟨<tspan font-style="italic">p, q</tspan>⟩',
        "b2": '<tspan font-style="italic">Q</tspan> = <tspan font-style="italic">M</tspan> + <tspan font-style="italic">N</tspan> − 2<tspan font-style="italic">C</tspan> = Δ‖<tspan font-style="italic">p</tspan> − <tspan font-style="italic">q</tspan>‖<tspan dy="-4" font-size="10">2</tspan>',
        "b3": "Square of a first-order vector ⇒ order 2",
        "b4": "Independent of u₃: vanishes to order 2 at c",
    },
}


def render(lang: str = "zh") -> str:
    if lang not in LABELS:
        raise ValueError(f"unsupported lang: {lang!r}")
    t = LABELS[lang]

    w, h = 740, 272
    halo = 'paint-order="stroke" stroke="#fffdf4" stroke-width="3.2"'

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{t["aria"]}" '
        'font-family="Georgia,Songti SC,STSong,Noto Serif CJK SC,serif" '
        'stroke-linejoin="round" stroke-linecap="round">',
        "<defs>",
        '  <marker id="arr-ink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
        'orient="auto-start-reverse"><path d="M1 1.5 L8.5 5 L1 8.5 z" fill="#302e28"/></marker>',
        '  <marker id="arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" '
        'orient="auto-start-reverse"><path d="M1 1.5 L8.5 5 L1 8.5 z" fill="#a63426"/></marker>',
        '  <marker id="arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" '
        'orient="auto-start-reverse"><path d="M1 1.5 L8.5 5 L1 8.5 z" fill="#2d5a6b"/></marker>',
        '  <marker id="arr-muted" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" '
        'orient="auto-start-reverse"><path d="M1 1.5 L8.5 5 L1 8.5 z" fill="#8b6f5c"/></marker>',
        "</defs>",
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fbf8ef"/>',
        f'<text x="196" y="24" font-size="14.5" fill="#302e28" font-weight="600" text-anchor="middle">{t["a_title"]}</text>',
        f'<text x="556" y="24" font-size="14.5" fill="#302e28" font-weight="600" text-anchor="middle">{t["b_title"]}</text>',
        '<rect x="20" y="38" width="352" height="218" rx="4" fill="#fffdf4" stroke="#cfc5b0" stroke-width="1.3"/>',
        '<rect x="392" y="38" width="328" height="218" rx="4" fill="#fffdf4" stroke="#cfc5b0" stroke-width="1.3"/>',
    ]

    # === PANEL (a): VECTOR TRIANGLE ===
    o = (64.0, 212.0)
    h3 = (212.0, 146.0)
    vp = (268.0, 86.0)   # -h3 + u1 h1
    vq = (314.0, 180.0)  # -h3 + u2 h2

    # Soft shaded small triangle between -h3, p, q
    lines.append(f'<polygon points="{h3[0]},{h3[1]} {vp[0]},{vp[1]} {vq[0]},{vq[1]}" fill="#e3cf9b" fill-opacity="0.28" stroke="none"/>')

    # Base vector -h3 (dashed muted)
    lines.append(f'<line x1="{o[0]}" y1="{o[1]}" x2="{h3[0]-4}" y2="{h3[1]+2}" stroke="#8b6f5c" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#arr-muted)"/>')
    # Vector p (crimson) and q (teal) from origin
    lines.append(f'<line x1="{o[0]}" y1="{o[1]}" x2="{vp[0]-5}" y2="{vp[1]+3}" stroke="#a63426" stroke-width="2.1" marker-end="url(#arr-red)"/>')
    lines.append(f'<line x1="{o[0]}" y1="{o[1]}" x2="{vq[0]-5}" y2="{vq[1]-1}" stroke="#2d5a6b" stroke-width="2.1" marker-end="url(#arr-teal)"/>')

    # Small perturbation steps from -h3 to p and -h3 to q
    lines.append(f'<line x1="{h3[0]}" y1="{h3[1]}" x2="{vp[0]-3}" y2="{vp[1]+4}" stroke="#a63426" stroke-width="1.3" stroke-dasharray="3,2.5"/>')
    lines.append(f'<line x1="{h3[0]}" y1="{h3[1]}" x2="{vq[0]-4}" y2="{vq[1]-2}" stroke="#2d5a6b" stroke-width="1.3" stroke-dasharray="3,2.5"/>')

    # Difference vector q -> p (thick dark ink arrow = p - q!)
    lines.append(f'<line x1="{vq[0]}" y1="{vq[1]}" x2="{vp[0]+3}" y2="{vp[1]+7}" stroke="#302e28" stroke-width="2.4" marker-end="url(#arr-ink)"/>')

    # Origin & tip dots
    lines.append(f'<circle cx="{o[0]}" cy="{o[1]}" r="4.2" fill="#302e28"/>')
    lines.append(f'<circle cx="{h3[0]}" cy="{h3[1]}" r="4.0" fill="#8b6f5c" stroke="#fffdf4" stroke-width="1.2"/>')

    # Labels in panel (a)
    lines.append(f'<text x="{o[0]}" y="{o[1]+20}" font-size="12.5" fill="#544b42" text-anchor="middle">{t["origin"]}</text>')
    lines.append(f'<text x="150" y="136" font-size="13.5" fill="#a63426" font-style="italic" font-weight="600" text-anchor="middle" {halo}>p</text>')
    lines.append(f'<text x="184" y="212" font-size="13.5" fill="#2d5a6b" font-style="italic" font-weight="600" text-anchor="middle" {halo}>q</text>')
    lines.append(f'<text x="176" y="182" font-size="12" fill="#7a6352" text-anchor="middle" {halo}>{t["base"]}</text>')
    lines.append(f'<text x="224" y="106" font-size="11.5" fill="#a63426" text-anchor="middle" {halo}>{t["step_p"]}</text>')
    lines.append(f'<text x="268" y="176" font-size="11.5" fill="#2d5a6b" text-anchor="middle" {halo}>{t["step_q"]}</text>')
    lines.append(f'<text x="278" y="64" font-size="12.5" fill="#302e28" font-weight="600" text-anchor="middle" {halo}>{t["diff"]}</text>')
    lines.append(f'<text x="328" y="132" font-size="12" fill="#302e28" text-anchor="middle" {halo}>{t["diff_order"]}</text>')

    # === PANEL (b): ALGEBRAIC SUMMARY CARD ===
    # Three crisp stacked pill cards showing the 3-line punchline
    lines.append('<rect x="414" y="58" width="284" height="44" rx="5" fill="#fbf8ef" stroke="#dfd5bf" stroke-width="1.2"/>')
    lines.append(f'<text x="556" y="85" font-size="14" fill="#302e28" text-anchor="middle">{t["b1"]}</text>')

    # Down arrow 1
    lines.append('<line x1="556" y1="104" x2="556" y2="122" stroke="#8b6f5c" stroke-width="1.5" marker-end="url(#arr-muted)"/>')

    lines.append('<rect x="414" y="126" width="284" height="44" rx="5" fill="#f9ece6" stroke="#a63426" stroke-width="1.5"/>')
    lines.append(f'<text x="556" y="153" font-size="14.5" fill="#a63426" font-weight="600" text-anchor="middle">{t["b2"]}</text>')

    # Down arrow 2
    lines.append('<line x1="556" y1="172" x2="556" y2="190" stroke="#a63426" stroke-width="1.5" marker-end="url(#arr-red)"/>')

    lines.append(f'<text x="556" y="212" font-size="13.5" fill="#302e28" font-weight="600" text-anchor="middle">{t["b3"]}</text>')
    lines.append(f'<text x="556" y="236" font-size="12.5" fill="#544b42" text-anchor="middle">{t["b4"]}</text>')

    lines.append("</svg>\n")
    return "\n".join(lines)
