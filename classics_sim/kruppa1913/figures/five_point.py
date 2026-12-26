"""3D-projected schematic of the five-point relative pose problem."""

from __future__ import annotations

import numpy as np

LABELS = {
    "zh": {
        "aria": "五点问题示意图：两台已知内参的相机拍摄空间中的五个点",
        "points": "空间中的 5 个点",
        "img1": '第一张照片 <tspan font-style="italic">I</tspan><tspan dy="2" font-size="10.5">1</tspan>',
        "img2": '第二张照片 <tspan font-style="italic">I</tspan><tspan dy="2" font-size="10.5">2</tspan>',
        "cam1": '光心 <tspan font-style="italic">O</tspan><tspan dy="3" font-size="11">1</tspan>',
        "cam2": '光心 <tspan font-style="italic">O</tspan><tspan dy="3" font-size="11">2</tspan>',
        "ep1": '核点 <tspan font-style="italic">x</tspan>',
        "ep2": '核点 <tspan font-style="italic">x′</tspan>',
        "baseline": '基线 <tspan font-style="italic">O</tspan><tspan dy="2" font-size="10">1</tspan><tspan dy="-2" font-style="italic">O</tspan><tspan dy="2" font-size="10">2</tspan>',
        "motion": '待求：相对旋转 <tspan font-style="italic">R</tspan> 与平移方向 <tspan font-style="italic">t</tspan>',
    },
    "en": {
        "aria": "Schematic of the five-point relative pose problem with two calibrated cameras",
        "points": "Five 3D points",
        "img1": 'Image <tspan font-style="italic">I</tspan><tspan dy="2" font-size="10.5">1</tspan>',
        "img2": 'Image <tspan font-style="italic">I</tspan><tspan dy="2" font-size="10.5">2</tspan>',
        "cam1": 'Camera <tspan font-style="italic">O</tspan><tspan dy="3" font-size="11">1</tspan>',
        "cam2": 'Camera <tspan font-style="italic">O</tspan><tspan dy="3" font-size="11">2</tspan>',
        "ep1": 'epipole <tspan font-style="italic">x</tspan>',
        "ep2": 'epipole <tspan font-style="italic">x′</tspan>',
        "baseline": 'baseline <tspan font-style="italic">O</tspan><tspan dy="2" font-size="10">1</tspan><tspan dy="-2" font-style="italic">O</tspan><tspan dy="2" font-size="10">2</tspan>',
        "motion": 'Unknown: relative rotation <tspan font-style="italic">R</tspan> and translation direction <tspan font-style="italic">t</tspan>',
    },
}


