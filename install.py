"""Set the course up on your own computer. Open a terminal in this folder and run:

    Mac or Linux:   python3 install.py
    Windows:        py install.py

It makes a private Python environment in a folder named .venv, installs the course's packages into it,
asks for the settings from your instructor and checks your connection. Nothing outside this folder changes.
Run it again whenever you like: it only does what is still missing.

Later, to run a course command with that environment, put it after install.py:

    python3 install.py update        (the same as: python -m bootcamp update)
"""
import os
import subprocess
import sys
import venv
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENVIRONMENT = HERE / ".venv"
PYTHON = ENVIRONMENT / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
SYNCED = ("onedrive", "google drive", "googledrive", "cloudstorage", "icloud", "mobile documents", "dropbox")


def pip(*arguments: str) -> None:
    subprocess.run([str(PYTHON), "-m", "pip", "install", "--quiet", "--disable-pip-version-check", *arguments],
                   cwd=HERE, check=True)


def main() -> int:
    if sys.version_info < (3, 10):
        print(f"This course needs Python 3.10 or newer, and this is Python {sys.version.split()[0]}.\n"
              "Install the current Python from https://www.python.org/downloads/ and run this again.")
        return 1
    if any(mark in str(HERE).lower() for mark in SYNCED) and "--here" not in sys.argv:
        print(f"This folder is inside a folder that syncs to the cloud:\n  {HERE}\n"
              "Python runs very slowly from synced folders. Move the course folder somewhere that does not sync,\n"
              "such as your home folder, and run this again there. (To install here anyway, add --here.)")
        return 1
    commands = [argument for argument in sys.argv[1:] if argument != "--here"]

    if not PYTHON.exists():
        print("1 of 3  Making a private Python environment in .venv ...")
        venv.create(ENVIRONMENT, with_pip=True)
    else:
        print("1 of 3  The Python environment in .venv is already there.")
    ready = ENVIRONMENT / ".course-installed"
    wanted = (HERE / "requirements.txt").read_text(encoding="utf-8")
    if not ready.is_file() or ready.read_text(encoding="utf-8") != wanted:
        print("2 of 3  Installing the course's packages. This takes a few minutes the first time ...")
        try:
            pip("-r", "requirements.txt")
            pip("-e", ".")
        except subprocess.CalledProcessError:
            print("\nThe install stopped with the error shown above. Check your internet connection and run this again.")
            return 1
        ready.write_text(wanted, encoding="utf-8")
    else:
        print("2 of 3  The course's packages are already installed.")

    print("3 of 3  Your settings and a connection check\n")
    done = subprocess.run([str(PYTHON), "-m", "bootcamp", *commands], cwd=HERE).returncode
    if done == 0 and not commands:
        print("\nIn VS Code, open sessions/01/lesson.ipynb. When it asks you to select a kernel,\n"
              "choose Python Environments, then the one named .venv.")
    return done


if __name__ == "__main__":
    sys.exit(main())
