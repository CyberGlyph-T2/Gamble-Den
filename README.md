# The Den

A pixel art "building" for a crew of AI sports-betting analysts. Every sport has its own room with one director and four analysts. A Head Boss runs the directors, and final picks go to the owner in the boardroom.

Live site (hosted on Higgsfield): https://gamble-den-hq.higgsfield.app

This repo is a backup of the parts we wrote. The full app (React 19 + TanStack Start on a Cloudflare Worker) lives in the Higgsfield website builder, so the scaffold files are not copied here.

## Layout

- `site/src/den/rooms.ts` is the building map. It holds every room, its clickable stations, its seats (with roles: boss, director, analyst, owner, reception, guest) and the staff placed on those seats. Coordinates are percentages of the 1344x752 room image.
- `site/src/routes/index.tsx` is the page. Rooms are picked with `?room=<id>`.
- `site/src/den/den.css` holds all the styles.
- `site/public/assets/` holds the hand-drawn rooms (tennis, ufc, racing, soccer), character sprites and character sheets.
- `art/` holds the Python (Pillow) scripts that draw the rooms and characters. Run `python3 art/rooms.py <outdir>` and `python3 art/chars.py <outdir>`.

## Sprites

Each character is a 6-frame strip, with 16x24 px per frame, in this order: front, talk, walk1, walk2, back, sit.

## AI-generated room art (not in this repo)

These rooms were generated with Higgsfield and are served by the live site at `/assets/<name>.png`: `den` (lobby), `nrl`, `nfl`, `baseball` (MLB), `nba`, `nhl`, `boardroom`, `breakroom`.
