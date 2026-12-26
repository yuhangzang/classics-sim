"""Data-driven sign-alternation & 10-real-root isolation plot for Section 6
(Faugeras & Maybank 1990, Table 1 decic P(t)).
"""

from __future__ import annotations

import math

# Exact rational sample points and exact real roots of Faugeras & Maybank (1990) Table 1 decic P(t).
SAMPLES = [
    (-6.0, "−6", 1),
    (-1.0, "−1", -1),
    (0.0, "0", 1),
    (0.1, "1/10", -1),
    (0.5, "1/2", 1),
    (1.0, "1", -1),
    (1.2, "6/5", 1),
    (2.0, "2", -1),
    (4.0, "4", 1),
    (6.0, "6", -1),
    (11.0, "11", 1),
]

REAL_ROOTS = [
    -5.2483,
    -0.0843,
    0.0720,
    0.1307,
    0.9828,
    1.1147,
    1.3168,
    3.1602,
    5.5654,
    10.4416,
]

LABELS = {
    "zh": {
        "aria": "1990 年表 1 十次多项式在 11 个有理采样点处正负号严格交替，在 10 个区间内各自锁定一个互异实根",
        "title": "1990 年表 1 十次式 P(t)：11 个有理数符号交替锁定全部 10 个实根",
        "pos": "P(t) &gt; 0（正）",
        "neg": "P(t) &lt; 0（负）",
        "root": "实根",
        "axis": "采样点 t（分段线性刻度）",
        "note": "每跨一个区间必变号一次：10 个区间恰含全部 10 个互异实根",
    },
    "en": {
        "aria": "Sign alternation of the 1990 Table 1 decic P(t) at 11 rational samples, isolating all 10 distinct real roots",
        "title": "1990 Table 1 decic P(t): 11 sign changes isolate all 10 real roots",
        "pos": "P(t) &gt; 0",
        "neg": "P(t) &lt; 0",
        "root": "real root",
        "axis": "sample points t (piecewise-linear scale)",
        "note": "Each sign change forces a root: 10 disjoint intervals capture all 10 real roots",
    },
}


