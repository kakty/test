# Point Cloud Visualization and Analysis

这是一个用于点云可视化和分析的Python项目。项目使用Tkinter创建GUI界面，支持从CSV文件读取数据，进行数据处理、滤波、降采样、可视化和粗糙度计算。

## 功能特性

- **数据处理**: 从CSV文件读取网格数据，转换为点云。
- **滤波**: 对Z轴数据应用高斯滤波。
- **降采样**: 使用体素降采样减少点云密度。
- **可视化**: 使用Open3D进行3D点云可视化，按高度着色。
- **粗糙度计算**: 计算表面粗糙度参数Sa。

## 安装依赖

确保安装了Python 3.7+。

安装所需包：

```bash
pip install -r requirements.txt
```

## 使用方法

1. 运行主程序：
   ```bash
   python main.py
   ```

2. 在GUI中选择要启用的功能：
   - Dataprocesse: 数据处理（默认开启）
   - Downsample Point Cloud: 降采样
   - Gaussian Filter (Z): 高斯滤波
   - Visualize (Open3D): 可视化（默认开启）
   - Calculate Sa: 粗糙度计算

3. 点击"Run"按钮执行处理。

## 文件结构

- `main.py`: 主程序，GUI界面。
- `data_processing.py`: 数据读取和转换。
- `filtering.py`: 滤波功能。
- `downsampling.py`: 降采样功能。
- `visualization.py`: 可视化功能。
- `roughness.py`: 粗糙度计算。
- `grid_to_pointcloud.py`: 网格到点云转换（可能已集成到data_processing）。
- `A1-S1-1.csv`: 示例数据文件。

## 依赖包

- open3d: 3D数据处理和可视化。
- numpy: 数值计算。
- scipy: 科学计算（用于滤波）。
- matplotlib: 绘图（用于颜色映射）。
- tkinter: GUI（Python内置）。

## 许可证

[MIT License](LICENSE) 或根据需要添加许可证。

## 贡献

欢迎提交问题和拉取请求。