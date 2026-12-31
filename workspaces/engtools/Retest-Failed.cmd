@echo off
setlocal DisableDelayedExpansion
cd /d "%~dp0" || exit /b 1
if not exist "runtime\python.exe" (
 echo Extract the complete ZIP first.
 pause
 exit /b 1
)
echo Close all Excel windows before continuing.
pause
"runtime\python.exe" -B -X utf8 -u "tools\retest.py"
set "RC=%ERRORLEVEL%"
pause
exit /b %RC%
