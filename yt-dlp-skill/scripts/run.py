import os
import sys
import subprocess
import venv
from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent.absolute()
VENV_DIR = SKILL_DIR / ".venv"

def setup_env():
    if not VENV_DIR.exists():
        print(f"Creating virtual environment in {VENV_DIR}...")
        venv.create(VENV_DIR, with_pip=True)

    # Path to the python executable in the venv
    if sys.platform == "win32":
        python_exe = VENV_DIR / "Scripts" / "python.exe"
    else:
        python_exe = VENV_DIR / "bin" / "python"

    # Install yt-dlp if not present (simple check, or just always upgrade)
    # To be faster, we can check if it's importable, but pip is usually fast enough to check
    subprocess.check_call([str(python_exe), "-m", "pip", "install", "-q", "--disable-pip-version-check", "yt-dlp"])
    
    return python_exe

def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/run.py <script_name> [args...]")
        sys.exit(1)

    python_exe = setup_env()
    
    target_script = sys.argv[1]
    script_path = SKILL_DIR / "scripts" / target_script
    
    if not script_path.exists():
        print(f"Error: Script {target_script} not found in {SKILL_DIR}/scripts")
        sys.exit(1)

    # Run the target script with the venv python
    cmd = [str(python_exe), str(script_path)] + sys.argv[2:]
    
    try:
        subprocess.check_call(cmd)
    except subprocess.CalledProcessError as e:
        sys.exit(e.returncode)

if __name__ == "__main__":
    main()
