import os
import shutil

def quarantine_files(file_list, quarantine_dir='quarantine'):
    os.makedirs(quarantine_dir, exist_ok=True)
    for file in file_list:
        try:
            shutil.move(file, os.path.join(quarantine_dir, os.path.basename(file)))
        except Exception:
            continue