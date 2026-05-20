@echo off
REM Manual launcher for the clipping watcher.
REM For autostart on login, run bin\install-clipping-watcher.ps1 instead.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0clipping-watcher.ps1"
