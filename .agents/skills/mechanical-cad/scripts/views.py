"""Headless diagnostic image from tessellated B-Reps."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np


def packet(rows, path):
    fig = plt.figure(figsize=(10, 3 * len(rows)))
    for i, (name, views) in enumerate(rows):
        for j, (title, shapes) in enumerate(views):
            ax = fig.add_subplot(len(rows), 3, 3 * i + j + 1, projection="3d")
            for index, shape in enumerate(shapes):
                color = ["#4987a8", "#efa253"][index % 2]
                vertices, triangles = shape.tessellate(0.04, 0.18)
                pts = np.array([list(v) for v in vertices])
                ax.add_collection3d(
                    Poly3DCollection(pts[triangles], facecolors=color, shade=True)
                )
                ax.auto_scale_xyz(*pts.T, had_data=len(ax.collections) > 1)
            ax.set_box_aspect(
                [abs(b - a) for a, b in (ax.get_xlim(), ax.get_ylim(), ax.get_zlim())]
            )
            ax.set_proj_type("ortho")
            ax.view_init(28, -62)
            ax.set_axis_off()
            ax.set_title(name + " · " + title, fontsize=10)
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