def _cam_basis(pos: np.ndarray, target: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    up = np.array([0.0, 1.0, 0.0])
    forward = target - pos
    forward = forward / np.linalg.norm(forward)
    right = np.cross(forward, up)
    right = right / np.linalg.norm(right)
    true_up = np.cross(right, forward)
    return right, true_up, forward


def _intersect_plane(origin: np.ndarray, point: np.ndarray, cam_z: np.ndarray, focal: float) -> np.ndarray:
    direction = point - origin
    return origin + (focal / np.dot(direction, cam_z)) * direction


def _local_uv(
    point: np.ndarray,
    cam_origin: np.ndarray,
    cx: np.ndarray,
    cy: np.ndarray,
    cz: np.ndarray,
    focal: float,
) -> tuple[float, float]:
    vec = point - (cam_origin + focal * cz)
    return float(np.dot(vec, cx)), float(np.dot(vec, cy))


def _plane_corners(
    cam_origin: np.ndarray,
    cx: np.ndarray,
    cy: np.ndarray,
    cz: np.ndarray,
    focal: float,
    umin: float,
    umax: float,
    vmin: float,
    vmax: float,
) -> list[np.ndarray]:
    center = cam_origin + focal * cz
    return [
        center + umin * cx + vmax * cy,
        center + umax * cx + vmax * cy,
        center + umax * cx + vmin * cy,
        center + umin * cx + vmin * cy,
    ]


def _fmt_pts(points: list[np.ndarray]) -> str:
    return " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in points)


def render(lang: str = "zh") -> str:
    """Return a compact, 3D-projected SVG diagram of the five-point problem."""
    if lang not in LABELS:
        raise ValueError(f"unsupported lang: {lang!r}")
    txt = LABELS[lang]

    # Compact 3D layout: two converging cameras + 5 points sitting close above the planes.
    o1 = np.array([-3.10, -0.62, 1.95])
    o2 = np.array([3.10, -0.54, 1.72])
    x1, y1, z1 = _cam_basis(o1, np.array([-0.25, 0.36, -0.80]))
    x2, y2, z2 = _cam_basis(o2, np.array([0.25, 0.36, -0.80]))

    pts3d = {
        "A": np.array([-1.32, 1.48, -1.25]),
        "B": np.array([0.02, 1.72, 0.45]),
        "C": np.array([1.35, 1.44, -1.15]),
        "D": np.array([-0.68, 0.78, 0.60]),
        "E": np.array([0.82, 0.75, -1.00]),
    }
    f1 = f2 = 1.50

    e1_3d = _intersect_plane(o1, o2, z1, f1)
    e2_3d = _intersect_plane(o2, o1, z2, f2)

    img1_3d, img2_3d = {}, {}
    u1s, v1s, u2s, v2s = [], [], [], []
    for k, pt in pts3d.items():
        p1, p2 = _intersect_plane(o1, pt, z1, f1), _intersect_plane(o2, pt, z2, f2)
        img1_3d[k], img2_3d[k] = p1, p2
        u, v = _local_uv(p1, o1, x1, y1, z1, f1)
        u1s.append(u)
        v1s.append(v)
        u, v = _local_uv(p2, o2, x2, y2, z2, f2)
        u2s.append(u)
        v2s.append(v)
    for pt, cam, xs, ys, zs, f, us, vs in (
        (e1_3d, o1, x1, y1, z1, f1, u1s, v1s),
        (e2_3d, o2, x2, y2, z2, f2, u2s, v2s),
    ):
        u, v = _local_uv(pt, cam, xs, ys, zs, f)
        us.append(u)
        vs.append(v)

    pad_u, pad_v = 0.25, 0.22
    c1_3d = _plane_corners(o1, x1, y1, z1, f1, min(u1s) - pad_u, max(u1s) + pad_u, min(v1s) - pad_v, max(v1s) + pad_v)
    c2_3d = _plane_corners(o2, x2, y2, z2, f2, min(u2s) - pad_u, max(u2s) + pad_u, min(v2s) - pad_v, max(v2s) + pad_v)

    v_pos = np.array([0.0, 1.35, 11.4])
    vx, vy, vz = _cam_basis(v_pos, np.array([0.0, 0.28, 0.0]))

    def proj(pt: np.ndarray) -> np.ndarray:
        d = pt - v_pos
        zc = np.dot(d, vz)
        return np.array([370.0 + (np.dot(d, vx) / zc) * 1005.0, 198.0 - (np.dot(d, vy) / zc) * 1005.0])

    po1, po2 = proj(o1), proj(o2)
    pe1, pe2 = proj(e1_3d), proj(e2_3d)
    pc1, pc2 = [proj(p) for p in c1_3d], [proj(p) for p in c2_3d]
    p3 = {k: proj(v) for k, v in pts3d.items()}
    pi1 = {k: proj(v) for k, v in img1_3d.items()}
    pi2 = {k: proj(v) for k, v in img2_3d.items()}

    halo_ivory = 'paint-order="stroke" stroke="#fffdf4" stroke-width="3.2"'
    halo_bg = 'paint-order="stroke" stroke="#fbf8ef" stroke-width="3.5"'
    w, h = 740, 382

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{txt["aria"]}" '
        'font-family="Georgia,Songti SC,STSong,Noto Serif CJK SC,serif" '
        'stroke-linejoin="round" stroke-linecap="round">',
        "<defs>",
        '  <marker id="arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" '
        'orient="auto-start-reverse"><path d="M1 1.5 L8.5 5 L1 8.5 z" fill="#a63426"/></marker>',
        "</defs>",
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fbf8ef"/>',
    ]

    # 1. Rays behind image planes
    for k in pts3d:
        lines.append(f'<line x1="{po1[0]:.1f}" y1="{po1[1]:.1f}" x2="{pi1[k][0]:.1f}" y2="{pi1[k][1]:.1f}" stroke="#2d5a6b" stroke-width="1.15" stroke-opacity="0.45"/>')
        lines.append(f'<line x1="{po2[0]:.1f}" y1="{po2[1]:.1f}" x2="{pi2[k][0]:.1f}" y2="{pi2[k][1]:.1f}" stroke="#2d5a6b" stroke-width="1.15" stroke-opacity="0.45"/>')
    lines.append(f'<line x1="{po1[0]:.1f}" y1="{po1[1]:.1f}" x2="{pe1[0]:.1f}" y2="{pe1[1]:.1f}" stroke="#a63426" stroke-width="1.8" stroke-dasharray="5,4"/>')
    lines.append(f'<line x1="{po2[0]:.1f}" y1="{po2[1]:.1f}" x2="{pe2[0]:.1f}" y2="{pe2[1]:.1f}" stroke="#a63426" stroke-width="1.8" stroke-dasharray="5,4"/>')

    # 2. Image planes
    lines.append(f'<polygon points="{_fmt_pts(pc1)}" fill="#fffdf4" fill-opacity="0.92" stroke="#302e28" stroke-width="1.6"/>')
    lines.append(f'<polygon points="{_fmt_pts(pc2)}" fill="#fffdf4" fill-opacity="0.92" stroke="#302e28" stroke-width="1.6"/>')

    # 3. Rays in front of image planes
    for k in pts3d:
        lines.append(f'<line x1="{pi1[k][0]:.1f}" y1="{pi1[k][1]:.1f}" x2="{p3[k][0]:.1f}" y2="{p3[k][1]:.1f}" stroke="#2d5a6b" stroke-width="1.05" stroke-opacity="0.33" stroke-dasharray="4,3"/>')
        lines.append(f'<line x1="{pi2[k][0]:.1f}" y1="{pi2[k][1]:.1f}" x2="{p3[k][0]:.1f}" y2="{p3[k][1]:.1f}" stroke="#2d5a6b" stroke-width="1.05" stroke-opacity="0.33" stroke-dasharray="4,3"/>')
    lines.append(f'<line x1="{pe1[0]:.1f}" y1="{pe1[1]:.1f}" x2="{pe2[0]:.1f}" y2="{pe2[1]:.1f}" stroke="#a63426" stroke-width="2.0"/>')

    # 4. Projected image points
    lbl_off_1 = {"A": (2, -10), "B": (-13, 3), "C": (13, -1), "D": (-13, 5), "E": (13, 5)}
    lbl_off_2 = {"A": (-12, -5), "B": (13, 2), "C": (-3, -10), "D": (-13, 6), "E": (2, 16)}
    for k in pts3d:
        p1, p2 = pi1[k], pi2[k]
        lines.append(f'<circle cx="{p1[0]:.1f}" cy="{p1[1]:.1f}" r="3.4" fill="#2d5a6b" stroke="#fffdf4" stroke-width="1.2"/>')
        lines.append(f'<circle cx="{p2[0]:.1f}" cy="{p2[1]:.1f}" r="3.4" fill="#2d5a6b" stroke="#fffdf4" stroke-width="1.2"/>')
        dx1, dy1 = lbl_off_1[k]
        dx2, dy2 = lbl_off_2[k]
        lines.append(f'<text x="{p1[0]+dx1:.1f}" y="{p1[1]+dy1:.1f}" font-size="14" fill="#2d5a6b" font-style="italic" text-anchor="middle" {halo_ivory}>{k.lower()}</text>')
        lines.append(f'<text x="{p2[0]+dx2:.1f}" y="{p2[1]+dy2:.1f}" font-size="14" fill="#2d5a6b" font-style="italic" text-anchor="middle" {halo_ivory}>{k.lower()}′</text>')

    # 5. Epipoles
    ep_dx = 30 if lang == "en" else 25
    lines.append(f'<circle cx="{pe1[0]:.1f}" cy="{pe1[1]:.1f}" r="4.5" fill="#a63426" stroke="#fffdf4" stroke-width="1.5"/>')
    lines.append(f'<circle cx="{pe2[0]:.1f}" cy="{pe2[1]:.1f}" r="4.5" fill="#a63426" stroke="#fffdf4" stroke-width="1.5"/>')
    lines.append(f'<text x="{pe1[0]-ep_dx:.1f}" y="{pe1[1]-10:.1f}" font-size="13.5" fill="#a63426" font-weight="600" text-anchor="middle" {halo_ivory}>{txt["ep1"]}</text>')
    lines.append(f'<text x="{pe2[0]+ep_dx:.1f}" y="{pe2[1]-10:.1f}" font-size="13.5" fill="#a63426" font-weight="600" text-anchor="middle" {halo_ivory}>{txt["ep2"]}</text>')

    # 6. 3D points
    lbl_off_3 = {"A": (-14, -6), "B": (0, -12), "C": (15, -6), "D": (-16, 4), "E": (16, 4)}
    for k, pt in p3.items():
        lines.append(f'<circle cx="{pt[0]:.1f}" cy="{pt[1]:.1f}" r="4.5" fill="#302e28" stroke="#fbf8ef" stroke-width="1.4"/>')
        dx, dy = lbl_off_3[k]
        lines.append(f'<text x="{pt[0]+dx:.1f}" y="{pt[1]+dy:.1f}" font-size="15" fill="#302e28" font-style="italic" font-weight="600" text-anchor="middle" {halo_bg}>{k}</text>')

    # 7. Camera centers
    lines.append(f'<circle cx="{po1[0]:.1f}" cy="{po1[1]:.1f}" r="5.3" fill="#302e28" stroke="#fbf8ef" stroke-width="1.5"/>')
    lines.append(f'<circle cx="{po2[0]:.1f}" cy="{po2[1]:.1f}" r="5.3" fill="#302e28" stroke="#fbf8ef" stroke-width="1.5"/>')
    lines.append(f'<text x="{po1[0]+4:.1f}" y="{po1[1]+22:.1f}" font-size="14.5" fill="#302e28" text-anchor="middle">{txt["cam1"]}</text>')
    lines.append(f'<text x="{po2[0]-4:.1f}" y="{po2[1]+22:.1f}" font-size="14.5" fill="#302e28" text-anchor="middle">{txt["cam2"]}</text>')

    # 8. Compact motion arc right underneath the planes
    mid = 0.5 * (po1 + po2)
    low_y = max(pc1[2][1], pc2[3][1])
    lines.append(f'<path d="M {po1[0]+54:.1f} {po1[1]+16:.1f} Q {mid[0]:.1f} {low_y+26:.1f} {po2[0]-54:.1f} {po2[1]+16:.1f}" fill="none" stroke="#a63426" stroke-width="1.8" marker-end="url(#arr-red)"/>')
    lines.append(f'<text x="{mid[0]:.1f}" y="{low_y+36:.1f}" font-size="14.5" fill="#a63426" text-anchor="middle">{txt["motion"]}</text>')

    # 9. Titles
    lines.append(f'<text x="{w/2:.0f}" y="26" font-size="15.5" fill="#302e28" font-weight="600" text-anchor="middle">{txt["points"]}</text>')
    lines.append(f'<text x="{0.5*(pc1[0][0]+pc1[1][0])-8:.1f}" y="{min(pc1[0][1],pc1[1][1])-10:.1f}" font-size="14.5" fill="#302e28" font-weight="600" text-anchor="middle">{txt["img1"]}</text>')
    lines.append(f'<text x="{0.5*(pc2[0][0]+pc2[1][0])+8:.1f}" y="{min(pc2[0][1],pc2[1][1])-10:.1f}" font-size="14.5" fill="#302e28" font-weight="600" text-anchor="middle">{txt["img2"]}</text>')

    mid_e = 0.5 * (pe1 + pe2)
    lines.append(f'<text x="{mid_e[0]:.1f}" y="{mid_e[1]-9:.1f}" font-size="13.5" fill="#a63426" text-anchor="middle" {halo_bg}>{txt["baseline"]}</text>')
    lines.append("</svg>\n")
    return "\n".join(lines)
