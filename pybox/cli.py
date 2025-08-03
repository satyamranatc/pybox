# pybox.py

import sys
import os
import json
import subprocess

PYBOX_JSON = "pybox.json"
PYBOX_DIR = ".pybox"

def print_help():
    print("""
📦 PyBox CLI - Zero activation. Just code.

Usage:
  python pybox.py init             🔧 Initialize pybox.json
  python pybox.py i <package>      📥 Install package into .pybox/
  python pybox.py r <script.py>    🚀 Prepare script for PyBox run

Then run your script with:
  python pybox_bootstrap.py <script.py>
""")

def init():
    if os.path.exists(PYBOX_JSON):
        print("⚠️  pybox.json already exists.")
    else:
        with open(PYBOX_JSON, "w") as f:
            json.dump({"dependencies": {}}, f, indent=2)
        os.makedirs(PYBOX_DIR, exist_ok=True)
        print("✅ Created pybox.json and .pybox/ folder.")

def install(package_name):
    os.makedirs(PYBOX_DIR, exist_ok=True)

    print(f"📥 Installing '{package_name}'...")
    cmd = f"pip download {package_name} -d {PYBOX_DIR}"
    result = subprocess.run(cmd, shell=True)

    if result.returncode != 0:
        print(f"❌ Failed to install '{package_name}'")
        return

    with open(PYBOX_JSON, "r") as f:
        data = json.load(f)
    data["dependencies"][package_name] = "latest"
    with open(PYBOX_JSON, "w") as f:
        json.dump(data, f, indent=2)
    print(f"✅ Installed '{package_name}' into .pybox/")

def prepare(script_path):
    if not os.path.exists(script_path):
        print(f"❌ Script not found: {script_path}")
        return
    print("✅ Environment ready!")
    print(f"➡️  To run your script:")
    print(f"   python pybox_bootstrap.py {script_path}")

def main():
    if len(sys.argv) < 2 or sys.argv[1] in {"--help", "-h"}:
        print_help()
        return

    command = sys.argv[1]

    if command == "init":
        init()
    elif command == "i":
        if len(sys.argv) < 3:
            print("⚠️  Usage: python pybox.py i <package>")
        else:
            install(sys.argv[2])
    elif command == "r":
        if len(sys.argv) < 3:
            print("⚠️  Usage: python pybox.py r <script.py>")
        else:
            prepare(sys.argv[2])
    else:
        print(f"❓ Unknown command: '{command}'")
        print_help()

if __name__ == "__main__":
    main()
