# visualization/open3d_viewer.py
import matplotlib.cm as cm
import open3d as o3d
import numpy as np

def show_pointcloud(pcd, title="Open3D Viewer"):
    o3d.visualization.draw_geometries(
        [pcd],
        window_name=title,
        width=1000,
        height=800
    )
def color_by_height(pcd, cmap_name="viridis"):
    points = np.asarray(pcd.points)
    z = points[:, 2]
    z_norm = (z - z.min()) / (np.ptp(z) + 1e-12)
    colors = cm.get_cmap(cmap_name)(z_norm)[:, :3]
    pcd.colors = o3d.utility.Vector3dVector(colors)