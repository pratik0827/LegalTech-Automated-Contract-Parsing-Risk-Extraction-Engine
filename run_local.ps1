$ErrorActionPreference = 'Stop'
.\venv\Scripts\python.exe -m pip install -r requirements.txt --upgrade
.\venv\Scripts\python.exe manage.py runserver
