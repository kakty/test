import tkinter as tk
from tkinter import messagebox
import os
import open3d as o3d
from tkinter import ttk
from tkinter import font

import data_processing
import filtering
import roughness
import downsampling
import visualization
import threading

class App:
    """
    点云处理 GUI 主程序
    所有功能通过复选框开启/关闭
    """
    def __init__(self, root):
        self.root = root
        self.root.title("Point Cloud Processor")

        # ===== 功能开关 =====
        self.Dataprocesse = tk.BooleanVar(value=True)
        self.downsample_var = tk.BooleanVar()
        self.filter_var = tk.BooleanVar()
        self.visualize_var = tk.BooleanVar(value=True)
        self.roughness_var = tk.BooleanVar()



        # ===== 复选框 =====
        self.root.title("Point Cloud Processor")
        self.root.geometry("450x350")  # 初始大小
        self.root.resizable(True, True)  # 允许手动调整大小

        tk.Checkbutton(root, text="Dataprocesse", variable=self.Dataprocesse).pack(anchor="w")
        tk.Checkbutton(root, text="Downsample Point Cloud", variable=self.downsample_var).pack(anchor="w")
        tk.Checkbutton(root, text="Gaussian Filter (Z)", variable=self.filter_var).pack(anchor="w")
        tk.Checkbutton(root, text="Visualize (Open3D)", variable=self.visualize_var).pack(anchor="w")
        tk.Checkbutton(root, text="Calculate Sa", variable=self.roughness_var).pack(anchor="w")

        # ===== 运行按钮 =====
        tk.Button(root, text="Run", command=self.run, width=20).pack(pady=10)

    def run(self):
        csv_file = "A1-S1-1.csv"

        tk.Tk.mainloop()


        if not os.path.exists(csv_file):
            messagebox.showerror("Error", f"File not found:\n{csv_file}")
            return

        # ======================
        # 1. CSV → Z 网格
        # 2. Z → 点云
        # ======================
        if self.Dataprocesse.get():
            points, Z = data_processing.read_and_convert(csv_file, dx=1.0, dy=1.0)
            points = data_processing.grid_to_points(Z)
            pcd = o3d.geometry.PointCloud()
            pcd.points = o3d.utility.Vector3dVector(points)

        # ======================
        # 3. 滤波（Z 域）
        # ======================
        if self.filter_var.get():
            Z = filtering.gaussian(Z, sigma=2.0)

        # ======================
        # 4. 降采样（点云）
        # ======================
        if self.downsample_var.get():
            pcd = downsampling.voxel_downsample(pcd, voxel_size=2.0)

        # ======================
        # 5. 上色 + 显示
        # ======================
        if self.visualize_var.get():
            visualization.color_by_height(pcd)
            # 使用子线程显示点云，避免 Tkinter 窗口被阻塞收缩
            threading.Thread(target=lambda: visualization.show_pointcloud(pcd, title="A1-S1-1")).start()
        # ======================
        # 6. 粗糙度（Z 域）
        # ======================
        if self.roughness_var.get():
            sa = roughness.Sa(Z)
            messagebox.showinfo("Roughness Result", f"Sa = {sa:.6f}")

        # ======================


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
