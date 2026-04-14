import os
import subprocess

# 获取当前目录
current_dir = os.path.dirname(os.path.abspath(__file__))

# 激活虚拟环境并运行应用程序
activate_script = os.path.join(current_dir, 'venv', 'Scripts', 'activate.bat')
python_executable = os.path.join(current_dir, 'venv', 'Scripts', 'python.exe')
main_script = os.path.join(current_dir, 'src', 'main.py')

# 设置Qt平台插件路径
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = os.path.join(current_dir, 'venv', 'Lib', 'site-packages', 'PyQt5', 'Qt5', 'plugins')

# 运行应用程序
subprocess.run([python_executable, main_script])
