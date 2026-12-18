# Third-party notices

`index.html` bundles the following works. Their notices are also kept in a comment at the top of `index.html`.

## Stockfish 10 (via Stockfish.js)

- Engine: Stockfish 10 by the Stockfish developers, https://github.com/official-stockfish/Stockfish (source for this version: tag `sf_10`)
- Browser build: Stockfish.js by Nathan Rugg, https://github.com/nmrugg/stockfish.js
- License: GNU General Public License v3 (see `LICENSE`)
- Embedded unmodified in `index.html` as a WebAssembly build (`<script id="sf-wasm-src">` and `<script id="sf-wasm-bin">`) and an asm.js fallback (`<script id="sf-src">`). The source code for these builds is available at the links above.

## chess.js

- By Jeff Hlywa, https://github.com/jhlywa/chess.js
- License: BSD 2-Clause, full text in `licenses/BSD-2-Clause-chess.js.txt`, and kept in the first `<script>` of `index.html`.

## Chess piece images ("cburnett")

- By Colin M.L. Burnett
- License: GNU GPL v2 or later, used here under GPL v3.

## Playfair Display (embedded as "Fou Serif")

- By Claus Eggers Sørensen, https://github.com/clauseggers/Playfair-Display
- License: SIL Open Font License 1.1, full text in `licenses/OFL-1.1-Playfair-Display.txt`.
- The embedded font is a subset of Playfair Display Regular. It has been renamed "Fou Serif" because the license reserves the name "Playfair Display" for unmodified versions.

## Opening names and lines

- From the Lichess chess-openings dataset, https://github.com/lichess-org/chess-openings
- License: CC0 (public domain)

## Sounds

- Move, capture and notify sounds: synthesized for this project by `tools/make_sounds.py` (GPL v3 or later, like the rest of the project).
