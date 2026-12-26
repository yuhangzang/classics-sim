"""6x6 Bezout intersection grid (36 = 26 + 10) for Section 3,
fixing the old count.svg bug (3a + 3b + 2c, highlighting the 2nd c tile Kruppa missed).
"""

from __future__ import annotations

LABELS = {
    "zh": {
        "aria": "六乘六共三十六个交点的账目：顶点 a 和 b 各占三格，顶点 c 占两格（其中第二格高亮标出克鲁帕漏算的一次），基点 d̄、ē、p̄ 占十二格，曲线 C 占六格，余下十个真解",
        "title": "贝祖定理的 36 个交点名额：克鲁帕算 11，精确复算为 10",
        "miss": "漏算 +1",
        "l_ab": '顶点 <tspan font-style="italic">a, b</tspan>（各 3）',
        "l_c": '顶点 <tspan font-style="italic">c</tspan>（克鲁帕计 1，实为 <tspan font-weight="700" fill="#a63426">2</tspan>）',
        "l_base": '基点 <tspan font-style="italic">d̄, ē, p̄</tspan>（3 × 4）',
        "l_conic": '分母 <tspan font-style="italic">C, C′</tspan> 其余零点',
        "l_sol": "余下真解（核点对数）",
        "summary": "36 − (6 + 2 + 12 + 6) = 10 对核点（20 组候选位姿）",
    },
    "en": {
        "aria": "6x6 grid of 36 Bezout intersections: 3 at a, 3 at b, 2 at c (highlighting the missed tangency), 12 at base points, 6 on conic C, leaving 10 genuine epipole pairs",
        "title": "36 Bézout intersections: Kruppa counted 11, exact count is 10",
        "miss": "missed +1",
        "l_ab": 'Vertices <tspan font-style="italic">a, b</tspan> (3 each)',
        "l_c": 'Vertex <tspan font-style="italic">c</tspan> (Kruppa: 1, actual: <tspan font-weight="700" fill="#a63426">2</tspan>)',
        "l_base": 'Base points <tspan font-style="italic">d̄, ē, p̄</tspan> (3 × 4)',
        "l_conic": 'Other zeros of <tspan font-style="italic">C, C′</tspan>',
        "l_sol": "Remaining epipole pairs",
        "summary": "36 − (6 + 2 + 12 + 6) = 10 epipole pairs (20 poses)",
    },
}


def render(lang: str = "zh") -> str:
    if lang not in LABELS:
        raise ValueError(f"unsupported lang: {lang!r}")
    t = LABELS[lang]

    w, h = 740, 344
    # 6x6 grid on left: cell=38, gap=6 -> total = 6*38 + 5*6 = 258px; x0=36, y0=42
    cell, gap = 38, 6
    gx0, gy0 = 36, 42

    # Exact 36 tiles in row-major order:
    # 3 a's, 3 b's, 1 c (Kruppa), 1 c (MISSED!), 4 d̄, 4 ē, 4 p̄, 6 C, 10 genuine solutions!
    tiles = (
        [("a", "#e3cf9b", False)] * 3
        + [("b", "#e3cf9b", False)] * 3
        + [("c", "#e3cf9b", False)]
        + [("c", "#f6d7cb", True)]
        + [("d̄", "#e5b9a9", False)] * 4
        + [("ē", "#e5b9a9", False)] * 4
        + [("p̄", "#e5b9a9", False)] * 4
        + [("C", "#b9d2cf", False)] * 6
        + [("sol", "#fffdf4", False)] * 10
    )
    assert len(tiles) == 36

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{t["aria"]}" '
        'font-family="Georgia,Songti SC,STSong,Noto Serif CJK SC,serif" '
        'stroke-linejoin="round" stroke-linecap="round">',
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fbf8ef"/>',
        f'<text x="{w/2:.0f}" y="25" font-size="15" fill="#302e28" font-weight="600" text-anchor="middle">{t["title"]}</text>',
    ]

    for idx, (sym, fill, missed) in enumerate(tiles):
        r, col = divmod(idx, 6)
        x = gx0 + col * (cell + gap)
        y = gy0 + r * (cell + gap)
        stroke = "#a63426" if missed else "#302e28"
        sw = "2.4" if missed else "1.2"
        lines.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        if sym == "sol":
            lines.append(f'<circle cx="{x + cell/2:.1f}" cy="{y + cell/2:.1f}" r="7.5" fill="#a63426"/>')
        else:
            tc = "#a63426" if missed else "#302e28"
            fw = ' font-weight="700"' if missed else ""
            lines.append(f'<text x="{x + cell/2:.1f}" y="{y + 25:.1f}" font-size="17" fill="{tc}" font-style="italic"{fw} text-anchor="middle">{sym}</text>')
            if missed:
                # Tiny corner badge "+1"
                lines.append(f'<text x="{x + cell - 3}" y="{y + 11}" font-size="9.5" fill="#a63426" font-weight="700" text-anchor="end">+1</text>')

    # Right legend panel (clean aligned breakdown)
    lx = 336
    rows = [
        ("#e3cf9b", "#302e28", "1.2", "6", t["l_ab"], False),
        ("#f6d7cb", "#a63426", "2.2", "2", t["l_c"], True),
        ("#e5b9a9", "#302e28", "1.2", "12", t["l_base"], False),
        ("#b9d2cf", "#302e28", "1.2", "6", t["l_conic"], False),
        ("#fffdf4", "#302e28", "1.2", "10", t["l_sol"], False),
    ]
    for i, (fill, stroke, sw, num, desc, is_c) in enumerate(rows):
        ry = 58 + i * 48
        lines.append(f'<rect x="{lx}" y="{ry}" width="22" height="22" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        if i == 4:
            lines.append(f'<circle cx="{lx+11}" cy="{ry+11}" r="5.5" fill="#a63426"/>')
        elif is_c:
            lines.append(f'<text x="{lx+11}" y="{ry+16}" font-size="13" fill="#a63426" font-style="italic" font-weight="700" text-anchor="middle">c</text>')
        num_col = "#a63426" if (is_c or i == 4) else "#302e28"
        lines.append(f'<text x="{lx+58}" y="{ry+17}" font-size="20" fill="{num_col}" font-weight="700" text-anchor="end">{num}</text>')
        lines.append(f'<text x="{lx+72}" y="{ry+16}" font-size="14" fill="#302e28" text-anchor="start">{desc}</text>')

    # Bottom summary banner
    lines.append('<line x1="36" y1="312" x2="704" y2="312" stroke="#dfd5bf" stroke-width="1.2"/>')
    lines.append(f'<text x="{w/2:.0f}" y="332" font-size="14.5" fill="#302e28" font-weight="600" text-anchor="middle">{t["summary"]}</text>')
    lines.append("</svg>\n")
    return "\n".join(lines)
