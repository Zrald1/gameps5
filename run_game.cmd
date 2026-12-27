@echo off
setlocal
if "%UE_ROOT%"=="" set "UE_ROOT=C:\Program Files\Epic Games\UE_5.9"
if not exist "%UE_ROOT%\Engine\Binaries\Win64\UnrealEditor.exe" (
  echo UnrealEditor.exe not found. Set UE_ROOT to your Unreal Engine 5.9 installation root.
  echo Example: set UE_ROOT=C:\Program Files\Epic Games\UE_5.9
  exit /b 1
)
start "" "%UE_ROOT%\Engine\Binaries\Win64\UnrealEditor.exe" "%~dp0MyProject.uproject" -game -fullscreen -log
