@echo off
echo ========================================
echo   UI/UX 设计报告 - 本地预览服务器
echo ========================================
echo.
echo 正在启动本地服务器...
echo 启动后请在浏览器中访问: http://localhost:8080
echo.
echo 按 Ctrl+C 停止服务器
echo ========================================
echo.
cd /d "%~dp0"
python -m http.server 8080
pause