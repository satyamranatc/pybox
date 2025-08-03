# pybox_bootstrap.py

import sys
import os

box_path = os.path.join(os.getcwd(), ".pybox")

if os.path.exists(box_path):
    for filename in os.listdir(box_path):
        if filename.endswith(".whl") or filename.endswith(".tar.gz"):
            sys.path.insert(0, os.path.join(box_path, filename))

print("✅ PyBox environment injected. Now running your code...")
