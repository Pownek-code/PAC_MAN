# Risks

| Risk | Likelihood | Impact | What we did |
|---|---|---|---|
| The maze package fails or returns a wrong maze | medium | high | Every maze is checked, and an error becomes a message. |
| The configuration is broken or changed during the defense | high | high | Every value is checked and replaced if needed. Tested with 3000 random files. |
| The highscore file is damaged | low | medium | It is put aside, not erased. Saving writes a new file, then swaps it. |
| A forbidden pygame function is used | medium | high | pygame is only in `gfx.py`, so it is easy to check. |
| The game is too hard to finish | high | medium | Deaths and times measured by simulation, then speeds, sizes and time adjusted. |
| The package doesn't work on another system | high | medium | `make package` must be run on each system. So far it was only tested on Linux. |
| Working alone on a project for two | high | medium | Small phases that always end with a game that runs. |
