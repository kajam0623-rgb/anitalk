@echo off
set "NODE_DIR=%USERPROFILE%\AppData\Local\Microsoft\WinGet\Packages\OpenJS.NodeJS.LTS_Microsoft.Winget.Source_8wekyb3d8bbwe\node-v24.13.0-win-x64"
set "PATH=%NODE_DIR%;%PATH%"
call "%NODE_DIR%\npx.cmd" -y @modelcontextprotocol/server-puppeteer
