@echo off
REM
REM Build script for SimpleCSharpMod (Windows)
REM Compiles the mod and copies it to the game's Mods directory
REM

SETLOCAL EnableDelayedExpansion

SET PROJECT=SimpleCSharpMod.csproj
SET CONFIG=Release

echo =========================================
echo Building SimpleCSharpMod...
echo =========================================

REM Check if dotnet is installed
dotnet --version >nul 2>&1
IF ERRORLEVEL 1 (
    echo ERROR: dotnet SDK is not installed!
    echo Please install .NET SDK from https://dotnet.microsoft.com/download
    pause
    exit /b 1
)

REM Check if project file exists
IF NOT EXIST "%PROJECT%" (
    echo ERROR: %PROJECT% not found!
    pause
    exit /b 1
)

REM Clean previous build
echo Cleaning previous build...
dotnet clean "%PROJECT%" -c "%CONFIG%"

REM Build the project
echo Building project in %CONFIG% mode...
dotnet build "%PROJECT%" -c "%CONFIG%"

IF ERRORLEVEL 1 (
    echo =========================================
    echo Build failed!
    echo Check the error messages above.
    echo =========================================
    pause
    exit /b 1
)

echo =========================================
echo Build completed successfully!
echo The mod has been automatically copied to
echo the game's Mods directory.
echo =========================================
echo.
echo Next steps:
echo 1. Launch 7 Days to Die with EAC disabled
echo 2. Check the logs for '[SimpleCSharpMod] Loaded successfully!'
echo 3. Test the mod features in-game
echo.
pause

