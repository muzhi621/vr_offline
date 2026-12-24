@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Starting offline panorama server...
start "" "http://127.0.0.1:8765/h5/app/cgc53hz27ncy/preview?p=w9h7i%%2B1d7TlL6VA%%2BeO2bHkcLXWnBoplduPALwP2qVxWWFcqaeFLZh%%2FwK3FbmQOzU"
python offline_server.py
