# Team

## Who did what

| Person | Work |
|---|---|
| schanqou | Visualisation, parsing |
| moboulir | Engine |

The use of AI is described in the [README](../README.md#use-of-ai).

## How decisions were made

- The project was cut into phases, and each one ended with a game that runs.
- Each phase had its own branch. It was read before it was merged into `develop`.
- The choices and their reasons are in [decisions.md](decisions.md).
- The architecture and the order of the phases were discussed with the AI
  assistant, then approved by schanqou before the work started.

## How issues were handled

- A bug was first reproduced, then fixed, then tested again. The list is in
  [tests.md](tests.md).
- The difficulty was adjusted after measuring simulated games.
- Example: while playing, schanqou saw that the characters of the main menu
  were smaller after the last levels. The images were shared with the game and
  kept the size of the last maze. The menu now asks for its own size.
