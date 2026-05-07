@echo off
chcp 65001 >nul
title One API 一键启动
cd /d "%~dp0"

echo ==========================================
echo    One API 本地一键启动脚本
echo ==========================================
echo.

:: 检查主程序是否存在
if not exist "one-api.exe" (
    echo [错误] 未找到 one-api.exe！
    echo.
    echo 请确保已下载或编译了 one-api.exe
    pause
    exit /b 1
)

:: 设置端口（可在此修改）
set PORT=3002

:: 检查端口是否已被占用
netstat -ano | findstr /R /C:":%PORT% .* LISTENING" >nul
if %errorlevel% equ 0 (
    echo [错误] 端口 %PORT% 已被占用！
    echo.
    echo 请关闭占用该端口的程序，或修改本脚本中的 PORT 变量。
    pause
    exit /b 1
)

:: 确保日志目录存在
if not exist "logs" mkdir "logs"

echo [信息] 正在启动 One API ...
echo [信息] 服务端口: %PORT%
echo [信息] 访问地址: http://localhost:%PORT%
echo [信息] 按 Ctrl+C 停止服务
echo.

:: 启动服务（使用命令行参数，与 Linux 服务脚本保持一致）
"one-api.exe" --port %PORT% --log-dir "./logs"

if errorlevel 1 (
    echo.
    echo [错误] 程序运行出错！
    pause
) else (
    echo.
    echo [信息] 程序已退出。
    pause
)
