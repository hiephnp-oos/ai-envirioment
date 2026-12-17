@echo off
setlocal
cd /d "%~dp0" || exit /b 1
if not exist dist mkdir dist
set "LOG=dist\build-%RANDOM%-%RANDOM%.log"
call :build >"%LOG%" 2>&1
set "RC=%ERRORLEVEL%"
type "%LOG%"
echo Log %LOG%
if not "%RC%"=="0" echo Build failed. Review README.md and the log.
pause
exit /b %RC%
:build
set "PY="
for %%P in ("py -3.14-64" "py -3.13-64" "py -3.12-64" "py -3.11-64" "py -3.10-64" "python") do (
 %%~P -c "import sys;assert sys.maxsize>2**32 and (3,10)<=sys.version_info[:2]<=(3,14)" 2>nul && set "PY=%%~P" && goto setup
)
echo Install 64-bit Python 3.10 through 3.14 with the Windows launcher.
exit /b 1
:setup
set "ENVPATH=%TEMP%\EngBuild-%RANDOM%-%RANDOM%"
if exist "%ENVPATH%" exit /b 1
%PY% -m venv "%ENVPATH%" || exit /b 1
set "OFF="
if exist wheels set "OFF=--no-index --find-links=wheels"
"%ENVPATH%\Scripts\python.exe" -m pip install %OFF% pywin32==311 || exit /b 1
"%ENVPATH%\Scripts\python.exe" tools\build.py
exit /b %ERRORLEVEL%
