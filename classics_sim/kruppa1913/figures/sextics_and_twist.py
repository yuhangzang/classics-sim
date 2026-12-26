"""Two-panel schematic: (a) intersecting two sextic curves in Image 1;
(b) why each epipole pair yields two camera orientations via a 180° baseline twist.
"""

from __future__ import annotations

LABELS = {
    "zh": {
        "aria": "双联示意图：(a) 倒数坐标 u 平面上两条六次曲线求交与相切，(b) 绕基线翻转 180 度得到两种相机定向",
        "left_title": '(a) 倒数坐标 <tspan font-style="italic">u</tspan> 平面：两条六次曲线求交',
        "right_title": "(b) 每对核点对应 2 种相机定向",
        "curve_a": '六次曲线 <tspan font-style="italic">A</tspan> = 0',
        "curve_b": '六次曲线 <tspan font-style="italic">B</tspan> = 0',
        "cand": '候选交点（映回核点 <tspan font-style="italic">x</tspan>）',
        "excluded": "其他待剔除假解",
        "tan_pt": '假解 <tspan font-style="italic">c</tspan>（擦边相切）',
        "tan_line": "公切线",
        "left_note": "方程的解 = 红蓝两曲线交点；相切处应计 2 次",
        "o1": '光心 <tspan font-style="italic">O</tspan><tspan dy="3" font-size="10">1</tspan>',
        "o2": '光心 <tspan font-style="italic">O</tspan><tspan dy="3" font-size="10">2</tspan>',
        "ep1": '<tspan font-style="italic">x</tspan>',
        "ep2": '<tspan font-style="italic">x′</tspan>',
        "baseline": '基线 <tspan font-style="italic">O</tspan><tspan dy="2" font-size="10">1</tspan><tspan dy="-2" font-style="italic">O</tspan><tspan dy="2" font-size="10">2</tspan>',
        "twist": "绕基线转 180°",
        "pose1": "定向 1",
        "pose2": "定向 2（翻转半圈）",
        "right_note": '基线与核点 <tspan font-style="italic">x, x′</tspan> 不动，两种朝向均满足约束',
    },
    "en": {
        "aria": "Two-panel schematic: (a) intersecting two sextic curves in the reciprocal u-plane, (b) the 180-degree twisted pair around the baseline",
        "left_title": '(a) Reciprocal <tspan font-style="italic">u</tspan>-plane: two sextics',
        "right_title": "(b) Two orientations per epipole pair",
        "curve_a": 'sextic <tspan font-style="italic">A</tspan> = 0',
        "curve_b": 'sextic <tspan font-style="italic">B</tspan> = 0',
        "cand": 'candidate (maps to <tspan font-style="italic">x</tspan>)',
        "excluded": "other excluded points",
        "tan_pt": 'excluded <tspan font-style="italic">c</tspan> (tangent)',
        "tan_line": "common tangent",
        "left_note": "Solutions = intersections of A and B; tangency counts twice",
        "o1": '<tspan font-style="italic">O</tspan><tspan dy="3" font-size="10">1</tspan>',
        "o2": '<tspan font-style="italic">O</tspan><tspan dy="3" font-size="10">2</tspan>',
        "ep1": '<tspan font-style="italic">x</tspan>',
        "ep2": '<tspan font-style="italic">x′</tspan>',
        "baseline": 'baseline <tspan font-style="italic">O</tspan><tspan dy="2" font-size="10">1</tspan><tspan dy="-2" font-style="italic">O</tspan><tspan dy="2" font-size="10">2</tspan>',
        "twist": "180° about baseline",
        "pose1": "orientation 1",
        "pose2": "orientation 2 (half turn)",
        "right_note": 'Epipoles <tspan font-style="italic">x, x′</tspan> stay fixed under a 180° baseline twist',
    },
}


