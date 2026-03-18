@echo off
cd /d "%~dp0"
"C:\Program Files\Git\bin\git.exe" init
"C:\Program Files\Git\bin\git.exe" add .
"C:\Program Files\Git\bin\git.exe" -c user.name="Darwin" -c user.email="darwin@agent.ai" commit -m "Initial commit - Darwin Agent v0.1"
"C:\Program Files\Git\bin\git.exe" remote add origin https://github.com/DarwinAI-Agent/darwin-agent.git
"C:\Program Files\Git\bin\git.exe" branch -M main
"C:\Program Files\Git\bin\git.exe" push -u origin main
pause
