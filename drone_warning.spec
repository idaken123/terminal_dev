# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

# 获取当前目录的绝对路径
import os
current_dir = os.path.abspath('.')
qt5_dir = os.path.join(current_dir, 'venv', 'Lib', 'site-packages', 'PyQt5', 'Qt5')


added_files = [
    (os.path.join(qt5_dir, 'plugins'), 'PyQt5/Qt5/plugins'),
]

a = Analysis(['src\main.py'],
             pathex=['.'],
             binaries=[],
             datas=added_files,
             hiddenimports=[],
             hookspath=[],
             runtime_hooks=[],
             excludes=[],
             win_no_prefer_redirects=False,
             win_private_assemblies=False,
             cipher=block_cipher,
             noarchive=False)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)
exe = EXE(pyz,
          a.scripts,
          a.binaries,
          a.zipfiles,
          a.datas,
          [],
          name='无人机风险预警平台',
          debug=False,
          bootloader_ignore_signals=False,
          strip=False,
          upx=True,
          upx_exclude=[],
          runtime_tmpdir=None,
          console=False)