def render(lang: str = "zh") -> str:
    """Return a compact two-panel SVG illustrating sextic intersections and twisted-pair orientations."""
    if lang not in LABELS:
        raise ValueError(f"unsupported lang: {lang!r}")
    t = LABELS[lang]

    w, h = 740, 326
    halo_iv = 'paint-order="stroke" stroke="#fffdf4" stroke-width="3.2"'

    cx, cy = 188.0, 108.0
    r1, r2 = 0.78, 1.24

    def fa(u: float) -> float:
        return 42.0 * u * u

    def fb(u: float) -> float:
        return fa(u) + 135.0 * (u * u) * (u * u - r1 * r1) * (u * u - r2 * r2)

    def build_path(fn, umin: float, umax: float, steps: int = 120) -> str:
        pts = []
        for i in range(steps + 1):
            u = umin + (umax - umin) * i / steps
            pts.append((cx + 100.0 * u, cy + fn(u)))
        return "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)

    path_a = build_path(fa, -1.46, 1.46)
    path_b = build_path(fb, -1.39, 1.39)

    cand1 = (cx - 100.0 * r1, cy + fa(r1))
    cand2 = (cx + 100.0 * r1, cy + fa(r1))
    excl1 = (cx - 100.0 * r2, cy + fa(r2))
    excl2 = (cx + 100.0 * r2, cy + fa(r2))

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
        '  <marker id="arr-muted" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
        'orient="auto-start-reverse"><path d="M1 1.5 L8.5 5 L1 8.5 z" fill="#8b6f5c"/></marker>',
        '  <clipPath id="left-clip"><rect x="20" y="42" width="336" height="244" rx="4"/></clipPath>',
        "</defs>",
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fbf8ef"/>',
        f'<text x="188" y="24" font-size="14.5" fill="#302e28" font-weight="600" text-anchor="middle">{t["left_title"]}</text>',
        f'<text x="554" y="24" font-size="14.5" fill="#302e28" font-weight="600" text-anchor="middle">{t["right_title"]}</text>',
        '<rect x="20" y="40" width="336" height="248" rx="4" fill="#fffdf4" stroke="#cfc5b0" stroke-width="1.3"/>',
        '<rect x="384" y="40" width="336" height="248" rx="4" fill="#fffdf4" stroke="#cfc5b0" stroke-width="1.3"/>',
    ]

    # === PANEL (a): TWO CONTINUOUS CURVES ===
    lines.append('<g clip-path="url(#left-clip)">')
    lines.append('<line x1="20" y1="164" x2="356" y2="164" stroke="#ede5d4" stroke-width="1"/>')
    lines.append('<line x1="188" y1="40" x2="188" y2="288" stroke="#ede5d4" stroke-width="1"/>')
    lines.append(f'<line x1="112" y1="{cy:.1f}" x2="264" y2="{cy:.1f}" stroke="#a63426" stroke-width="1.2" stroke-dasharray="5,4" stroke-opacity="0.75"/>')
    lines.append(f'<path d="{path_a}" fill="none" stroke="#a63426" stroke-width="2.3"/>')
    lines.append(f'<path d="{path_b}" fill="none" stroke="#2d5a6b" stroke-width="2.3"/>')
    lines.append("</g>")

    lines.append(f'<text x="348" y="{cy-5:.1f}" font-size="12" fill="#a63426" text-anchor="end" {halo_iv}>{t["tan_line"]}</text>')

    lines.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="9" fill="none" stroke="#a63426" stroke-width="1.3" stroke-dasharray="3,2"/>')
    lines.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.8" fill="#a63426" stroke="#fffdf4" stroke-width="1.4"/>')
    lines.append(f'<text x="{cx:.1f}" y="{cy-18:.1f}" font-size="13" fill="#a63426" font-weight="600" text-anchor="middle" {halo_iv}>{t["tan_pt"]}</text>')

    for px, py in (cand1, cand2):
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.8" fill="#302e28" stroke="#fffdf4" stroke-width="1.5"/>')
    lines.append(f'<text x="188" y="168" font-size="12.5" fill="#302e28" font-weight="600" text-anchor="middle" {halo_iv}>{t["cand"]}</text>')
    lines.append(f'<line x1="142" y1="154" x2="{cand1[0]+6:.1f}" y2="{cand1[1]+4:.1f}" stroke="#302e28" stroke-width="1" stroke-opacity="0.55"/>')
    lines.append(f'<line x1="234" y1="154" x2="{cand2[0]-6:.1f}" y2="{cand2[1]+4:.1f}" stroke="#302e28" stroke-width="1" stroke-opacity="0.55"/>')

    for px, py in (excl1, excl2):
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.4" fill="#fffdf4" stroke="#8b6f5c" stroke-width="2"/>')
    lines.append(f'<text x="188" y="218" font-size="12" fill="#7a6352" text-anchor="middle" {halo_iv}>{t["excluded"]}</text>')
    lines.append(f'<line x1="138" y1="212" x2="{excl1[0]+7:.1f}" y2="{excl1[1]+4:.1f}" stroke="#8b6f5c" stroke-width="1" stroke-opacity="0.55"/>')
    lines.append(f'<line x1="238" y1="212" x2="{excl2[0]-7:.1f}" y2="{excl2[1]+4:.1f}" stroke="#8b6f5c" stroke-width="1" stroke-opacity="0.55"/>')

    lines.append('<line x1="72" y1="268" x2="94" y2="268" stroke="#a63426" stroke-width="2.4"/>')
    lines.append(f'<text x="100" y="272" font-size="12.5" fill="#a63426" font-weight="600" text-anchor="start">{t["curve_a"]}</text>')
    lines.append('<line x1="204" y1="268" x2="226" y2="268" stroke="#2d5a6b" stroke-width="2.4"/>')
    lines.append(f'<text x="232" y="272" font-size="12.5" fill="#2d5a6b" font-weight="600" text-anchor="start">{t["curve_b"]}</text>')

    lines.append(f'<text x="188" y="311" font-size="13" fill="#544b42" text-anchor="middle">{t["left_note"]}</text>')

    # === PANEL (b): 180-DEGREE BASELINE TWIST ===
    by = 168.0
    o1x, o2x = 424.0, 678.0
    e1x, e2x = 472.0, 626.0

    lines.append(f'<polygon points="{o1x},{by} 468,124 476,192" fill="#cfdedb" fill-opacity="0.38" stroke="none"/>')
    lines.append(f'<line x1="{o1x}" y1="{by}" x2="468" y2="124" stroke="#2d5a6b" stroke-width="1.3"/>')
    lines.append(f'<line x1="{o1x}" y1="{by}" x2="476" y2="192" stroke="#2d5a6b" stroke-width="1.3"/>')
    lines.append('<line x1="468" y1="124" x2="476" y2="192" stroke="#302e28" stroke-width="2.0"/>')

    lines.append(f'<polygon points="{o2x},{by} 622,114 630,186" fill="#cfdedb" fill-opacity="0.48" stroke="none"/>')
    lines.append(f'<line x1="{o2x}" y1="{by}" x2="622" y2="114" stroke="#2d5a6b" stroke-width="1.4"/>')
    lines.append(f'<line x1="{o2x}" y1="{by}" x2="630" y2="186" stroke="#2d5a6b" stroke-width="1.4"/>')
    lines.append('<line x1="622" y1="114" x2="630" y2="186" stroke="#2d5a6b" stroke-width="2.2"/>')
    lines.append(f'<line x1="{o2x}" y1="{by}" x2="588" y2="128" stroke="#2d5a6b" stroke-width="1.8" marker-end="url(#arr-teal)"/>')

    lines.append(f'<polygon points="{o2x},{by} 622,222 630,150" fill="#e5b9a9" fill-opacity="0.34" stroke="none"/>')
    lines.append(f'<line x1="{o2x}" y1="{by}" x2="622" y2="222" stroke="#8b6f5c" stroke-width="1.3" stroke-dasharray="5,3"/>')
    lines.append(f'<line x1="{o2x}" y1="{by}" x2="630" y2="150" stroke="#8b6f5c" stroke-width="1.3" stroke-dasharray="5,3"/>')
    lines.append('<line x1="622" y1="222" x2="630" y2="150" stroke="#8b6f5c" stroke-width="2.0" stroke-dasharray="5,3"/>')
    lines.append(f'<line x1="{o2x}" y1="{by}" x2="588" y2="208" stroke="#8b6f5c" stroke-width="1.7" stroke-dasharray="5,3" marker-end="url(#arr-muted)"/>')

    lines.append(f'<line x1="{o1x}" y1="{by}" x2="{e1x}" y2="{by}" stroke="#a63426" stroke-width="1.7" stroke-dasharray="4,3"/>')
    lines.append(f'<line x1="{e1x}" y1="{by}" x2="{e2x}" y2="{by}" stroke="#a63426" stroke-width="2.1"/>')
    lines.append(f'<line x1="{e2x}" y1="{by}" x2="{o2x}" y2="{by}" stroke="#a63426" stroke-width="1.7" stroke-dasharray="4,3"/>')

    lines.append('<path d="M 544 134 C 528 134, 526 202, 544 202 C 556 202, 560 186, 561 176" fill="none" stroke="#a63426" stroke-width="1.6" marker-end="url(#arr-red)"/>')
    lines.append(f'<text x="546" y="220" font-size="12.5" fill="#a63426" font-weight="600" text-anchor="middle" {halo_iv}>{t["twist"]}</text>')

    lines.append(f'<circle cx="{e1x}" cy="{by}" r="4.3" fill="#a63426" stroke="#fffdf4" stroke-width="1.4"/>')
    lines.append(f'<circle cx="{e2x}" cy="{by}" r="4.3" fill="#a63426" stroke="#fffdf4" stroke-width="1.4"/>')
    lines.append(f'<text x="{e1x+10}" y="{by-10}" font-size="13.5" fill="#a63426" font-weight="600" text-anchor="start" {halo_iv}>{t["ep1"]}</text>')
    lines.append(f'<text x="{e2x-10}" y="{by-10}" font-size="13.5" fill="#a63426" font-weight="600" text-anchor="end" {halo_iv}>{t["ep2"]}</text>')

    lines.append(f'<circle cx="{o1x}" cy="{by}" r="5.0" fill="#302e28" stroke="#fffdf4" stroke-width="1.5"/>')
    lines.append(f'<circle cx="{o2x}" cy="{by}" r="5.0" fill="#302e28" stroke="#fffdf4" stroke-width="1.5"/>')
    lines.append(f'<text x="{o1x}" y="{by+23}" font-size="13.5" fill="#302e28" text-anchor="middle">{t["o1"]}</text>')
    lines.append(f'<text x="{o2x}" y="{by+23}" font-size="13.5" fill="#302e28" text-anchor="middle">{t["o2"]}</text>')

    lines.append(f'<text x="594" y="102" font-size="13" fill="#2d5a6b" font-weight="600" text-anchor="middle" {halo_iv}>{t["pose1"]}</text>')
    lines.append(f'<text x="614" y="248" font-size="13" fill="#7a6352" font-weight="600" text-anchor="middle" {halo_iv}>{t["pose2"]}</text>')
    lines.append(f'<text x="546" y="122" font-size="12.5" fill="#a63426" text-anchor="middle" {halo_iv}>{t["baseline"]}</text>')

    lines.append(f'<text x="554" y="311" font-size="13" fill="#544b42" text-anchor="middle">{t["right_note"]}</text>')
    lines.append("</svg>\n")
    return "\n".join(lines)
