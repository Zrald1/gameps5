@echo off
setlocal
if "%UE_ROOT%"=="" set "UE_ROOT=C:\Program Files\Epic Games\UE_5.9"
if not exist "%UE_ROOT%\Engine\Build\BatchFiles\Build.bat" (
  echo Build.bat not found. Set UE_ROOT to your Unreal Engine 5.9 installation root.
  echo Example: set UE_ROOT=C:\Program Files\Epic Games\UE_5.9
  exit /b 1
)
"%UE_ROOT%\Engine\Build\BatchFiles\Build.bat" MyProjectEditor Win64 Development -waitmutex -MaxParallelActions=1 -project="%~dp0MyProject.uproject" %*
