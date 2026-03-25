from setuptools import setup

APP = ['model_switcher.py']
DATA_FILES = []
OPTIONS = {
    'plist': {
        'CFBundleIdentifier': 'com.openclaw.model-switcher',
        'LSUIElement': True,  # 隐藏 Dock 图标，菜单栏运行
        'NSHighResolutionCapable': True,
        'NSPrincipalClass': 'NSApplication',
    },
    'includes': ['rumps', 'rumps.signals', 'rumps.compat', 'rumps.packages'],
    'site_packages': True,
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
