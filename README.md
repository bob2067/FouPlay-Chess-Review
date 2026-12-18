# Fou Play

Chess game review and opening practice in a single HTML file. Everything runs in your browser: Stockfish analyzes your games on your own computer, and nothing is uploaded anywhere.

![Fou Play home screen](docs/home.png)

## Features

**Game review**
- Load your recent games by chess.com username, or paste or upload any PGN
- Stockfish 10 grades every move, from Brilliant and Great through Inaccuracy, Mistake, Miss and Blunder, with an eval bar, an evaluation graph and accuracy scores
- Opening book moves from the Lichess openings dataset
- Try your own side lines, and draw arrows and circles with right-click

**Openings**
- 25 named openings, 12 for White and 13 for Black, each with a description and a "How to play it" guide
- Practice against a bot that plays only that opening's theory, with hints and take-backs
- Gambit branches for the King's, Evans and Queen's Gambits
- After the theory runs out, play on against Stockfish at any strength from 250 to 3000 Elo

![Reviewing a game](docs/review.png)

## Use it

Download `index.html` and open it in Chrome, Edge or Firefox. That's it: no install, no server, and it works offline (except the chess.com lookup).

To host it for free with GitHub Pages: in this repo go to **Settings → Pages**, choose **Deploy from a branch**, pick `main` and `/ (root)`, and save. The site appears at `https://<your-username>.github.io/fou-play/`.

## Privacy

The page makes no network requests except one: if you type a chess.com username, it fetches that player's public games from chess.com's public API. The last username you entered, the sound setting and your bot level are remembered in your own browser's local storage. There are no analytics, cookies or accounts.

## Sounds

The move, capture and notify sounds are synthesized from scratch by [`tools/make_sounds.py`](tools/make_sounds.py), so you can regenerate or tweak them.

## Credits and licenses

Fou Play is free software under the **GNU General Public License v3 or later** ([LICENSE](LICENSE)), because it includes the Stockfish engine, which is GPL. It includes:

| Component | Author | License |
|---|---|---|
| [Stockfish](https://stockfishchess.org) 10, built for browsers as [Stockfish.js](https://github.com/nmrugg/stockfish.js) | The Stockfish developers; Nathan Rugg | GPL v3 |
| [chess.js](https://github.com/jhlywa/chess.js) | Jeff Hlywa | BSD 2-Clause ([text](licenses/BSD-2-Clause-chess.js.txt)) |
| Chess pieces ("cburnett") | Colin M.L. Burnett | GPL v2 or later |
| [Playfair Display](https://github.com/clauseggers/Playfair-Display), embedded as a subset named "Fou Serif" | Claus Eggers Sørensen | SIL Open Font License 1.1 ([text](licenses/OFL-1.1-Playfair-Display.txt)) |
| Opening names and lines | [Lichess chess-openings](https://github.com/lichess-org/chess-openings) | CC0 |

See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) for details and links to the engine's source code.

Not affiliated with or endorsed by Chess.com, Lichess or the Stockfish project.
