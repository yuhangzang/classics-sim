"""Detailed two-panel schematic explaining tangency multiplicity = 2:
(a) High-school example: y = x tangent to y = x + x^2 splits into x = +-sqrt(eps) under a tiny shift;
(b) Local zoom around c on Kruppa's two smooth sextics: shared tangent + different curvature gives the same 2-point split.
"""

from __future__ import annotations

import math

LABELS = {
    "zh": {
        "aria": "双联图解释相切为何占 2 个交点名额：(a) 直线 y=x 切抛物线 y=x+x²，微移 ε 分裂为 ±√ε 两交点；(b) 放大看六次曲线在切点 c 处的局部，共切线而曲率不同，微扰后同样分裂为 2 个交点",
        "a_title": "(a) 二次曲线模型：直线切抛物线",
        "b_title": "(b) 放大看六次曲线在 c 处的局部",
        "parabola": '<tspan font-style="italic">y</tspan> = <tspan font-style="italic">x</tspan> + <tspan font-style="italic">x</tspan><tspan dy="-4" font-size="10">2</tspan>',
        "line0": '<tspan font-style="italic">y</tspan> = <tspan font-style="italic">x</tspan>（原点相切）',
        "line1": '<tspan font-style="italic">y</tspan> = <tspan font-style="italic">x</tspan> + <tspan font-style="italic">ε</tspan>',
        "shift": '上移 <tspan font-style="italic">ε</tspan>',
        "split_a": "切点分裂为 2 个交点",
        "m_rt": '−√<tspan font-style="italic">ε</tspan>',
        "p_rt": '+√<tspan font-style="italic">ε</tspan>',
        "a_note": '联立得 <tspan font-style="italic">x</tspan><tspan dy="-4" font-size="10">2</tspan><tspan dy="4"> = 0，原点重合了 2 个根</tspan>',
        "ca": '六次曲线 <tspan font-style="italic">A</tspan> = 0',
        "cb": '六次曲线 <tspan font-style="italic">B</tspan> = 0',
        "cb_eps": '<tspan font-style="italic">B</tspan> = <tspan font-style="italic">ε</tspan>（微扰）',
        "ctan": "公切线（一次项相同）",
        "c_lbl": '切点 <tspan font-style="italic">c</tspan>',
        "split_b": "弯曲程度不同 → 同样分裂成 2 个交点",
        "b_note": "切点附近放大看，任意光滑曲线相切皆同此理",
    },
    "en": {
        "aria": "Two-panel diagram explaining tangency multiplicity 2: (a) y=x tangent to y=x+x^2 splits into +-sqrt(eps); (b) local zoom at c on the two sextics shows the same two-point split under perturbation",
        "a_title": "(a) Quadratic model: line tangent to parabola",
        "b_title": "(b) Local zoom at c on the two sextics",
        "parabola": '<tspan font-style="italic">y</tspan> = <tspan font-style="italic">x</tspan> + <tspan font-style="italic">x</tspan><tspan dy="-4" font-size="10">2</tspan>',
        "line0": '<tspan font-style="italic">y</tspan> = <tspan font-style="italic">x</tspan> (tangent)',
        "line1": '<tspan font-style="italic">y</tspan> = <tspan font-style="italic">x</tspan> + <tspan font-style="italic">ε</tspan>',
        "shift": '+<tspan font-style="italic">ε</tspan>',
        "split_a": "splits into 2 intersections",
        "m_rt": '−√<tspan font-style="italic">ε</tspan>',
        "p_rt": '+√<tspan font-style="italic">ε</tspan>',
        "a_note": 'Elimination gives <tspan font-style="italic">x</tspan><tspan dy="-4" font-size="10">2</tspan><tspan dy="4"> = 0 (multiplicity 2)</tspan>',
        "ca": 'sextic <tspan font-style="italic">A</tspan> = 0',
        "cb": 'sextic <tspan font-style="italic">B</tspan> = 0',
        "cb_eps": '<tspan font-style="italic">B</tspan> = <tspan font-style="italic">ε</tspan> (perturbed)',
        "ctan": "common tangent (same linear term)",
        "c_lbl": 'point <tspan font-style="italic">c</tspan>',
        "split_b": "different curvatures → 2 split crossings",
        "b_note": "Locally near c, any two smooth tangent curves behave the same",
    },
}


