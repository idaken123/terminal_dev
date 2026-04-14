@echo off

rem 激活虚拟环境
call venv\Scripts\activate.bat

rem 设置Qt平台插件路径
set QT_QPA_PLATFORM_PLUGIN_PATH=venv\Lib\site-packages\PyQt5\Qt5\plugins

rem 运行应用程序
python src\main.py

rem 暂停以便查看错误信息
pause
