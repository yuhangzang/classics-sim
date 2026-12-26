"""Two-panel schematic for Section 2:
(a) Coordinate triangle abc and the 4-ray pencil from epipole x giving w(d);
(b) Reciprocal map Phi(u) showing why vertex c=(0:0:1) collapses to (0,0,0) (extraneous solution).
"""

from __future__ import annotations

LABELS = {
    "zh": {
        "aria": "双联图：(a) 第一张照片上的坐标三角形 abc 与核点 x 发出的四条射线交比；(b) 倒数变换把普通点映为核点，而把顶点 c=(0:0:1) 塌缩为无效零向量 (0,0,0)",
        "a_title": '(a) 照片 <tspan font-style="italic">I</tspan><tspan dy="2" font-size="10">1</tspan><tspan dy="-2">：坐标三角形 abc 与四射线交比</tspan>',
        "b_title": "(b) 倒数变换 Φ：为什么 c 是假解",
        "ep": '核点 <tspan font-style="italic">x</tspan>',
        "cross": '四射线交比 → <tspan font-style="italic">w</tspan>(<tspan font-style="italic">d</tspan>) 方向',
        "a_note": "照片 I₁, I₂ 对应四射线交比相等 ⇔ w(d) ∥ w′(d′)",
        "u_plane": '<tspan font-style="italic">u</tspan> 平面（倒数坐标）',
        "x_plane": '<tspan font-style="italic">x</tspan> 平面（原核点坐标）',
        "map_lbl": 'Φ(<tspan font-style="italic">u</tspan>) = (<tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">2</tspan><tspan dy="-2" font-style="italic">u</tspan><tspan dy="2" font-size="9">3</tspan><tspan dy="-2"> : </tspan><tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">3</tspan><tspan dy="-2" font-style="italic">u</tspan><tspan dy="2" font-size="9">1</tspan><tspan dy="-2"> : </tspan><tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">1</tspan><tspan dy="-2" font-style="italic">u</tspan><tspan dy="2" font-size="9">2</tspan><tspan dy="-2">)</tspan>',
        "u_gen": '一般点 <tspan font-style="italic">u</tspan>',
        "x_gen": '合法核点 <tspan font-style="italic">x</tspan>',
        "u_c": '顶点 <tspan font-style="italic">c</tspan>',
        "u_c_sub": "(0 : 0 : 1)",
        "x_bad": "(0, 0, 0)",
        "x_bad_sub": "无效点（假解）",
        "sigma_note": '且 Σ 把 <tspan font-style="italic">c</tspan> 映到 <tspan font-style="italic">c′</tspan>',
        "b_note": "坐标全非零时 Φ 可逆；落在顶点 c 则塌缩成假解",
    },
    "en": {
        "aria": "Two-panel schematic: (a) coordinate triangle abc and the 4-ray pencil from epipole x; (b) reciprocal map Phi sending generic u to valid epipoles but collapsing c=(0:0:1) to (0,0,0)",
        "a_title": '(a) Image <tspan font-style="italic">I</tspan><tspan dy="2" font-size="10">1</tspan><tspan dy="-2">: triangle abc &amp; 4-ray pencil</tspan>',
        "b_title": "(b) Reciprocal map Φ: why c is extraneous",
        "ep": 'epipole <tspan font-style="italic">x</tspan>',
        "cross": '4-ray cross-ratio → dir. of <tspan font-style="italic">w</tspan>(<tspan font-style="italic">d</tspan>)',
        "a_note": "Equal cross-ratios in I₁, I₂ ⇔ w(d) ∥ w′(d′)",
        "u_plane": '<tspan font-style="italic">u</tspan>-plane (reciprocal)',
        "x_plane": '<tspan font-style="italic">x</tspan>-plane (epipole)',
        "map_lbl": 'Φ(<tspan font-style="italic">u</tspan>) = (<tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">2</tspan><tspan dy="-2" font-style="italic">u</tspan><tspan dy="2" font-size="9">3</tspan><tspan dy="-2"> : </tspan><tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">3</tspan><tspan dy="-2" font-style="italic">u</tspan><tspan dy="2" font-size="9">1</tspan><tspan dy="-2"> : </tspan><tspan font-style="italic">u</tspan><tspan dy="2" font-size="9">1</tspan><tspan dy="-2" font-style="italic">u</tspan><tspan dy="2" font-size="9">2</tspan><tspan dy="-2">)</tspan>',
        "u_gen": 'generic <tspan font-style="italic">u</tspan>',
        "x_gen": 'valid epipole <tspan font-style="italic">x</tspan>',
        "u_c": 'vertex <tspan font-style="italic">c</tspan>',
        "u_c_sub": "(0 : 0 : 1)",
        "x_bad": "(0, 0, 0)",
        "x_bad_sub": "invalid (extraneous)",
        "sigma_note": 'and Σ sends <tspan font-style="italic">c</tspan> to <tspan font-style="italic">c′</tspan>',
        "b_note": "Φ is invertible away from sides, but collapses c to zero",
    },
}


