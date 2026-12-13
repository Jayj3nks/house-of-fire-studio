@echo off
setlocal EnableExtensions EnableDelayedExpansion

echo ==============================================================
echo   HOUSE OF FIRE STUDIO - Windows All-In-One Installer
echo   Video, Image, Voice, and Music (Non-Commercial Edition)
echo ==============================================================
echo.

set "ROOT_DIR=%~dp0"
if "%ROOT_DIR:~-1%"=="\" set "ROOT_DIR=%ROOT_DIR:~0,-1%"
cd /d "%ROOT_DIR%"

REM --- 1. Check prerequisites ---
where git >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Git is not installed or not in PATH.
    echo         Download Git from: https://git-scm.com/download/win
    pause
    exit /b 1
)

where python >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Python 3.10-3.12 is not installed or not in PATH.
    echo         Download Python 3.11 from: https://www.python.org/downloads/
    pause
    exit /b 1
)

where npm >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Node.js / npm is not installed or not in PATH.
    echo         Download Node.js 22 LTS from: https://nodejs.org/
    pause
    exit /b 1
)

where ffmpeg >nul 2>nul
if errorlevel 1 (
    echo [WARN] FFmpeg was not found in PATH.
    echo        Video export, audio mixing, and Revoice require FFmpeg.
    echo        Install via: winget install Gyan.FFmpeg
    echo.
)

REM --- 2. Create Python environment and install GPU-matched PyTorch + deps ---
echo [1/4] Setting up Python environment and CUDA dependencies...
pushd "%ROOT_DIR%\app"
if not exist "env\Scripts\python.exe" (
    python setup.py --install
    if errorlevel 1 (
        echo [WARN] setup.py interactive setup exited early. Falling back to standard venv...
        python -m venv env
        if errorlevel 1 (
            echo [ERROR] Failed to create app\env virtual environment.
            popd
            pause
            exit /b 1
        )
        call env\Scripts\python.exe -m pip install --upgrade pip wheel setuptools
        call env\Scripts\python.exe -m pip install --extra-index-url https://download.pytorch.org/whl/cu128 torch==2.7.1+cu128 torchvision==0.22.1+cu128 torchaudio==2.7.1+cu128
        call env\Scripts\python.exe -m pip install -r requirements.txt
    )
) else (
    echo       Found existing app\env - updating Python requirements...
    call env\Scripts\python.exe -m pip install -r requirements.txt
)
popd

REM --- 3. Install built-in Voice Clone / Revoice component (SeedVC) ---
echo.
echo [2/4] Ensuring built-in Voice Clone / Revoice (SeedVC) is installed...
if not exist "%ROOT_DIR%\app\postprocessing\seedvc\__init__.py" (
    git clone --depth 1 https://github.com/Blizaine/maestro-seedvc.git "%ROOT_DIR%\app\postprocessing\seedvc"
    if errorlevel 1 (
        echo [WARN] Could not clone optional SeedVC Revoice repo. Speech & Music still work; Revoice can be retried later.
    ) else (
        echo       SeedVC Revoice installed cleanly.
    )
) else (
    echo       SeedVC Revoice already installed.
)

REM --- 4. Build House of Fire Studio UI ---
echo.
echo [3/4] Installing UI packages and building House of Fire Studio interface...
pushd "%ROOT_DIR%\ui"
call npm install
if errorlevel 1 (
    echo [ERROR] npm install failed.
    popd
    pause
    exit /b 1
)
call npm run build
if errorlevel 1 (
    echo [ERROR] UI build failed.
    popd
    pause
    exit /b 1
)
popd

REM --- 5. Optional upfront download of All-In-One Starter Models ---
echo.
echo [4/4] Model Weights Setup
echo       House of Fire Studio downloads models automatically on first use.
echo       Or you can pre-download the All-In-One Starter Pack right now
echo       (Video LTX-2.3 + Image Flux 2 Klein + Director LLM + Voice + Music).
echo.
set /p DOWNLOAD_NOW="Pre-download starter Video + Image + Voice + Music models now? [y/N]: "
if /I "%DOWNLOAD_NOW%"=="Y" (
    if exist "%ROOT_DIR%\app\env\Scripts\python.exe" (
        "%ROOT_DIR%\app\env\Scripts\python.exe" "%ROOT_DIR%\scripts\download_starter_bundle.py"
    ) else (
        echo [WARN] app\env not found; skipping pre-download. Models will download on first use.
    )
)

echo.
echo ==============================================================
echo   House of Fire Studio installation complete!
echo   Double-click launch_house_of_fire.bat to start the studio.
echo   Then open: http://127.0.0.1:7860/
echo ==============================================================
pause
exit /b 0
