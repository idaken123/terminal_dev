import time
import threading
import json
import numpy as np
from core.data_processor import DataProcessor

class RealtimeProcessor:
    def __init__(self, main_window):
        self.main_window = main_window
        self.data_processor = DataProcessor()
        self.is_running = False
        self.thread = None
        self.simulation_data = self._generate_sample_data()
    
    def start_simulation(self):
        """开始模拟"""
        if self.is_running:
            return
        
        self.is_running = True
        self.thread = threading.Thread(target=self._simulation_loop)
        self.thread.daemon = True
        self.thread.start()
    
    def pause_simulation(self):
        """暂停模拟"""
        self.is_running = False
        if self.thread:
            self.thread.join()
    
    def reset_simulation(self):
        """重置模拟"""
        self.pause_simulation()
        self.simulation_data = self._generate_sample_data()
        self._update_ui(self.simulation_data)
    
    def _simulation_loop(self):
        """模拟循环"""
        while self.is_running:
            # 模拟PINN计算
            self._simulate_pinn_computation()
            
            # 更新UI
            self._update_ui(self.simulation_data)
            
            # 休眠一段时间，模拟计算延迟
            time.sleep(0.5)
    
    def _simulate_pinn_computation(self):
        """模拟PINN计算过程"""
        # 更新无人机位置
        drone_state = self.simulation_data['drone_state']
        velocity = drone_state['velocity']
        position = drone_state['position']
        
        # 简单的位置更新
        position[0] += velocity[0] * 0.1
        position[1] += velocity[1] * 0.1
        position[2] += velocity[2] * 0.1
        
        # 模拟风险区域变化
        risk_areas = self.simulation_data['risk_areas']
        for area in risk_areas:
            # 随机移动风险区域
            area['position'][0] += (np.random.rand() - 0.5) * 0.2
            area['position'][1] += (np.random.rand() - 0.5) * 0.2
            area['position'][2] += (np.random.rand() - 0.5) * 0.2
            # 随机改变风险等级
            area['risk_level'] = max(0, min(1, area['risk_level'] + (np.random.rand() - 0.5) * 0.1))
        
        # 计算新的风险水平
        self.simulation_data['prediction']['collision_probability'] = self.data_processor.calculate_risk_level(self.simulation_data)
    
    def _update_ui(self, data):
        """更新UI显示"""
        # 更新风险标签
        risk_level = self.data_processor.calculate_risk_level(data)
        self.main_window.risk_label.setText(f"碰撞风险: {risk_level:.1%}")
        
        # 更新速度标签
        velocity = self.data_processor.get_drone_velocity(data)
        speed = np.linalg.norm(velocity)
        self.main_window.velocity_label.setText(f"无人机速度: {speed:.2f} m/s")
        
        # 更新压力标签
        pressure = self.data_processor.get_current_pressure(data)
        self.main_window.pressure_label.setText(f"当前压力: {pressure:.2f} Pa")
        
        # 更新可视化
        self.main_window.vtk_widget.update_visualization(data)
    
    def _generate_sample_data(self):
        """生成示例数据"""
        return {
            'timestamp': time.strftime('%Y-%m-%dT%H:%M:%S'),
            'drone_state': {
                'position': [0.0, 0.0, 0.0],
                'velocity': [1.0, 0.5, 0.2],
                'attitude': [0.0, 0.0, 0.0]
            },
            'environment': {
                'wind': [0.1, 0.2, 0.05],
                'temperature': 25.0,
                'pressure': 101325.0
            },
            'flow_field': {
                'velocity': [[[0.1, 0.2, 0.05], [0.15, 0.25, 0.08], [0.2, 0.3, 0.1]],
                            [[0.2, 0.3, 0.1], [0.25, 0.35, 0.15], [0.3, 0.4, 0.2]],
                            [[0.3, 0.4, 0.2], [0.35, 0.45, 0.25], [0.4, 0.5, 0.3]]],
                'pressure': [[101325.0, 101324.5, 101324.0],
                            [101324.5, 101324.0, 101323.5],
                            [101324.0, 101323.5, 101323.0]],
                'density': [[1.225, 1.224, 1.223],
                           [1.224, 1.223, 1.222],
                           [1.223, 1.222, 1.221]]
            },
            'risk_areas': [
                {
                    'position': [3.0, 2.0, 1.0],
                    'radius': 1.0,
                    'risk_level': 0.8
                },
                {
                    'position': [-2.0, 1.0, 0.5],
                    'radius': 0.8,
                    'risk_level': 0.6
                }
            ],
            'prediction': {
                'collision_probability': 0.3,
                'safe_path': [[0.0, 0.0, 0.0], [1.0, 0.5, 0.2], [2.0, 1.0, 0.4], [3.0, 1.5, 0.6]]
            }
        }
