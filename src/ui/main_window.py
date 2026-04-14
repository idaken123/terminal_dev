from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QSplitter, QGroupBox, QPushButton, QLabel, QSlider, QGridLayout, QLineEdit
from PyQt5.QtCore import Qt
from visualization.vtk_widget import VTKWidget
from core.realtime_processor import RealtimeProcessor

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("无人机系统风险-事故预警可视化平台")
        self.setGeometry(100, 100, 1200, 800)
        
        self.setup_ui()
        self.realtime_processor = RealtimeProcessor(self)
    
    def setup_ui(self):
        # 主布局
        central_widget = QWidget()
        main_layout = QHBoxLayout(central_widget)
        
        # 左侧：3D可视化区域
        visualization_group = QGroupBox("3D可视化")
        visualization_layout = QVBoxLayout(visualization_group)
        self.vtk_widget = VTKWidget()
        visualization_layout.addWidget(self.vtk_widget)
        
        # 右侧：控制面板和数据面板
        right_splitter = QSplitter(Qt.Vertical)
        
        # 控制面板
        control_group = QGroupBox("控制面板")
        control_layout = QGridLayout(control_group)
        
        # 模拟控制
        control_layout.addWidget(QLabel("模拟控制:"), 0, 0, 1, 2)
        self.start_button = QPushButton("开始模拟")
        self.pause_button = QPushButton("暂停模拟")
        self.reset_button = QPushButton("重置模拟")
        control_layout.addWidget(self.start_button, 1, 0)
        control_layout.addWidget(self.pause_button, 1, 1)
        control_layout.addWidget(self.reset_button, 2, 0, 1, 2)
        
        # 无人机参数
        control_layout.addWidget(QLabel("无人机参数:"), 3, 0, 1, 2)
        control_layout.addWidget(QLabel("位置 X:"), 4, 0)
        self.position_x = QLineEdit("0.0")
        control_layout.addWidget(self.position_x, 4, 1)
        control_layout.addWidget(QLabel("位置 Y:"), 5, 0)
        self.position_y = QLineEdit("0.0")
        control_layout.addWidget(self.position_y, 5, 1)
        control_layout.addWidget(QLabel("位置 Z:"), 6, 0)
        self.position_z = QLineEdit("0.0")
        control_layout.addWidget(self.position_z, 6, 1)
        
        # 环境参数
        control_layout.addWidget(QLabel("环境参数:"), 7, 0, 1, 2)
        control_layout.addWidget(QLabel("风速 X:"), 8, 0)
        self.wind_x = QLineEdit("0.0")
        control_layout.addWidget(self.wind_x, 8, 1)
        control_layout.addWidget(QLabel("风速 Y:"), 9, 0)
        self.wind_y = QLineEdit("0.0")
        control_layout.addWidget(self.wind_y, 9, 1)
        control_layout.addWidget(QLabel("风速 Z:"), 10, 0)
        self.wind_z = QLineEdit("0.0")
        control_layout.addWidget(self.wind_z, 10, 1)
        
        # 数据面板
        data_group = QGroupBox("数据面板")
        data_layout = QVBoxLayout(data_group)
        
        self.risk_label = QLabel("碰撞风险: 0.0%")
        self.velocity_label = QLabel("无人机速度: 0.0 m/s")
        self.pressure_label = QLabel("当前压力: 0.0 Pa")
        
        data_layout.addWidget(self.risk_label)
        data_layout.addWidget(self.velocity_label)
        data_layout.addWidget(self.pressure_label)
        
        right_splitter.addWidget(control_group)
        right_splitter.addWidget(data_group)
        right_splitter.setSizes([400, 200])
        
        # 主分割器
        main_splitter = QSplitter(Qt.Horizontal)
        main_splitter.addWidget(visualization_group)
        main_splitter.addWidget(right_splitter)
        main_splitter.setSizes([800, 400])
        
        main_layout.addWidget(main_splitter)
        self.setCentralWidget(central_widget)
        
        # 信号连接
        self.start_button.clicked.connect(self.start_simulation)
        self.pause_button.clicked.connect(self.pause_simulation)
        self.reset_button.clicked.connect(self.reset_simulation)
    
    def start_simulation(self):
        print("开始模拟")
        self.realtime_processor.start_simulation()
    
    def pause_simulation(self):
        print("暂停模拟")
        self.realtime_processor.pause_simulation()
    
    def reset_simulation(self):
        print("重置模拟")
        self.realtime_processor.reset_simulation()
