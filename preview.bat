@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo   具身智能团队 · 本地预览
echo   地址：http://127.0.0.1:8080/
echo   关闭此窗口即可停止服务。
echo.
start "" powershell -NoProfile -Command "Start-Sleep 2; Start-Process 'http://127.0.0.1:8080/'"
python -m http.server 8080
