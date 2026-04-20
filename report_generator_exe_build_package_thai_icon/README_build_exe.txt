วิธีสร้าง EXE บน Windows

1) แตกไฟล์ zip นี้ไว้ในโฟลเดอร์หนึ่ง
2) ติดตั้ง Python for Windows แล้วเปิดให้ใช้คำสั่ง py ได้
3) ดับเบิลคลิก build_exe_windows.bat
4) เมื่อเสร็จ จะได้ไฟล์:
   dist\โปรแกรมสร้างรายงานตรวจเลือก.exe

สิ่งที่เพิ่มในชุดนี้
- ตั้งชื่อไฟล์ EXE เป็นภาษาไทย
- ใส่ไอคอน report_icon.ico ให้แล้ว
- ใช้ PyInstaller แบบ onefile + windowed

หมายเหตุ
- หาก Windows ไม่มีฟอนต์ TH SarabunIT๙ โปรแกรมจะใช้ fallback ตาม logic ในโค้ด
- หากเจอ SmartScreen ให้กด More info > Run anyway
