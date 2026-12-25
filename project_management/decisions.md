# Decisions

| Decision | Other options | Reason |
|---|---|---|
| pygame-ce | MLX | Easy to install everywhere. We only use what MLX can also do. |
| Only `gfx.py` imports pygame | Use it everywhere | The rest can be tested without a window, and the library could be replaced. |
| Fixed timestep | Move by the time of each frame | Same speed on every computer, and no jump through a wall when it is slow. |
| Movement from cell to cell | Free movement with collisions | A character can't enter a wall, and turning at a crossing is easy. |
| Breadth-first search | A* | Every move costs the same, the mazes are small, and one search gives all the distances. |
| One adapter for the maze package | Call it where it is needed | The package can fail or change: only one file is concerned. |
| A stack of scenes | One big "if" on the current screen | The pause and the way back to the menu need no special code. |
| Losing a life when the time is up | Ending the game | Less frustrating, and the dots already eaten are kept. |
| Highscores in JSON | A database | Ten lines don't need more, and the file is readable. |
| Pictures written with letters | Image files | Nothing to load at run time, and drawn with `set_at` only. |
| PyInstaller, in a folder | A single file | Starts faster, and `config.json` stays easy to find and change. |
