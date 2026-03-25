# ⭐ OpenClaw Model Switcher

> macOS 菜单栏应用，一键切换 OpenClaw 的 AI 模型，无需打开终端。

![Platform](https://img.shields.io/badge/platform-macOS-blue)
![Python](https://img.shields.io/badge/python-3.8+-green)
![License](https://img.shields.io/badge/license-MIT-orange)

## 功能

- 🔍 **显示当前模型** — 菜单栏随时看到当前在用哪个模型
- 🔄 **热切换模型** — 点击即切换，实时生效，无需重启
- 🔁 **重启 Gateway** — 一键重启 OpenClaw Gateway
- 🔧 **自动查找 openclaw** — 支持 PATH 和常见安装路径

## 支持的模型

**minimax-cn**
- MiniMax-M2.7 / M2.7-Highspeed
- MiniMax-M2.5 / M2.5-Highspeed

**hunyuan (Coding Plan)**
- GLM-5
- MiniMax-M2.5 (CP)
- Auto (Coding Plan 自动模型)
- Kimi-K2.5
- Hunyuan-T1 / TurboS
- Hunyuan Think / Instruct

## 安装

### 方式一：直接运行（开发版）

```bash
# 1. 克隆项目
git clone https://github.com/paidaxing32/openclaw-model-switcher.git
cd openclaw-model-switcher

# 2. 安装依赖
pip3 install rumps

# 3. 运行
python3 model_switcher.py
```

### 方式二：打包成 App（永久安装）

```bash
# 1. 安装 py2app
pip3 install py2app

# 2. 打包
python3 setup.py py2app

# 3. 复制到应用程序
cp -r dist/ModelSwitcher.app ~/Applications/

# 4. 启动
open ~/Applications/ModelSwitcher.app
```

### 方式三：Homebrew（推荐）

```bash
brew install --cask openclaw-model-switcher
```

## 配置

### 环境变量（可选）

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `OPENCLAW_SESSIONS_FILE` | `~/.openclaw/agents/main/sessions/sessions.json` | OpenClaw sessions 文件位置 |
| `OPENCLAW_BIN` | 自动查找 | openclaw 命令路径 |

示例：
```bash
OPENCLAW_BIN=/usr/local/bin/openclaw python3 model_switcher.py
```

## 开机自启

用 LaunchAgents 实现开机自动启动：

```bash
# 创建 plist
cat > ~/Library/LaunchAgents/com.openclaw.model-switcher.plist << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.openclaw.model-switcher</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/python3</string>
        <string>/path/to/model_switcher.py</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
</dict>
</plist>
EOF

# 加载
launchctl load ~/Library/LaunchAgents/com.openclaw.model-switcher.plist
```

## 截图

菜单栏显示效果：

```
⭐ 模型切换器
─────────────────────
当前: MiniMax-M2.7
─────────────────────
📦 minimax-cn
    MiniMax-M2.7
    MiniMax-M2.7-Highspeed
    MiniMax-M2.5
    MiniMax-M2.5-Highspeed
─────────────────────
📦 hunyuan (Coding Plan)
    GLM-5
    ...
─────────────────────
🔄 重启 Gateway
─────────────────────
🔁 刷新状态
─────────────────────
退出
```

## 依赖

- Python 3.8+
- [rumps](https://github.com/jaredks/rumps) — 极简 macOS 菜单栏应用框架

## License

MIT
