Set WinScriptHost = CreateObject("WScript.Shell")
' This runs the python app and the 0 at the end hides the window
WinScriptHost.Run ".\.venv\Scripts\python.exe app.py", 0
Set WinScriptHost = Nothing