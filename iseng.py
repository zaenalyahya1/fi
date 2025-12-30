import os
import platform

def shutdown_pc():
    system_name = platform.system()
    if system_name == "Windows":
        os.system("shutdown /s /t 1")
    elif system_name == "Linux" or system_name == "Darwin":
        os.system("shutdown -h now")
    else:
        print("Anjing Gk Bisa Tai, Hoki Lu")

shutdown_pc()
