#!/usr/bin/env python3
"""
OpenClaw Model Switcher - macOS 菜单栏应用
无需配置，一键切换 OpenClaw 模型

依赖: pip3 install rumps
运行: python3 model_switcher.py
安装 App: python3 setup.py py2app

支持 OpenClaw Gateway 重启和模型热切换
"""

import rumps
import json
import os
import sys
import subprocess

# ============ 配置区 ============
# 可通过环境变量 OPENCLAW_SESSIONS_FILE 自定义 sessions 文件位置
DEFAULT_SESSIONS_FILE = os.path.expanduser("~/.openclaw/agents/main/sessions/sessions.json")
SESSIONS_FILE = os.environ.get("OPENCLAW_SESSIONS_FILE", DEFAULT_SESSIONS_FILE)

# 可通过环境变量 OPENCLAW_BIN 自定义 openclaw 路径（留空则自动查找）
OPENCLAW_BIN = os.environ.get("OPENCLAW_BIN", "")

# 模型列表（可按需增删）
MODELS = {
    "minimax-cn": [
        ("MiniMax-M2.7", "minimax-cn"),
        ("MiniMax-M2.7-Highspeed", "minimax-cn"),
        ("MiniMax-M2.5", "minimax-cn"),
        ("MiniMax-M2.5-Highspeed", "minimax-cn")
    ],
    "hunyuan": [
        ("GLM-5", "hunyuan"),
        ("MiniMax-M2.5 (CP)", "hunyuan"),
        ("Auto", "hunyuan"),
        ("Kimi-K2.5", "hunyuan"),
        ("HY Think", "hunyuan"),
        ("HY Instruct", "hunyuan"),
        ("Hunyuan-T1", "hunyuan"),
        ("Hunyuan-TurboS", "hunyuan")
    ]
}

MODEL_MAP = {
    "GLM-5": "glm-5",
    "MiniMax-M2.7": "MiniMax-M2.7",
    "MiniMax-M2.7-Highspeed": "MiniMax-M2.7-highspeed",
    "MiniMax-M2.5": "MiniMax-M2.5",
    "MiniMax-M2.5-Highspeed": "MiniMax-M2.5-highspeed",
    "MiniMax-M2.5 (CP)": "minimax-m2.5",
    "Auto": "tc-code-latest",
    "Kimi-K2.5": "kimi-k2.5",
    "HY Think": "hunyuan-2.0-thinking",
    "HY Instruct": "hunyuan-2.0-instruct",
    "Hunyuan-T1": "hunyuan-t1",
    "Hunyuan-TurboS": "hunyuan-turbos"
}
# ================================


def find_openclaw_bin():
    """自动查找 openclaw 命令路径"""
    if OPENCLAW_BIN:
        return OPENCLAW_BIN

    # 尝试从 PATH 中查找
    for bin_dir in ["/usr/local/bin", "/opt/homebrew/bin",
                    os.path.expanduser("~/.npm-global/bin"),
                    os.path.expanduser("~/.local/bin"),
                    os.path.expanduser("~/bin")]:
        candidate = os.path.join(bin_dir, "openclaw")
        if os.path.isfile(candidate) and os.access(candidate, os.X_OK):
            return candidate

    # 最后的兜底：假设在 PATH 里
    return "openclaw"


def get_current_model():
    try:
        with open(SESSIONS_FILE, 'r') as f:
            data = json.load(f)
        for key in data:
            if key.startswith('agent:main:'):
                return {
                    'model': data[key].get('modelOverride', 'unknown'),
                    'provider': data[key].get('providerOverride', 'unknown')
                }
        return {'model': 'unknown', 'provider': 'unknown'}
    except Exception:
        return {'model': 'error', 'provider': ''}


class ModelSwitcherApp(rumps.App):
    def __init__(self):
        super().__init__(
            name="模型切换器",
            title="⭐",
            icon=None,
            quit_button="退出"
        )
        self._build_menu()

    def _build_menu(self):
        menu_items = []

        current = get_current_model()
        self.current_item = rumps.MenuItem(f"当前: {current['model']}")
        menu_items.append(self.current_item)
        menu_items.append(rumps.separator)

        for group_name, models in MODELS.items():
            group_label = {
                "minimax-cn": "📦 minimax-cn",
                "hunyuan": "📦 hunyuan (Coding Plan)"
            }.get(group_name, group_name)
            menu_items.append(rumps.MenuItem(group_label))
            for name, provider in models:
                item = rumps.MenuItem(f"  {name}", callback=self.make_callback(name, provider))
                menu_items.append(item)
            menu_items.append(rumps.separator)

        menu_items.append(rumps.MenuItem("🔄 重启 Gateway", callback=self.restart_gateway))
        menu_items.append(rumps.separator)
        menu_items.append(rumps.MenuItem("🔁 刷新状态", callback=self.refresh_status))

        self.menu = menu_items

    def switch_model(self, display_name, provider):
        model_id = MODEL_MAP.get(display_name, display_name)
        try:
            with open(SESSIONS_FILE, 'r') as f:
                data = json.load(f)

            for key in data:
                if key.startswith('agent:main:'):
                    data[key]['modelOverride'] = model_id
                    data[key]['providerOverride'] = provider
                    data[key]['model'] = model_id
                    data[key]['modelProvider'] = provider
                    break

            with open(SESSIONS_FILE, 'w') as f:
                json.dump(data, f, indent=2)

            self.current_item.title = f"当前: {display_name}"
            rumps.notification("⭐ 模型切换器", "✅ 切换成功", f"已切换到 {display_name}")
        except Exception as e:
            rumps.notification("⭐ 模型切换器", "❌ 切换失败", str(e))

    def make_callback(self, name, provider):
        def callback(sender):
            self.switch_model(name, provider)
        return callback

    def refresh_status(self, sender):
        current = get_current_model()
        self.current_item.title = f"当前: {current['model']}"
        rumps.notification("⭐ 模型切换器", "已刷新", current['model'])

    def restart_gateway(self, sender):
        try:
            openclaw_path = find_openclaw_bin()
            result = subprocess.run(
                ["/bin/bash", "-l", "-c", f"{openclaw_path} gateway restart"],
                capture_output=True,
                text=True,
                timeout=15
            )
            if result.returncode == 0:
                rumps.notification("⭐ 模型切换器", "✅ Gateway 重启中", "稍候片刻...")
            else:
                rumps.notification("⭐ 模型切换器", "❌ 重启失败", result.stderr[:80] if result.stderr else result.stdout[:80])
        except subprocess.TimeoutExpired:
            rumps.notification("⭐ 模型切换器", "❌ 重启超时", "Gateway 可能已在重启")
        except Exception as e:
            rumps.notification("⭐ 模型切换器", "❌ 重启失败", str(e)[:80])


if __name__ == '__main__':
    app = ModelSwitcherApp()
    app.run()
