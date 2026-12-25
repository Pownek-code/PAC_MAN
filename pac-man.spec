# Recipe to build the game with PyInstaller: make package
#
# The result is a folder with the game, Python and pygame together, and the
# same folder as a .zip. It only runs on the system it was built on.
import platform
import shutil
from pathlib import Path

analysis = Analysis(["pac-man.py"])
program = EXE(
    PYZ(analysis.pure),
    analysis.scripts,
    exclude_binaries=True,
    name="pac-man",
)
COLLECT(program, analysis.binaries, analysis.datas, name="pac-man")

# The player can read and change these files, so they go next to the program.
folder = Path(DISTPATH) / "pac-man"
shutil.copy("config.json", folder)
shutil.copy("HOW_TO_PLAY.txt", folder)
shutil.make_archive(
    f"{DISTPATH}/pac-man-{platform.system().lower()}",
    "zip", DISTPATH, "pac-man",
)
