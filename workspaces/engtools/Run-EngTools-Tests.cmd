@echo off
setlocal DisableDelayedExpansion
pushd "%~dp0" || exit /b 1
if not exist "runtime\python.exe" (
 echo Extract the complete Engtools-v1.0.zip first.
 pause
 popd
 exit /b 1
)
if /I "%~1"=="volume" (
 "runtime\python.exe" -B -X utf8 -u "tools\volume_runner.py" %2 %3 %4 %5 %6 %7 %8 %9
 goto done
)
"runtime\python.exe" -B -X utf8 -u "tools\excel_runner.py" %*
set "RC=%ERRORLEVEL%"
goto finish
:done
set "RC=%ERRORLEVEL%"
:finish
popd
if "%~1"=="" pause
exit /b %RC%
