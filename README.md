# ScamShield
Python 3.10+ web application. Extract ZIP, open this folder in VS Code, open Terminal > New Terminal and run `python main.py`. Open http://localhost:8000. No third-party dependencies. Stop with Ctrl+C. If port 8000 is occupied, stop the previous server first.

Try the English, Urdu, Roman Urdu and normal examples, then Analyze. History supports Undo and Clear. History is tab-local and disappears on refresh. Do not enter real private information; analysis sends text to the server.

Hosting: upload the folder contents to GitHub and connect a Python web service on Render. Build: `pip install -r requirements.txt`; start: `python main.py`. Select free plan if available. PORT is read from the environment. Not yet deployed. Standard-library HTTP server is intended for educational demos, not production.

Tests: `python -m unittest discover -s tests -v`. See docs/testing.txt. Browser visual interaction not tested.
