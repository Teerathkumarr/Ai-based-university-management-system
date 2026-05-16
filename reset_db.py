import os
import glob

if os.path.exists('db.sqlite3'):
    os.remove('db.sqlite3')
    print("Deleted db.sqlite3")

for path in glob.glob('*/migrations/00*.py'):
    os.remove(path)
    print(f"Deleted {path}")
