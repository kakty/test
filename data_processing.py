# dataprocessing/data_processing.py
import csv
import numpy as np


def read_and_convert(csv_file, dx=1.0, dy=1.0, numeric_ratio=0.8):
    """
    读取 CSV 文件，自动跳过说明行，并将网格 Z 转换为点云 (x,y,z)。

    参数:
        csv_file: str, CSV 文件路径
        dx, dy: float, 网格步距
        numeric_ratio: float, 判定数据行的数值比例

    返回:
        points: np.ndarray, N x 3 点云坐标
        Z: np.ndarray, 原始网格 Z 矩阵
    """
    # ===== 读取 CSV，去掉说明行 =====
    data_rows = []
    start_found = False
    with open(csv_file, 'r', encoding='utf-8', errors='ignore') as f:
        reader = csv.reader(f)
        for row in reader:
            row_clean = [c.strip() for c in row if c.strip()]
            if not row_clean:
                continue

            nums = []
            cnt = 0
            for c in row_clean:
                try:
                    nums.append(float(c))
                    cnt += 1
                except ValueError:
                    pass

            if cnt / len(row_clean) >= numeric_ratio:
                start_found = True
                data_rows.append(nums)
            else:
                if start_found:
                    break

    if len(data_rows) == 0:
        raise RuntimeError("No numeric data detected in CSV.")

    # ===== 统一列数 =====
    min_len = min(len(r) for r in data_rows)
    Z = np.array([r[:min_len] for r in data_rows], dtype=float)

    # ===== Z → 点云 (x,y,z) =====
    nx, ny = Z.shape
    x = np.arange(nx) * dx
    y = np.arange(ny) * dy
    X, Y = np.meshgrid(x, y, indexing='ij')
    points = np.column_stack((X.ravel(), Y.ravel(), Z.ravel()))

    return points, Z

def grid_to_points(Z, dx=1.0, dy=1.0):
    nx, ny = Z.shape
    x = np.arange(nx) * dx
    y = np.arange(ny) * dy
    X, Y = np.meshgrid(x, y, indexing='ij')
    points = np.column_stack((X.ravel(), Y.ravel(), Z.ravel()))
    return points