def render(lang: str = "zh") -> str:
    if lang not in LABELS:
        raise ValueError(f"unsupported lang: {lang!r}")
    t = LABELS[lang]

    w, h = 740, 304
    halo = 'paint-order="stroke" stroke="#fffdf4" stroke-width="3.2"'

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{t["aria"]}" '
        'font-family="Georgia,Songti SC,STSong,Noto Serif CJK SC,serif" '
        'stroke-linejoin="round" stroke-linecap="round">',
        "<defs>",
        '  <marker id="arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
        'orient="auto-start-reverse"><path d="M1 1.5 L8.5 5 L1 8.5 z" fill="#a63426"/></marker>',
        '  <marker id="arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
        'orient="auto-start-reverse"><path d="M1 1.5 L8.5 5 L1 8.5 z" fill="#2d5a6b"/></marker>',
        "</defs>",
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fbf8ef"/>',
        f'<text x="188" y="24" font-size="14.5" fill="#302e28" font-weight="600" text-anchor="middle">{t["a_title"]}</text>',
        f'<text x="552" y="24" font-size="14.5" fill="#302e28" font-weight="600" text-anchor="middle">{t["b_title"]}</text>',
        '<rect x="20" y="38" width="336" height="228" rx="4" fill="#fffdf4" stroke="#cfc5b0" stroke-width="1.3"/>',
        '<rect x="384" y="38" width="336" height="228" rx="4" fill="#fffdf4" stroke="#cfc5b0" stroke-width="1.3"/>',
        f'<text x="188" y="289" font-size="13" fill="#544b42" text-anchor="middle">{t["a_note"]}</text>',
        f'<text x="552" y="289" font-size="13" fill="#544b42" text-anchor="middle">{t["b_note"]}</text>',
    ]

    # === PANEL (a): COORDINATE TRIANGLE abc + 4 RAYS FROM x ===
    pa = (96.0, 102.0)
    pb = (210.0, 68.0)
    pc = (302.0, 152.0)
    pd = (206.0, 154.0)
    pe = (176.0, 120.0)
    px = (68.0, 224.0)

    # Triangle fill & edges
    lines.append(f'<polygon points="{pa[0]},{pa[1]} {pb[0]},{pb[1]} {pc[0]},{pc[1]}" fill="#e3cf9b" fill-opacity="0.22" stroke="#8b6f5c" stroke-width="1.5"/>')

    # Four rays from epipole x through a, b, d, c
    for pt, col, dash in (
        (pa, "#2d5a6b", ""),
        (pb, "#2d5a6b", ""),
        (pd, "#a63426", ' stroke-dasharray="5,3"'),
        (pc, "#2d5a6b", ""),
    ):
        # Extend ray slightly past the point
        dx, dy = pt[0] - px[0], pt[1] - px[1]
        ex, ey = px[0] + 1.12 * dx, px[1] + 1.12 * dy
        lines.append(f'<line x1="{px[0]}" y1="{px[1]}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{col}" stroke-width="1.45" stroke-opacity="0.82"{dash}/>')

    # Small arc near x showing the pencil of 4 rays
    lines.append('<path d="M 80 176 A 48 48 0 0 1 114 210" fill="none" stroke="#a63426" stroke-width="1.3"/>')

    # Points a, b, c, d, e, x
    for pt, lbl, dx, dy, col in (
        (pa, "a", -14, -4, "#302e28"),
        (pb, "b", 2, -11, "#302e28"),
        (pc, "c", 14, 5, "#302e28"),
        (pd, "d", 11, -7, "#a63426"),
        (pe, "e", -12, 13, "#7a6352"),
    ):
        r = 4.2 if lbl != "e" else 3.4
        lines.append(f'<circle cx="{pt[0]}" cy="{pt[1]}" r="{r}" fill="{col}" stroke="#fffdf4" stroke-width="1.3"/>')
        lines.append(f'<text x="{pt[0]+dx}" y="{pt[1]+dy}" font-size="14" fill="{col}" font-style="italic" font-weight="600" text-anchor="middle" {halo}>{lbl}</text>')

    lines.append(f'<circle cx="{px[0]}" cy="{px[1]}" r="5.0" fill="#a63426" stroke="#fffdf4" stroke-width="1.4"/>')
    lines.append(f'<text x="{px[0]+14}" y="{px[1]+22}" font-size="13.5" fill="#a63426" font-weight="600" text-anchor="middle" {halo}>{t["ep"]}</text>')
    lines.append(f'<text x="234" y="232" font-size="12.5" fill="#a63426" font-weight="600" text-anchor="middle" {halo}>{t["cross"]}</text>')

    # === PANEL (b): RECIPROCAL MAP Phi(u) ===
    # Formula banner cleanly above both inner boxes
    lines.append(f'<text x="552" y="57" font-size="11.5" fill="#544b42" text-anchor="middle">{t["map_lbl"]}</text>')

    # Two clean sub-boxes: Left (u-plane) -> Right (x-plane)
    lines.append('<rect x="396" y="84" width="132" height="168" rx="5" fill="#fbf8ef" stroke="#d8ceb8" stroke-width="1.2"/>')
    lines.append('<rect x="576" y="84" width="132" height="168" rx="5" fill="#fbf8ef" stroke="#d8ceb8" stroke-width="1.2"/>')
    lines.append(f'<text x="462" y="77" font-size="12" fill="#302e28" font-weight="600" text-anchor="middle">{t["u_plane"]}</text>')
    lines.append(f'<text x="642" y="77" font-size="12" fill="#302e28" font-weight="600" text-anchor="middle">{t["x_plane"]}</text>')

    # Row 1: generic u -> valid epipole x
    lines.append('<circle cx="422" cy="124" r="4.5" fill="#2d5a6b" stroke="#fffdf4" stroke-width="1.3"/>')
    lines.append(f'<text x="433" y="128" font-size="12.5" fill="#2d5a6b" font-weight="600" text-anchor="start">{t["u_gen"]}</text>')
    lines.append('<line x1="532" y1="124" x2="571" y2="124" stroke="#2d5a6b" stroke-width="1.7" marker-end="url(#arr-teal)"/>')
    lines.append('<circle cx="596" cy="124" r="4.5" fill="#2d5a6b" stroke="#fffdf4" stroke-width="1.3"/>')
    lines.append(f'<text x="607" y="128" font-size="12.5" fill="#2d5a6b" font-weight="600" text-anchor="start">{t["x_gen"]}</text>')

    # Divider
    lines.append('<line x1="406" y1="154" x2="518" y2="154" stroke="#e5dcc8" stroke-width="1" stroke-dasharray="3,3"/>')
    lines.append('<line x1="586" y1="154" x2="698" y2="154" stroke="#e5dcc8" stroke-width="1" stroke-dasharray="3,3"/>')

    # Row 2: vertex c = (0:0:1) -> (0,0,0) invalid!
    lines.append('<circle cx="426" cy="186" r="7.2" fill="none" stroke="#a63426" stroke-width="1.2" stroke-dasharray="3,2"/>')
    lines.append('<circle cx="426" cy="186" r="4.1" fill="#a63426" stroke="#fffdf4" stroke-width="1.3"/>')
    lines.append(f'<text x="440" y="190" font-size="12.5" fill="#a63426" font-weight="600" text-anchor="start">{t["u_c"]}</text>')
    lines.append(f'<text x="462" y="210" font-size="11.5" fill="#a63426" text-anchor="middle">{t["u_c_sub"]}</text>')

    lines.append('<line x1="532" y1="194" x2="571" y2="194" stroke="#a63426" stroke-width="1.7" stroke-dasharray="4,3" marker-end="url(#arr-red)"/>')

    lines.append(f'<text x="642" y="190" font-size="13" fill="#a63426" font-weight="700" text-anchor="middle">{t["x_bad"]}</text>')
    lines.append(f'<text x="642" y="210" font-size="11.5" fill="#a63426" text-anchor="middle">{t["x_bad_sub"]}</text>')
    lines.append(f'<text x="462" y="236" font-size="11.5" fill="#7a6352" text-anchor="middle">{t["sigma_note"]}</text>')

    lines.append("</svg>\n")
    return "\n".join(lines)
