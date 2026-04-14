import json
import numpy as np

class DataProcessor:
    def __init__(self):
        pass
    
    def load_pinn_output(self, file_path):
        """加载PINN输出的JSON文件"""
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
            return data
        except Exception as e:
            print(f"Error loading PINN output: {e}")
            return None
    
    def parse_flow_field(self, data):
        """解析流场数据"""
        if 'flow_field' not in data:
            return None
        
        flow_field = data['flow_field']
        velocity = np.array(flow_field.get('velocity', []))
        pressure = np.array(flow_field.get('pressure', []))
        density = np.array(flow_field.get('density', []))
        
        return {
            'velocity': velocity,
            'pressure': pressure,
            'density': density
        }
    
    def parse_risk_areas(self, data):
        """解析风险区域数据"""
        if 'risk_areas' not in data:
            return []
        
        return data['risk_areas']
    
    def parse_prediction(self, data):
        """解析预测数据"""
        if 'prediction' not in data:
            return None
        
        return data['prediction']
    
    def generate_input_file(self, drone_state, environment, parameters, output_path):
        """生成PINN输入文件"""
        input_data = {
            'drone_state': drone_state,
            'environment': environment,
            'parameters': parameters
        }
        
        try:
            with open(output_path, 'w') as f:
                json.dump(input_data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error generating input file: {e}")
            return False
    
    def calculate_risk_level(self, data):
        """计算整体风险水平"""
        risk_areas = self.parse_risk_areas(data)
        if not risk_areas:
            return 0.0
        
        total_risk = sum(area.get('risk_level', 0) for area in risk_areas)
        return total_risk / len(risk_areas)
    
    def get_drone_velocity(self, data):
        """获取无人机速度"""
        if 'drone_state' not in data or 'velocity' not in data['drone_state']:
            return [0, 0, 0]
        
        return data['drone_state']['velocity']
    
    def get_current_pressure(self, data):
        """获取当前压力"""
        flow_field = self.parse_flow_field(data)
        if not flow_field or flow_field['pressure'].size == 0:
            return 0.0
        
        # 返回压力场的平均值作为当前压力
        return float(np.mean(flow_field['pressure']))
