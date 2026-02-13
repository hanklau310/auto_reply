@echo off
title X Bot - Web3 Evangelist (Gemini Edition)
color 0b

echo ======================================================
echo          X Bot - Web3 DEX Evangelist Launcher
echo ======================================================

:: 检查 Python 是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] 未检测到 Python，请先安装 Python 并添加到环境变量。
    pause
    exit
)

:: 检查是否存在 state.json，不存在则运行登录脚本
if not exist state.json (
    echo [INFO] 未检测到登录状态 (state.json)，正在启动手动登录程序...
    python login.py
)

echo [INFO] 正在启动调度程序 (scheduler.py)...
echo [INFO] 机器人将在设定的时间段内运行，请勿关闭此窗口。
echo ------------------------------------------------------

python scheduler.py

pause