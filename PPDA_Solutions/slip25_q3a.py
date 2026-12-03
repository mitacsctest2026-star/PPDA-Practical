# Slip 25 - Question 3a: Backup files from one directory to another
import os
import shutil

source = input("Source folder (Enter = source_dir): ") or "source_dir"
backup = input("Backup folder (Enter = backup_dir): ") or "backup_dir"

# create a demo source folder when the default one is missing
if source == "source_dir" and not os.path.exists(source):
    os.makedirs(source)
    with open(os.path.join(source, "notes.txt"), "w") as f:
        f.write("demo file\n")

if not os.path.isdir(source):
    print("Source folder not found")
else:
    os.makedirs(backup, exist_ok=True)
    for name in os.listdir(source):
        path = os.path.join(source, name)
        if os.path.isfile(path):
            shutil.copy2(path, os.path.join(backup, name))
            print("Copied:", name)
    print("Backup complete")