def render(lang: str = "zh") -> str:
    """Return a detailed two-panel SVG explaining why tangency counts as multiplicity 2."""
    if lang not in LABELS:
        raise ValueError(f"unsupported lang: {lang!r}")
    t = LABELS[lang]

    w, h = 740, 316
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
        '  <marker id="arr-axis" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" '
        'orient="auto"><path d="M1 2 L8.5 5 L1 8 z" fill="#b8ae99"/></marker>',
        '  <clipPath id="clip-left"><rect x="20" y="40" width="336" height="236" rx="4"/></clipPath>',
        '  <clipPath id="clip-right"><rect x="384" y="40" width="336" height="236" rx="4"/></clipPath>',
        "</defs>",
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fbf8ef"/>',
        f'<text x="188" y="24" font-size="14.5" fill="#302e28" font-weight="600" text-anchor="middle">{t["a_title"]}</text>',
        f'<text x="552" y="24" font-size="14.5" fill="#302e28" font-weight="600" text-anchor="middle">{t["b_title"]}</text>',
        '<rect x="20" y="38" width="336" height="240" rx="4" fill="#fffdf4" stroke="#cfc5b0" stroke-width="1.3"/>',
        '<rect x="384" y="38" width="336" height="240" rx="4" fill="#fffdf4" stroke="#cfc5b0" stroke-width="1.3"/>',
        f'<text x="188" y="302" font-size="13" fill="#544b42" text-anchor="middle">{t["a_note"]}</text>',
        f'<text x="552" y="302" font-size="13" fill="#544b42" text-anchor="middle">{t["b_note"]}</text>',
    ]

    # === PANEL (a): y = x, y = x + x^2, y = x + eps ===
    ox, oy = 186.0, 206.0
    sx, sy = 84.0, 56.0
    eps = 0.44
    rt = math.sqrt(eps)  # 0.6633

    def pt_a(xv: float, yv: float) -> tuple[float, float]:
        return ox + sx * xv, oy - sy * yv

    parab_pts = [pt_a(xv, xv + xv * xv) for xv in (-1.65 + 3.2 * i / 90 for i in range(91))]
    parab_d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in parab_pts)
    l0_1, l0_2 = pt_a(-1.7, -1.7), pt_a(1.5, 1.5)
    l1_1, l1_2 = pt_a(-1.7, -1.7 + eps), pt_a(1.5, 1.5 + eps)
    p0 = pt_a(0.0, 0.0)
    ps1 = pt_a(-rt, -rt + eps)
    ps2 = pt_a(rt, rt + eps)

    lines.append('<g clip-path="url(#clip-left)">')
    # Coordinate axes with arrows
    lines.append(f'<line x1="28" y1="{oy:.1f}" x2="348" y2="{oy:.1f}" stroke="#d6ccb6" stroke-width="1.2" marker-end="url(#arr-axis)"/>')
    lines.append(f'<line x1="{ox:.1f}" y1="272" x2="{ox:.1f}" y2="48" stroke="#d6ccb6" stroke-width="1.2" marker-end="url(#arr-axis)"/>')
    # Vertical projection drop lines from +-sqrt(eps) to x-axis
    lines.append(f'<line x1="{ps1[0]:.1f}" y1="{ps1[1]:.1f}" x2="{ps1[0]:.1f}" y2="{oy:.1f}" stroke="#8b6f5c" stroke-width="1.1" stroke-dasharray="3,2.5"/>')
    lines.append(f'<line x1="{ps2[0]:.1f}" y1="{ps2[1]:.1f}" x2="{ps2[0]:.1f}" y2="{oy:.1f}" stroke="#8b6f5c" stroke-width="1.1" stroke-dasharray="3,2.5"/>')
    # Curves
    lines.append(f'<path d="{parab_d}" fill="none" stroke="#2d5a6b" stroke-width="2.4"/>')
    lines.append(f'<line x1="{l0_1[0]:.1f}" y1="{l0_1[1]:.1f}" x2="{l0_2[0]:.1f}" y2="{l0_2[1]:.1f}" stroke="#a63426" stroke-width="2.1"/>')
    lines.append(f'<line x1="{l1_1[0]:.1f}" y1="{l1_1[1]:.1f}" x2="{l1_2[0]:.1f}" y2="{l1_2[1]:.1f}" stroke="#a63426" stroke-width="1.7" stroke-dasharray="5,3.5"/>')
    lines.append("</g>")

    # Axis labels
    lines.append(f'<text x="346" y="{oy-6:.1f}" font-size="12" fill="#8b806d" font-style="italic" text-anchor="end">x</text>')
    lines.append(f'<text x="{ox-10:.1f}" y="54" font-size="12" fill="#8b806d" font-style="italic" text-anchor="end">y</text>')

    # Upward shift arrow (+eps)
    sh_x = ox + sx * (-1.18)
    y_bot = oy - sy * (-1.18)
    y_top = oy - sy * (-1.18 + eps)
    lines.append(f'<line x1="{sh_x:.1f}" y1="{y_bot-3:.1f}" x2="{sh_x:.1f}" y2="{y_top+5:.1f}" stroke="#a63426" stroke-width="1.4" marker-end="url(#arr-red)"/>')
    lines.append(f'<text x="{sh_x-8:.1f}" y="{0.5*(y_bot+y_top)+4:.1f}" font-size="12" fill="#a63426" text-anchor="end" {halo}>{t["shift"]}</text>')

    # x-axis ticks: -sqrt(eps) sits above the x-axis (dot ps1 is below the x-axis), +sqrt(eps) below
    lines.append(f'<text x="{ps1[0]:.1f}" y="{oy-7:.1f}" font-size="12" fill="#544b42" text-anchor="middle" {halo}>{t["m_rt"]}</text>')
    lines.append(f'<text x="{ox+9:.1f}" y="{oy+15:.1f}" font-size="11.5" fill="#8b806d" text-anchor="start">0</text>')
    lines.append(f'<text x="{ps2[0]:.1f}" y="{oy+15:.1f}" font-size="12" fill="#544b42" text-anchor="middle" {halo}>{t["p_rt"]}</text>')

    # Dots
    lines.append(f'<circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="8.5" fill="none" stroke="#a63426" stroke-width="1.2" stroke-dasharray="3,2"/>')
    lines.append(f'<circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="4.5" fill="#a63426" stroke="#fffdf4" stroke-width="1.4"/>')
    for px, py in (ps1, ps2):
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.6" fill="#302e28" stroke="#fffdf4" stroke-width="1.5"/>')

    # Curve and callout labels in panel (a)
    lines.append(f'<text x="116" y="74" font-size="13" fill="#2d5a6b" font-weight="600" text-anchor="middle" {halo}>{t["parabola"]}</text>')
    lines.append(f'<text x="92" y="136" font-size="12.5" fill="#a63426" text-anchor="middle" {halo}>{t["line1"]}</text>')
    lines.append(f'<text x="278" y="252" font-size="12.5" fill="#a63426" font-weight="600" text-anchor="middle" {halo}>{t["line0"]}</text>')
    lines.append(f'<text x="210" y="96" font-size="12.5" fill="#302e28" font-weight="600" text-anchor="middle" {halo}>{t["split_a"]}</text>')
    lines.append(f'<line x1="176" y1="103" x2="{ps1[0]+4:.1f}" y2="{ps1[1]-7:.1f}" stroke="#302e28" stroke-width="1" stroke-opacity="0.55"/>')
    lines.append(f'<line x1="232" y1="103" x2="{ps2[0]-3:.1f}" y2="{ps2[1]-7:.1f}" stroke="#302e28" stroke-width="1" stroke-opacity="0.55"/>')

    # === PANEL (b): LOCAL ZOOM AT TANGENCY POINT c ON THE TWO SEXTICS ===
    # Local coords around c = (552, 160), tilted common tangent with slope -0.22 (so it looks general, not axis-aligned!)
    # Along tangent direction s in [-1.5, 1.5], normal offset n:
    #   Curve A (crimson): n_A(s) = 0.20 * s^2 + 0.03 * s^3
    #   Curve B (teal):    n_B(s) = 0.62 * s^2 - 0.04 * s^3
    #   Perturbed B_eps:   n_B(s) - 0.24  -> intersects A at ~s = +-sqrt(0.24/0.42) = +-0.756!
    bx, by = 552.0, 146.0
    ang = -0.18  # gentle tilt of common tangent
    ca, sa = math.cos(ang), math.sin(ang)

    def pt_b(s: float, n: float) -> tuple[float, float]:
        # s along tangent (px), n perpendicular downward (px)
        return bx + s * ca - n * sa, by + s * sa + n * ca

    def n_a(u: float) -> float:
        return 14.0 * u * u + 2.5 * u * u * u

    def n_b(u: float) -> float:
        return 48.0 * u * u - 3.0 * u * u * u

    eps_b = 20.0
    # Solve n_b(u) - eps_b = n_a(u) -> 34 u^2 - 5.5 u^3 = 20 accurately by bisection on [-1.3, 0] and [0, 1.3]
    def bisect_root(lo: float, hi: float) -> float:
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            if (n_b(mid) - eps_b - n_a(mid)) * (n_b(lo) - eps_b - n_a(lo)) <= 0:
                hi = mid
            else:
                lo = mid
        return 0.5 * (lo + hi)

    u_left = bisect_root(-1.3, 0.0)
    u_right = bisect_root(0.0, 1.3)
    pb_c = pt_b(0.0, 0.0)
    pb_1 = pt_b(u_left * 96.0, n_a(u_left))
    pb_2 = pt_b(u_right * 96.0, n_a(u_right))

    def path_b(fn, shift: float = 0.0) -> str:
        pts = [pt_b(u * 96.0, fn(u) - shift) for u in (-1.52 + 3.04 * i / 80 for i in range(81))]
        return "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)

    tan_1, tan_2 = pt_b(-148.0, 0.0), pt_b(148.0, 0.0)

    lines.append('<g clip-path="url(#clip-right)">')
    # Subtle magnifying-glass circle framing the local neighborhood of c
    lines.append(f'<circle cx="{bx:.1f}" cy="{by+16:.1f}" r="110" fill="#fbf8ef" fill-opacity="0.55" stroke="#e2d8c3" stroke-width="1.1" stroke-dasharray="4,3"/>')
    # Common tangent line
    lines.append(f'<line x1="{tan_1[0]:.1f}" y1="{tan_1[1]:.1f}" x2="{tan_2[0]:.1f}" y2="{tan_2[1]:.1f}" stroke="#a63426" stroke-width="1.2" stroke-dasharray="5,4" stroke-opacity="0.75"/>')
    # Curve A (solid crimson), Curve B (solid teal), Perturbed B=eps (dashed teal)
    lines.append(f'<path d="{path_b(n_a)}" fill="none" stroke="#a63426" stroke-width="2.4"/>')
    lines.append(f'<path d="{path_b(n_b)}" fill="none" stroke="#2d5a6b" stroke-width="2.4"/>')
    lines.append(f'<path d="{path_b(n_b, shift=eps_b)}" fill="none" stroke="#2d5a6b" stroke-width="1.7" stroke-dasharray="5,3.5"/>')
    lines.append("</g>")

    # Small perturbation arrow from B=0 up to B=eps at u = 0.0
    ar_x, ar_y1 = pt_b(0.0, 4.0)
    _, ar_y2 = pt_b(0.0, -eps_b + 5.0)
    # Better place shift arrow cleanly at u = 1.08 on right wing
    sh_b1 = pt_b(1.06 * 96.0, n_b(1.06) - 4.0)
    sh_b2 = pt_b(1.06 * 96.0, n_b(1.06) - eps_b + 5.0)
    lines.append(f'<line x1="{sh_b1[0]:.1f}" y1="{sh_b1[1]:.1f}" x2="{sh_b2[0]:.1f}" y2="{sh_b2[1]:.1f}" stroke="#2d5a6b" stroke-width="1.35" marker-end="url(#arr-teal)"/>')

    # Dots at c and the two split intersections
    lines.append(f'<circle cx="{pb_c[0]:.1f}" cy="{pb_c[1]:.1f}" r="8.5" fill="none" stroke="#a63426" stroke-width="1.2" stroke-dasharray="3,2"/>')
    lines.append(f'<circle cx="{pb_c[0]:.1f}" cy="{pb_c[1]:.1f}" r="4.5" fill="#a63426" stroke="#fffdf4" stroke-width="1.4"/>')
    for px, py in (pb_1, pb_2):
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.6" fill="#302e28" stroke="#fffdf4" stroke-width="1.5"/>')

    # Labels inside panel (b)
    lines.append(f'<text x="546" y="76" font-size="12" fill="#a63426" text-anchor="middle" {halo}>{t["ctan"]}</text>')
    lines.append(f'<line x1="564" y1="82" x2="{tan_2[0]-62:.1f}" y2="{tan_2[1]+10:.1f}" stroke="#a63426" stroke-width="1" stroke-opacity="0.5"/>')
    lines.append(f'<text x="{pb_c[0]+2:.1f}" y="{pb_c[1]+26:.1f}" font-size="12.5" fill="#a63426" font-weight="600" text-anchor="middle" {halo}>{t["c_lbl"]}</text>')

    lines.append(f'<text x="434" y="138" font-size="12.5" fill="#a63426" font-weight="600" text-anchor="middle" {halo}>{t["ca"]}</text>')
    lines.append(f'<text x="668" y="232" font-size="12.5" fill="#2d5a6b" font-weight="600" text-anchor="middle" {halo}>{t["cb"]}</text>')
    lines.append(f'<text x="656" y="106" font-size="12" fill="#2d5a6b" text-anchor="middle" {halo}>{t["cb_eps"]}</text>')

    lines.append(f'<text x="552" y="264" font-size="12.5" fill="#302e28" font-weight="600" text-anchor="middle" {halo}>{t["split_b"]}</text>')
    lines.append(f'<line x1="510" y1="250" x2="{pb_1[0]+3:.1f}" y2="{pb_1[1]+7:.1f}" stroke="#302e28" stroke-width="1" stroke-opacity="0.5"/>')
    lines.append(f'<line x1="594" y1="250" x2="{pb_2[0]-3:.1f}" y2="{pb_2[1]+7:.1f}" stroke="#302e28" stroke-width="1" stroke-opacity="0.5"/>')

    lines.append("</svg>\n")
    return "\n".join(lines)
