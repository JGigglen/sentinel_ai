@echo off
:loop
:: Run the app and wait for it to finish/crash
python app.py
:: Wait 5 seconds before restarting to prevent CPU thrashing
timeout /t 5 /nobreak >nul
goto loop