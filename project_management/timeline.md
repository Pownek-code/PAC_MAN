# Timeline

The dates come from the git history.

| Phase | Goal | Branch merged into develop | Done |
|---|---|---|---|
| - | First version of the project, abandoned later | | 23 October 2026 |
| 0 | Restart from zero: tools, dependencies, lint | | 24 December 2026 |
| 1 | Window, game loop, fixed timestep | | 24 December 2026 |
| 2 | Small maze, player movement | | 24 December 2026 |
| 3 | Dots, score, winning | `feat/rules` | 25 December 2026 |
| 4 | Ghosts and lives | `feat/ghosts` | 25 December 2026 |
| 5 | Mazes from the assigned package | `feat/mazes` | 25 December 2026 |
| 6 | Menu, pause, score bar, end screens | `feat/screens` | 25 December 2026 |
| 7 | Settings and saved highscores | `feat/config` | 25 December 2026 |
| 8 | Ten levels, time limit, cheat mode | `feat/levels` | 25 December 2026 |
| 9 | Pictures, animations, difficulty | `feat/polish` | 25 December 2026 |
| 10 | Package and documents | `feat/delivery` | 28 December 2026 |

## Compared to the plan

The order of the phases was decided at the start and was followed. Two things
changed on the way:

- The difficulty was planned for phase 9 only. It was adjusted in phases 5 and 8
  too, because each bigger maze made the game too hard.
- The time limit was planned at 90 seconds, as in the subject. It became 150 after
  measuring how long a level takes.

## Last steps

- [x] Upload the package to itch.io
- [x] Move the finished project to `main`
