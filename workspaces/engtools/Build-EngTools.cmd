@echo off
setlocal DisableDelayedExpansion
cd /d "%~dp0" || exit /b 1
if not exist dist mkdir dist
set "LOG=dist\build-%RANDOM%-%RANDOM%.log"
echo Preparing EngTools x64 fix 2. Follow progress in %LOG%
echo If Excel displays a VBA error, the build is paused.
call :build "%~1" >"%LOG%" 2>&1
set "RC=%ERRORLEVEL%"
type "%LOG%"
echo Log %LOG%
if not "%RC%"=="0" echo Build failed. Review README.md and the log.
if /i not "%~1"=="--check-runtime" pause
exit /b %RC%
:build
if exist "runtime\python.exe" goto offline
if exist "runtime\" goto incomplete
if /i "%~1"=="--check-runtime" goto incomplete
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
:offline
echo Using bundled Python x64. No system Python or network required.
"runtime\python.exe" -B -X utf8 "tools\runtime_check.py" || exit /b 1
if /i "%~1"=="--check-runtime" exit /b 0
"runtime\python.exe" -B -X utf8 -u "tools\build.py"
exit /b %ERRORLEVEL%
:incomplete
echo Extract the entire EngTools-Windows-x64-Offline.zip into a new folder.
exit /b 1
