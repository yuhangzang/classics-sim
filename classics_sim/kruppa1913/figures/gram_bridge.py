"""Clean overview bridge diagram for Section 5:
One 2x2 Gram matrix G = L^T L connects Kruppa (1913) simultaneously to
the c-point tangency (10 solutions) and Demazure's (1988) essential matrix cubics.
"""

from __future__ import annotations

LABELS = {
    "zh": {
        "aria": "结构总览图：克鲁帕 1913 年的二次式 M、N、C 组成同一个二阶 Gram 矩阵，向上推出 c 点恒相切与十解，向右推出德马聚尔本质矩阵三次方程",
        "title": "同一个 2×2 Gram 矩阵打通两条路线",
        "left_top": "克鲁帕（1913）",
        "left_sub1": "倒数坐标 u，二次式",
        "left_sub2": "M, N, C",
        "mid_top": "2×2 Gram 矩阵",
        "mid_sub": "G = LᵀL，L = (p, q)",
        "up_tag": "差向量平方",
        "up_top": "Q = Δ‖p − q‖²",
        "up_sub": "A + B = QC′ − Q′C 无一次项",
        "up_res": "c 处恒相切 → 36 − 26 = 10 解",
        "dn_tag": "伴随恒等式",
        "dn_top": "E = L′JLᵀ，G′ = λG",
        "dn_sub": "JGJᵀ = adj(G) ⇒ EEᵀE = λdet(G)E",
        "dn_res": "2EEᵀE − tr(EEᵀ)E = 0（德马聚尔 1988）",
    },
    "en": {
        "aria": "Overview bridge diagram: Kruppa's 1913 quadratics M, N, C form one 2x2 Gram matrix that yields both the universal tangency at c (10 solutions) and Demazure's 1988 essential matrix cubics",
        "title": "One 2×2 Gram matrix links both routes",
        "left_top": "Kruppa (1913)",
        "left_sub1": "Reciprocal u, quadratics",
        "left_sub2": "M, N, C",
        "mid_top": "2×2 Gram matrix",
        "mid_sub": "G = LᵀL, L = (p, q)",
        "up_tag": "difference square",
        "up_top": "Q = Δ‖p − q‖²",
        "up_sub": "A + B = QC′ − Q′C has no linear term",
        "up_res": "Tangency at c → 36 − 26 = 10",
        "dn_tag": "adjugate identity",
        "dn_top": "E = L′JLᵀ, G′ = λG",
        "dn_sub": "JGJᵀ = adj(G) ⇒ EEᵀE = λdet(G)E",
        "dn_res": "2EEᵀE − tr(EEᵀ)E = 0 (Demazure 1988)",
    },
}


def render(lang: str = "zh") -> str:
    if lang not in LABELS:
        raise ValueError(f"unsupported lang: {lang!r}")
    t = LABELS[lang]

    w, h = 740, 248
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{t["aria"]}" '
        'font-family="Georgia,Songti SC,STSong,Noto Serif CJK SC,serif" '
        'stroke-linejoin="round" stroke-linecap="round">',
        "<defs>",
        '  <marker id="arr-ink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" '
        'orient="auto-start-reverse"><path d="M1 1.5 L8.5 5 L1 8.5 z" fill="#302e28"/></marker>',
        '  <marker id="arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" '
        'orient="auto-start-reverse"><path d="M1 1.5 L8.5 5 L1 8.5 z" fill="#a63426"/></marker>',
        '  <marker id="arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" '
        'orient="auto-start-reverse"><path d="M1 1.5 L8.5 5 L1 8.5 z" fill="#2d5a6b"/></marker>',
        "</defs>",
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fbf8ef"/>',
        f'<text x="{w/2:.0f}" y="26" font-size="15" fill="#302e28" font-weight="600" text-anchor="middle">{t["title"]}</text>',

        # Left box: Kruppa 1913
        '<rect x="18" y="92" width="154" height="88" rx="6" fill="#fffdf4" stroke="#8b6f5c" stroke-width="1.5"/>',
        f'<text x="95" y="118" font-size="14" fill="#302e28" font-weight="600" text-anchor="middle">{t["left_top"]}</text>',
        f'<text x="95" y="141" font-size="12" fill="#544b42" text-anchor="middle">{t["left_sub1"]}</text>',
        f'<text x="95" y="162" font-size="14" fill="#302e28" font-style="italic" font-weight="600" text-anchor="middle">{t["left_sub2"]}</text>',

        # Arrow Left -> Center
        '<line x1="172" y1="136" x2="206" y2="136" stroke="#302e28" stroke-width="1.8" marker-end="url(#arr-ink)"/>',

        # Center hero box: 2x2 Gram matrix
        '<rect x="210" y="78" width="166" height="116" rx="6" fill="#f9ece6" stroke="#a63426" stroke-width="2.0"/>',
        f'<text x="293" y="104" font-size="14" fill="#a63426" font-weight="700" text-anchor="middle">{t["mid_top"]}</text>',
        f'<text x="293" y="124" font-size="12.5" fill="#544b42" font-style="italic" text-anchor="middle">{t["mid_sub"]}</text>',
        # Mini 2x2 matrix inside center box
        '<path d="M 254 136 H 248 V 180 H 254 M 332 136 H 338 V 180 H 332" fill="none" stroke="#a63426" stroke-width="1.5"/>',
        '<text x="273" y="153" font-size="14" fill="#302e28" font-style="italic" font-weight="600" text-anchor="middle">N</text>',
        '<text x="313" y="153" font-size="14" fill="#302e28" font-style="italic" font-weight="600" text-anchor="middle">C</text>',
        '<text x="273" y="174" font-size="14" fill="#302e28" font-style="italic" font-weight="600" text-anchor="middle">C</text>',
        '<text x="313" y="174" font-size="14" fill="#302e28" font-style="italic" font-weight="600" text-anchor="middle">M</text>',

        # Branching arrows Center -> Upper Right & Lower Right
        '<path d="M 376 112 C 404 112, 404 82, 434 82" fill="none" stroke="#a63426" stroke-width="1.8" marker-end="url(#arr-red)"/>',
        '<path d="M 376 160 C 404 160, 404 190, 434 190" fill="none" stroke="#2d5a6b" stroke-width="1.8" marker-end="url(#arr-teal)"/>',

        # Upper-right box: Tangency & 10 solutions
        '<rect x="438" y="44" width="284" height="78" rx="6" fill="#fffdf4" stroke="#a63426" stroke-width="1.6"/>',
        f'<text x="580" y="66" font-size="13.5" fill="#a63426" font-weight="600" text-anchor="middle">{t["up_top"]}</text>',
        f'<text x="580" y="87" font-size="12" fill="#544b42" text-anchor="middle">{t["up_sub"]}</text>',
        f'<text x="580" y="110" font-size="13" fill="#302e28" font-weight="700" text-anchor="middle">{t["up_res"]}</text>',

        # Lower-right box: Essential matrix cubic
        '<rect x="438" y="150" width="284" height="82" rx="6" fill="#fffdf4" stroke="#2d5a6b" stroke-width="1.6"/>',
        f'<text x="580" y="173" font-size="13.5" fill="#2d5a6b" font-weight="600" text-anchor="middle">{t["dn_top"]}</text>',
        f'<text x="580" y="194" font-size="12" fill="#544b42" text-anchor="middle">{t["dn_sub"]}</text>',
        f'<text x="580" y="218" font-size="13" fill="#302e28" font-weight="700" text-anchor="middle">{t["dn_res"]}</text>',
        "</svg>\n",
    ]
    return "\n".join(lines)
