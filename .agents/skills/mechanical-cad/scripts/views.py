"""Orthographic views of Z-axis mechanisms, with cuts facing the camera."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
import build123d as b

CAMERAS = {
    "front": (0, -90),
    "top": (90, -90),
    "side": (0, 0),
    "isometric": (35.26438968, -45),
}


def review_views(
    parts, cameras=("isometric",), longitudinal=0, transverse=None, explode=None
):
    """Return title, camera and (shape, original color) pairs for each panel."""
    palette = plt.get_cmap("tab10").colors
    components = [
        (p, tuple(p.color)[:3] if p.color else palette[i % 10])
        for i, p in enumerate(parts)
    ]
    views = [(camera.title(), camera, components) for camera in cameras]
    for title, camera, offset, plane in [
        ("Longitudinal Y", "front", longitudinal, b.Plane.XZ),
        ("Transverse Z", "top", transverse, b.Plane.XY),
    ]:
        if offset is None:
            continue
        cut = plane.offset(-offset if camera == "front" else offset)
        pieces = []
        for part, color in components:
            result = b.section(part, section_by=cut)
            if result and result.faces():
                pieces.append((result, color))
        if not pieces:
            raise ValueError("empty section")
        views.append((f"{title} = {offset:g} mm", camera, pieces))
    if explode is not None:
        views.append(
            (
                "Exploded",
                "isometric",
                [
                    (b.Pos(0, 0, i * explode) * p, color)
                    for i, (p, color) in enumerate(components)
                ],
            )
        )
    return views


def packet(rows, path):
    cols = max(len(views) for _, views in rows)
    fig = plt.figure(figsize=(3.2 * cols, 3 * len(rows)))
    for i, (name, views) in enumerate(rows):
        for j, (title, camera, components) in enumerate(views):
            ax = fig.add_subplot(len(rows), cols, cols * i + j + 1, projection="3d")
            elevation, azimuth = np.radians(CAMERAS[camera])
            eye = [
                np.cos(elevation) * np.cos(azimuth),
                np.cos(elevation) * np.sin(azimuth),
                np.sin(elevation),
            ]
            faces, colors = [], []
            for shape, color in components:
                vertices, triangles = shape.tessellate(0.04, 0.18)
                tris = np.array([list(v) for v in vertices])[triangles]
                if shape.solids():
                    # Cull rear triangles of closed solids before painter sorting.
                    normals = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
                    tris = tris[normals @ eye > 0]
                faces.append(tris)
                colors.extend([color] * len(tris))
            # One depth sort across all components avoids painting a rear part on top.
            mesh = np.concatenate(faces)
            ax.add_collection3d(
                Poly3DCollection(mesh, facecolors=colors, shade=True, antialiased=False)
            )
            ax.auto_scale_xyz(*mesh.reshape(-1, 3).T)
            ax.set_box_aspect(
                [abs(b - a) for a, b in (ax.get_xlim(), ax.get_ylim(), ax.get_zlim())]
            )
            ax.set_proj_type("ortho")
            ax.view_init(*CAMERAS[camera])
            ax.set_axis_off()
            ax.set_title(name + " · " + title, fontsize=9)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
