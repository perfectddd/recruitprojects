@echo off
chcp 65001 >nul
setlocal

echo ============================================
echo   สร้างไฟล์ EXE โปรแกรมสร้างรายงานตรวจเลือก
echo ============================================
echo.

where py >nul 2>nul
if errorlevel 1 (
  echo ไม่พบคำสั่ง py กรุณาติดตั้ง Python for Windows ก่อน
  pause
  exit /b 1
)

py -3 -m pip install --upgrade pip
py -3 -m pip install -r requirements_build.txt

py -3 -m PyInstaller ^
  --noconfirm ^
  --clean ^
  --onefile ^
  --windowed ^
  --name "โปรแกรมสร้างรายงานตรวจเลือก" ^
  --icon "report_icon.ico" ^
  --collect-all openpyxl ^
  report_generator.py

echo.
if exist "dist\โปรแกรมสร้างรายงานตรวจเลือก.exe" (
  echo สร้างเสร็จแล้ว: dist\โปรแกรมสร้างรายงานตรวจเลือก.exe
) else (
  echo ยังไม่พบไฟล์ EXE กรุณาตรวจสอบข้อความ error ด้านบน
)
pause
