# dataprocessing/grid_to_pointcloud.py
import numpy as np

def grid_to_points(Z, dx=1.0, dy=1.0):
    nx, ny = Z.shape
    x = np.arange(nx) * dx
    y = np.arange(ny) * dy
    X, Y = np.meshgrid(x, y, indexing='ij')
    points = np.column_stack((X.ravel(), Y.ravel(), Z.ravel()))
    return points


