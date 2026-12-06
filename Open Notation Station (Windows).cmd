@echo off
rem Opens Notation Station in its own window (no address bar or tabs) using Chrome or Edge.
setlocal
set "APP=%~dp0Notation Station.html"
set "URL=file:///%APP:\=/%"
set "URL=%URL: =%%20%"
set "CHROME=%ProgramFiles%\Google\Chrome\Application\chrome.exe"
if not exist "%CHROME%" set "CHROME=%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"
if not exist "%CHROME%" set "CHROME=%LocalAppData%\Google\Chrome\Application\chrome.exe"
set "EDGE=%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"
if not exist "%EDGE%" set "EDGE=%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"
if exist "%CHROME%" (
  start "" "%CHROME%" --app="%URL%" --window-size=1400,900
) else if exist "%EDGE%" (
  start "" "%EDGE%" --app="%URL%" --window-size=1400,900
) else (
  start "" "%APP%"
)
endlocal
