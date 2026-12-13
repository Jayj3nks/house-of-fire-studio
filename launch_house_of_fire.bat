@echo off
setlocal EnableExtensions

set "ROOT_DIR=%~dp0"
if "%ROOT_DIR:~-1%"=="\" set "ROOT_DIR=%ROOT_DIR:~0,-1%"

set "PY_EXE="
for %%D in (env-sol env-rtx50 env) do (
    if not defined PY_EXE (
        if exist "%ROOT_DIR%\app\%%D\Scripts\python.exe" (
            set "PY_EXE=%ROOT_DIR%\app\%%D\Scripts\python.exe"
        )
    )
)

if not defined PY_EXE (
    echo [ERROR] No Python environment found in app\env.
    echo         Run install_house_of_fire.bat first.
    pause
    exit /b 1
)

if not exist "%ROOT_DIR%\ui\dist\index.html" (
    echo [INFO] UI bundle not built yet - building House of Fire UI...
    pushd "%ROOT_DIR%\ui"
    call npm install && call npm run build
    if errorlevel 1 (
        echo [ERROR] Failed to build UI. Make sure Node.js 22+ is installed.
        popd
        pause
        exit /b 1
    )
    popd
)

set "PORT=7860"
if not "%SERVER_PORT%"=="" set "PORT=%SERVER_PORT%"

echo ==============================================================
echo   Igniting HOUSE OF FIRE STUDIO...
echo   URL: http://127.0.0.1:%PORT%/
echo ==============================================================
echo.

REM Open browser after a brief warmup delay (non-blocking)
start "" cmd /c "timeout /t 4 /nobreak >nul && start http://127.0.0.1:%PORT%/"

pushd "%ROOT_DIR%\app"
"%PY_EXE%" -u launch.py %*
set "EXIT_CODE=%ERRORLEVEL%"
popd

if not "%EXIT_CODE%"=="0" (
    echo.
    echo [ERROR] House of Fire Studio exited with code %EXIT_CODE%.
    pause
)
exit /b %EXIT_CODE%
