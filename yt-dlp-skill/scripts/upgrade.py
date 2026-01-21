import subprocess
import sys

def main():
    print("Upgrading yt-dlp...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-U", "yt-dlp"])
    print("Upgrade complete.")

if __name__ == "__main__":
    main()
