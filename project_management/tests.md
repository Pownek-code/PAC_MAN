# Tests

The world has no graphics, so it can be tested by simulation: a small program
plays by itself, much faster than a person.

## What was tested

| Feature | Test | Result |
|---|---|---|
| Lint | `make lint` before each commit since phase 3 | ok |
| Movement | Simulated games: nobody crosses a wall or jumps | ok |
| Ghosts | They chase, run away, are eaten and come back after 5 seconds | ok |
| Lives | A touch takes one life, and the game ends at 0 | ok |
| Mazes | 240 mazes of 8 sizes: every open cell can be reached | ok |
| Maze errors | Impossible sizes, wrong mazes, missing package | message, no crash |
| Screens | Every screen opened with simulated keys | ok |
| Pause | Nobody moves, then the game goes on | ok |
| Random keys | Thousands of frames with random keys | no crash |
| Settings | Shipped file, broken files, 3000 random ones | message, no crash |
| Highscores | Saved and read again, damaged files, impossible folder | ok |
| Levels | The ten levels in order, with lives and score kept | ok |
| Time limit | It takes a life, and the dots stay eaten | ok |
| Cheats | Each one, switched on and off | ok |
| Package | On Linux, outside the project: ten levels with real keys, using the "next level" cheat | ok |
| Package on macOS and Windows | | not tested |

## Bugs found and fixed

| Phase | Problem | Fix |
|---|---|---|
| 3 | Turning back just before a dot ate it anyway | Use the exact position of the player instead of their cell |
| 5 | Level 1 was too hard on a real maze: the test program lost 20 games out of 20 | Faster player and slower ghosts |
| 8 | 90 seconds were not enough, even for a test program that can't die | 150 seconds, and mazes that start small and grow |
| 9 | The ghosts of the last levels had the same speed as in the first one | Their speed grows level after level |
| 9 | After losing a life, the game started again at once | "Ready!" is shown for 1.5 seconds |