def render(lang: str = "zh") -> str:
    if lang not in LABELS:
        raise ValueError(f"unsupported lang: {lang!r}")
    t = LABELS[lang]

    w, h = 740, 272
    x_left, x_right = 46.0, 694.0
    y_axis = 136.0
    amp = 46.0
    halo = 'paint-order="stroke" stroke="#fffdf4" stroke-width="4.4"'

    # Piecewise-linear mapping so each of the 10 intervals [s_i, s_{i+1}] has equal visual width!
    n_int = len(SAMPLES) - 1
    dx = (x_right - x_left) / n_int
    xs = [x_left + i * dx for i in range(len(SAMPLES))]

    # Map each real root inside its interval (clamped gently to [0.22, 0.78] so labels never collide with endpoints)
    root_xs = []
    for i, r in enumerate(REAL_ROOTS):
        s0, _, _ = SAMPLES[i]
        s1, _, _ = SAMPLES[i + 1]
        frac = (r - s0) / (s1 - s0)
        frac_vis = 0.24 + 0.52 * frac
        root_xs.append(xs[i] + frac_vis * dx)

    # Build smooth cosine-like wave passing exactly through (xs[i], y_axis - sgn * amp)
    # and crossing y_axis exactly at root_xs[i]!
    wave_pts = []
    for i in range(n_int):
        x0, x1, xr = xs[i], xs[i + 1], root_xs[i]
        y0 = y_axis - SAMPLES[i][2] * amp
        y1 = y_axis - SAMPLES[i + 1][2] * amp
        # Two smooth quarter-cosine segments: [x0, xr] from y0 to y_axis, [xr, x1] from y_axis to y1
        for k in range(16):
            u = k / 16.0
            px = x0 + (xr - x0) * u
            py = y_axis + (y0 - y_axis) * math.cos(0.5 * math.pi * u)
            wave_pts.append((px, py))
        for k in range(16):
            u = k / 16.0
            px = xr + (x1 - xr) * u
            py = y_axis + (y1 - y_axis) * math.sin(0.5 * math.pi * u)
            wave_pts.append((px, py))
    wave_pts.append((xs[-1], y_axis - SAMPLES[-1][2] * amp))
    wave_d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in wave_pts)

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{t["aria"]}" '
        'font-family="Georgia,Songti SC,STSong,Noto Serif CJK SC,serif" '
        'stroke-linejoin="round" stroke-linecap="round">',
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fbf8ef"/>',
        f'<text x="{w/2:.0f}" y="24" font-size="14.5" fill="#302e28" font-weight="600" text-anchor="middle">{t["title"]}</text>',
        '<rect x="18" y="38" width="704" height="202" rx="4" fill="#fffdf4" stroke="#cfc5b0" stroke-width="1.3"/>',
        # Soft positive/negative bands
        f'<rect x="20" y="40" width="700" height="{y_axis-40:.1f}" fill="#f9ece6" fill-opacity="0.32"/>',
        f'<rect x="20" y="{y_axis:.1f}" width="700" height="{240-y_axis:.1f}" fill="#e6f0ef" fill-opacity="0.36"/>',
        # Vertical guides at the 11 rational sample points
    ]

    for i, (val, lbl, sgn) in enumerate(SAMPLES):
        x = xs[i]
        lines.append(f'<line x1="{x:.1f}" y1="60" x2="{x:.1f}" y2="212" stroke="#dfd5bf" stroke-width="1" stroke-dasharray="3,3"/>')

    # Horizontal t-axis
    lines.append(f'<line x1="28" y1="{y_axis:.1f}" x2="712" y2="{y_axis:.1f}" stroke="#302e28" stroke-width="1.4"/>')

    # Smooth sign-alternating curve
    lines.append(f'<path d="{wave_d}" fill="none" stroke="#544b42" stroke-width="2.0"/>')

    # 11 sample dots + sign badges + rational labels at bottom
    for i, (val, lbl, sgn) in enumerate(SAMPLES):
        x = xs[i]
        y = y_axis - sgn * amp
        col = "#a63426" if sgn > 0 else "#2d5a6b"
        sign_txt = "+" if sgn > 0 else "−"
        sy_lbl = y - 12 if sgn > 0 else y + 18
        lines.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.8" fill="{col}" stroke="#fffdf4" stroke-width="1.4"/>')
        lines.append(f'<text x="{x:.1f}" y="{sy_lbl:.1f}" font-size="14" fill="{col}" font-weight="700" text-anchor="middle" {halo}>{sign_txt}</text>')
        lines.append(f'<text x="{x:.1f}" y="229" font-size="12" fill="#302e28" font-weight="600" text-anchor="middle">{lbl}</text>')

    # 10 real root markers on the axis (place each label in the empty quadrant relative to the curve slope)
    for i, (rx, rval) in enumerate(zip(root_xs, REAL_ROOTS)):
        lines.append(f'<circle cx="{rx:.1f}" cy="{y_axis:.1f}" r="4.0" fill="#302e28" stroke="#fffdf4" stroke-width="1.3"/>')
        rx_txt = rx - 6.0
        ry_txt = y_axis + 17.5 if i % 2 == 0 else y_axis - 9.5
        r_str = f"{rval:.2f}".replace("-", "−")
        lines.append(f'<text x="{rx_txt:.1f}" y="{ry_txt:.1f}" font-size="10.5" fill="#544b42" text-anchor="middle" {halo}>{r_str}</text>')

    # Compact legend top-right inside card
    if lang == "zh":
        leg = [(462, t["pos"], "#a63426"), (566, t["neg"], "#2d5a6b"), (662, t["root"], "#302e28")]
    else:
        leg = [(484, t["pos"], "#a63426"), (564, t["neg"], "#2d5a6b"), (640, t["root"], "#302e28")]
    for lx, ltxt, lcol in leg:
        lines.append(f'<circle cx="{lx}" cy="54" r="4.0" fill="{lcol}"/>')
        lines.append(f'<text x="{lx+9}" y="58" font-size="11.5" fill="{lcol}" font-weight="600" text-anchor="start">{ltxt}</text>')

    # Bottom note
    lines.append(f'<text x="{w/2:.0f}" y="261" font-size="13" fill="#544b42" text-anchor="middle">{t["note"]}</text>')
    lines.append("</svg>\n")
    return "\n".join(lines)
