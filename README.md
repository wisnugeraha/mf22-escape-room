# The Clockmaker's Vault — Escape Room

An original one-room escape game for make.fun `best-escape-room-game-20261221-1600`.
Static files under `game/` (single `index.html`, canvas, no network, no libraries),
played in desktop Chrome with mouse + keyboard.

## Play
`node serve.ts` then open http://localhost:8080 — or open `game/index.html` directly.

You are locked in a clockmaker's vault. The iron door has **three locks**:
1. **Keypad** — the grandfather clock stopped at a tell-tale time (clue in plain sight).
2. **Chain winch** — needs a crank handle hidden in the room.
3. **Iron keyhole** — the key is inside a three-dial safe; the harbour painting
   (ships / gulls / lighthouses) is the combination, hiding in plain sight.

Search the desk, bookshelf, vent and rug; tools you find appear in the inventory bar
(brass key, screwdriver, magnifier, torn note, crank, iron key). Hover highlights
hotspots; `Tab`/`←→` + `Enter` works keyboard-only, `H` = hint, `Esc` closes panels,
digits type the keypad code, `↑↓` turn safe dials. WebAudio clicks/chimes, timer,
hint counter, dawn escape ending with play-again.

## Hand-in
`main.ts` (Node 22, stdlib only) copies `game/` + `screenshots/` to `/output`
(`MAKEFUN_OUTPUT_DIR` outside the grader) and writes `dossier.json` via the
unchanged vendored `vendor/makefun-game.ts`. Screenshots in `screenshots/` are real
headless-Chrome renders of `?shot=cover|keypad|dial|win` game states at 1280×720.

MIT licensed (see LICENSE). All art, names and sounds are original, drawn/synthesised in code.

[![make.fun](https://make.fun/badge/best-escape-room-game-20261221-1600.svg)](https://make.fun/bounty/best-escape-room-game-20261221-1600?utm_source=github&utm_medium=readme&utm_campaign=best-escape-room-game-20261221-1600)
[![rank](https://make.fun/badge/best-escape-room-game-20261221-1600/wisnugeraha/mf22-escape-room/rank.svg)](https://make.fun/bounty/best-escape-room-game-20261221-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-escape-room-game-20261221-1600)
[![reward](https://make.fun/badge/best-escape-room-game-20261221-1600/wisnugeraha/mf22-escape-room/reward.svg)](https://make.fun/bounty/best-escape-room-game-20261221-1600?utm_source=github&utm_medium=readme&utm_campaign=best-escape-room-game-20261221-1600)
