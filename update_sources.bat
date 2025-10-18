@echo off
REM
REM Update Documentation Sources (Windows)
REM =======================================
REM
REM Downloads/updates local copies of online documentation.
REM

SETLOCAL

SET SCRIPT_DIR=%~dp0
SET DOCS_DIR=%SCRIPT_DIR%docs

echo =========================================
echo 7D2D Documentation Updater
echo =========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
IF ERRORLEVEL 1 (
    echo Error: Python is not installed!
    echo Please install Python 3.6+ to use this script.
    pause
    exit /b 1
)

REM Check if docs directory exists
IF NOT EXIST "%DOCS_DIR%" (
    echo Creating docs directory...
    mkdir "%DOCS_DIR%"
)

REM Run the Python downloader
cd "%DOCS_DIR%"

IF "%1"=="--force" (
    echo Force mode: Re-downloading all sources
    python download_sources.py --force
) ELSE (
    python download_sources.py
)

REM Return to original directory
cd "%SCRIPT_DIR%"

echo =========================================
echo Update complete!
echo =========================================
echo.
echo Documentation cached in: %DOCS_DIR%
echo.
echo To search the documentation, use:
echo   python parsers\search_docs.py "your query"
echo.
pause

