# 基于三维Navier-Stokes方程的无人机系统风险-事故预警可视化平台

## 项目概述

本项目旨在开发一个基于Qt的可视化终端，用于展示和分析基于三维Navier-Stokes方程的无人机系统风险-事故预警数据。平台将实时计算和渲染流体动力学数据，为无人机系统的安全运行提供直观的可视化支持。

## 技术栈

- **前端框架**: Qt 5.15+ (使用Qt Widgets或Qt Quick)
- **编程语言**: C++/Python
- **可视化库**: VTK/OpenGL
- **数学库**: Eigen/NumPy
- **打包工具**: PyInstaller (Python版本) 或 Qt Installer Framework (C++版本)

## 开发方案

### 1. 系统架构

- **界面层**: Qt UI组件，负责用户交互和数据展示
- **数据处理层**: 处理Navier-Stokes方程计算结果和PINN输出
- **渲染层**: 3D可视化渲染，展示流体场和风险区域
- **通信层**: 与PINN模型的接口，获取计算结果

### 2. 功能模块

#### 2.1 主界面
- 3D可视化区域：展示流体场分布、无人机位置和风险区域
- 控制面板：参数调整、模拟控制、视图操作
- 数据面板：显示关键数据和预警信息

#### 2.2 数据处理模块
- 数据解析：处理PINN输出的计算结果
- 数据转换：将原始数据转换为可视化所需格式
- 数据缓存：优化实时数据处理性能

#### 2.3 可视化模块
- 3D流体场渲染：使用VTK或OpenGL实现
- 风险区域标记：根据计算结果标记高风险区域
- 无人机轨迹显示：展示无人机飞行路径

#### 2.4 实时计算模块
- 与PINN模型的实时通信
- 数据更新机制
- 性能优化

## PINN接入方法

### 1. 接口设计

PINN (Physics-Informed Neural Networks) 模型将作为独立模块运行，可视化平台通过以下方式与PINN对接：

#### 1.1 文件接口
- **输入文件**: 平台生成包含无人机状态和环境参数的配置文件
- **输出文件**: PINN模型计算完成后生成结果文件，平台读取并解析

#### 1.2 网络接口
- **REST API**: PINN模型提供HTTP接口，平台通过API发送请求并获取结果
- **WebSocket**: 实现实时数据传输，适用于需要高频更新的场景

### 2. 数据格式

#### 2.1 输入数据格式
```json
{
  "drone_state": {
    "position": [x, y, z],
    "velocity": [vx, vy, vz],
    "attitude": [roll, pitch, yaw]
  },
  "environment": {
    "wind": [wx, wy, wz],
    "temperature": T,
    "pressure": P
  },
  "parameters": {
    "time_step": dt,
    "simulation_duration": t_total
  }
}
```

#### 2.2 输出数据格式
```json
{
  "timestamp": "2026-04-10T12:00:00",
  "flow_field": {
    "velocity": [[[vx1, vy1, vz1], [vx2, vy2, vz2], ...]],
    "pressure": [[p1, p2, ...]],
    "density": [[rho1, rho2, ...]]
  },
  "risk_areas": [
    {
      "position": [x, y, z],
      "radius": r,
      "risk_level": 0.8
    },
    ...
  ],
  "prediction": {
    "collision_probability": 0.1,
    "safe_path": [[x1, y1, z1], [x2, y2, z2], ...]
  }
}
```

### 3. 集成步骤

1. **配置PINN模型**: 确保PINN模型能够接收和处理平台发送的输入数据
2. **实现数据接口**: 根据选择的接口方式（文件或网络）实现数据传输
3. **数据解析**: 在平台中实现对PINN输出数据的解析和处理
4. **可视化集成**: 将解析后的数据集成到可视化模块中
5. **测试验证**: 确保数据传输和可视化的正确性

## 开发环境搭建

### 1. 依赖安装

#### C++版本
- Qt 5.15+ (包含Qt Creator)
- VTK 9.0+
- Eigen 3.3+

#### Python版本
- Python 3.8+
- PyQt5 5.15+
- vtk 9.0+
- numpy
- scipy

### 2. 项目结构

```
visualization-terminal/
├── src/                # 源代码
│   ├── ui/             # UI组件
│   ├── core/           # 核心功能
│   ├── visualization/  # 可视化模块
│   └── utils/          # 工具函数
├── data/               # 数据文件
├── docs/               # 文档
├── scripts/            # 脚本文件
├── README.md           # 项目说明
└── requirements.txt    # 依赖文件
```

## 运行和测试

### 1. 本地运行

#### Python版本
1. **使用启动脚本**（推荐）：
   ```bash
   # 运行启动脚本
   python start.py
   ```

2. **直接运行**：
   ```bash
   # 激活虚拟环境
   venv\Scripts\activate.bat
   
   # 设置Qt平台插件路径
   set QT_QPA_PLATFORM_PLUGIN_PATH=venv\Lib\site-packages\PyQt5\Qt5\plugins
   
   # 运行应用
   python src/main.py
   ```

### 2. 打包部署

由于路径中包含中文字符，使用PyInstaller打包可能会遇到问题。目前推荐使用启动脚本 `start.py` 来运行应用程序。

未来可以考虑将项目移动到纯英文路径下，然后使用以下命令打包：

```bash
# 使用PyInstaller打包
pyinstaller --onefile --windowed src/main.py
```

## 开发计划

1. **阶段一**: 项目初始化和UI框架搭建
2. **阶段二**: 数据处理模块实现
3. **阶段三**: 可视化功能开发
4. **阶段四**: PINN接口集成
5. **阶段五**: 测试和优化
6. **阶段六**: 打包部署

## 注意事项

- 确保PINN模型的计算性能能够满足实时可视化的需求
- 优化数据传输和处理，减少延迟
- 考虑不同硬件配置的兼容性
- 提供用户友好的界面和交互方式

## 联系方式

如有问题或建议，请联系项目团队。
