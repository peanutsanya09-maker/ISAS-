from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
BUILD = ROOT / "build"


def run_pyinstaller(args: list[str]) -> None:
    command = [sys.executable, "-m", "PyInstaller", *args]
    print(" ".join(command))
    subprocess.run(command, cwd=ROOT, check=True)


def main() -> None:
    if DIST.exists():
        shutil.rmtree(DIST)
    if BUILD.exists():
        shutil.rmtree(BUILD)

    run_pyinstaller(
        [
            "--noconfirm",
            "--clean",
            "--onedir",
            "--name",
            "ISAS_Backend",
            "--paths",
            str(ROOT / "ISAS"),
            "--add-data",
            f"{ROOT / 'ISAS' / 'app' / 'static'};app/static",
            "--hidden-import",
            "psycopg2",
            "--hidden-import",
            "google.genai",
            str(ROOT / "ISAS" / "main.py"),
        ]
    )

    run_pyinstaller(
        [
            "--noconfirm",
            "--clean",
            "--onedir",
            "--windowed",
            "--name",
            "ISAS_Frontend",
            "--paths",
            str(ROOT / "ISAS" / "gui"),
            str(ROOT / "ISAS" / "gui" / "app.py"),
        ]
    )

    print(f"Backend:  {DIST / 'ISAS_Backend' / 'ISAS_Backend.exe'}")
    print(f"Frontend: {DIST / 'ISAS_Frontend' / 'ISAS_Frontend.exe'}")


if __name__ == "__main__":
    main()
