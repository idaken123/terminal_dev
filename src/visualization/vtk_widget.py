from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import Qt
import vtk
from vtkmodules.qt.QVTKRenderWindowInteractor import QVTKRenderWindowInteractor

class VTKWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_vtk()
        self.drone_actor = None
        self.risk_actors = []
        self.flow_actors = []
    
    def setup_vtk(self):
        # 创建VTK渲染窗口
        self.vtk_widget = QVTKRenderWindowInteractor(self)
        self.renderer = vtk.vtkRenderer()
        self.vtk_widget.GetRenderWindow().AddRenderer(self.renderer)
        self.interactor = self.vtk_widget.GetRenderWindow().GetInteractor()
        
        # 设置背景颜色
        self.renderer.SetBackground(0.1, 0.2, 0.3)
        
        # 添加坐标轴
        self.add_coordinate_axes()
        
        # 设置布局
        from PyQt5.QtWidgets import QVBoxLayout
        layout = QVBoxLayout(self)
        layout.addWidget(self.vtk_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # 启动交互器
        self.interactor.Initialize()
        self.renderer.ResetCamera()
        self.vtk_widget.Render()
    
    def add_coordinate_axes(self):
        # 创建坐标轴
        axes = vtk.vtkAxesActor()
        axes.SetTotalLength(10, 10, 10)
        axes.SetShaftTypeToCylinder()
        axes.SetAxisLabels(1)
        axes.SetCylinderRadius(0.1)
        self.renderer.AddActor(axes)
    
    def add_drone_model(self, position=[0, 0, 0]):
        # 移除旧的无人机模型
        if self.drone_actor:
            self.renderer.RemoveActor(self.drone_actor)
        
        # 创建一个简单的无人机模型（立方体）
        cube = vtk.vtkCubeSource()
        cube.SetXLength(2)
        cube.SetYLength(1)
        cube.SetZLength(0.5)
        
        # 位置变换
        transform = vtk.vtkTransform()
        transform.Translate(position[0], position[1], position[2])
        
        cube_mapper = vtk.vtkPolyDataMapper()
        cube_mapper.SetInputConnection(cube.GetOutputPort())
        
        self.drone_actor = vtk.vtkActor()
        self.drone_actor.SetMapper(cube_mapper)
        self.drone_actor.SetUserTransform(transform)
        self.drone_actor.GetProperty().SetColor(1, 1, 0)  # 黄色
        
        self.renderer.AddActor(self.drone_actor)
    
    def add_flow_field(self, flow_data):
        # 移除旧的流场可视化
        for actor in self.flow_actors:
            self.renderer.RemoveActor(actor)
        self.flow_actors = []
        
        # 创建流场可视化（使用箭头表示速度）
        if flow_data and 'velocity' in flow_data:
            velocity = flow_data['velocity']
            if len(velocity) > 0:
                # 简化处理，只显示一部分箭头
                step = max(1, len(velocity) // 5)
                for i in range(0, len(velocity), step):
                    for j in range(0, len(velocity[i]), step):
                        for k in range(0, len(velocity[i][j]), step):
                            v = velocity[i][j][k]
                            if len(v) == 3:
                                arrow = vtk.vtkArrowSource()
                                arrow.SetTipLength(0.3)
                                arrow.SetTipRadius(0.1)
                                
                                # 计算位置和方向
                                pos = [i * 2, j * 2, k * 2]  # 缩放位置
                                mag = (v[0]**2 + v[1]**2 + v[2]**2)**0.5
                                if mag > 0:
                                    # 方向变换
                                    transform = vtk.vtkTransform()
                                    transform.Translate(pos[0], pos[1], pos[2])
                                    # 计算方向向量
                                    transform.RotateZ(90)  # 调整箭头方向
                                    
                                    arrow_mapper = vtk.vtkPolyDataMapper()
                                    arrow_mapper.SetInputConnection(arrow.GetOutputPort())
                                    
                                    arrow_actor = vtk.vtkActor()
                                    arrow_actor.SetMapper(arrow_mapper)
                                    arrow_actor.SetUserTransform(transform)
                                    # 根据速度大小设置颜色
                                    color = [0, 1 - min(1, mag), min(1, mag)]  # 从绿色到蓝色
                                    arrow_actor.GetProperty().SetColor(color)
                                    
                                    self.flow_actors.append(arrow_actor)
                                    self.renderer.AddActor(arrow_actor)
    
    def add_risk_areas(self, risk_areas):
        # 移除旧的风险区域
        for actor in self.risk_actors:
            self.renderer.RemoveActor(actor)
        self.risk_actors = []
        
        # 创建风险区域标记
        for area in risk_areas:
            position = area.get('position', [0, 0, 0])
            radius = area.get('radius', 1.0)
            risk_level = area.get('risk_level', 0.5)
            
            sphere = vtk.vtkSphereSource()
            sphere.SetRadius(radius)
            sphere.SetCenter(position[0], position[1], position[2])
            sphere.SetThetaResolution(20)
            sphere.SetPhiResolution(20)
            
            sphere_mapper = vtk.vtkPolyDataMapper()
            sphere_mapper.SetInputConnection(sphere.GetOutputPort())
            
            sphere_actor = vtk.vtkActor()
            sphere_actor.SetMapper(sphere_mapper)
            # 根据风险等级设置颜色（从黄色到红色）
            color = [1, 1 - risk_level, 0]
            sphere_actor.GetProperty().SetColor(color)
            sphere_actor.GetProperty().SetOpacity(0.7)  # 半透明
            
            self.risk_actors.append(sphere_actor)
            self.renderer.AddActor(sphere_actor)
    
    def update_visualization(self, data):
        # 更新无人机位置
        if 'drone_state' in data and 'position' in data['drone_state']:
            self.add_drone_model(data['drone_state']['position'])
        
        # 更新流场
        if 'flow_field' in data:
            self.add_flow_field(data['flow_field'])
        
        # 更新风险区域
        if 'risk_areas' in data:
            self.add_risk_areas(data['risk_areas'])
        
        # 重新渲染
        self.vtk_widget.Render()
