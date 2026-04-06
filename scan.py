#!/usr/bin/envpython3
import os, stat

def scan(path):
    for root, dirs, files in os.walk(path):
        for f in files:
            full_path = os.path.join(root, f)
            try:
                file_stat = os.stat(full_path)
                #if file_stat.st_mode & stat.S_IWOTH:
                    #print(f"Word Writable-{full_path}")
                if file_stat.st_mode & stat.S_ISUID:
                    print(f"SUID {full_path}")
            except PermissionError:
                pass

scan("C:/", timeout=2)