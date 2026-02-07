import subprocess
import sys

SCRIPT = "automation/generated_script.py"

def run():
    print("Executing automation script...")
    subprocess.run([sys.executable, SCRIPT], check=True)

if __name__ == "__main__":
    run()
