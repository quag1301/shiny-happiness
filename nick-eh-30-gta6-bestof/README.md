# GTA 6 Turned Nick Eh 30 Into a Monster — best-of (Day 1 → Day 10)

A 9-minute progression best-of of NickEh30's "FAMILY FRIENDLY GTA 6!" streams (Twitch, Nov 18–27 2026).
A **Family Friendly Meter** tracks the descent from 100% on Day 1 to 0% on Day 10.

- `out/NickEh30_GTA6_Monster_BestOf_720p.mp4`: 720p copy, small enough for git (the 1080p30 master is ~586 MB and is kept out of git)
- `out/thumbnail.png`: 1920×1080 thumbnail

## How the clips were picked
1. Listed the 10 GTA VI VODs and the 128 most-viewed GTA clips through Twitch GQL (`data/gta_clips.json`).
2. Grouped clips into 110 windows (`data/clusters.json`) and pulled audio straight from each VOD's `audio_only` m3u8 (`cut.py` downloads only the fMP4 segments that cover the range).
3. Transcribed every window with AssemblyAI (`aai.py`, word-level timings, saved in `data/transcripts/`), plus the Day 1 intro and the Day 10 sign-off.
4. Picked the lines that tell the "family friendly → monster" story, and checked visual-only clips with 360p contact sheets.
5. `edl.py` is the edit list. Each cut is anchored to exact transcript phrases (`resolve.py`/`ph.py`), so cut points land on word boundaries.

## Render (`render.py`)
- Pulls 1080p60 straight from the VOD m3u8 for each cut and outputs 1080p30 H.264 + AAC.
- Captions are only on Nick's lines (Luckiest Guy font, via ASS/libass), timed from AssemblyAI word timestamps.
- Swears are auto-bleeped with a 1 kHz tone and starred in captions (the "family friendly" bit).
- Spicy cutscenes (Day 1 bed and club scenes, Day 5 film set) get a full-frame blur with the facecam kept sharp and a "FAMILY FRIENDLY FILTER ✓ ON ✓" label.
- Day cards animate the meter; the title and end cards are drawn with PIL; booms are synthesized with ffmpeg `aevalsrc`.
- Final pass applies `loudnorm` at I=-14 LUFS (YouTube target).

## Timeline
| | Beat |
|---|---|
| Cold open | "Welcome to my family-friendly playthrough…" → 10 days later: crutch guy + tongue out → "See your friend right there? You will be joining him." → title |
| Day 1 – The Promise | "most family-friendly way possible", "please let the first mission be family friendly", Blood & gore 3/3, "Did I kill her? My bad", "please let this door be family friendly… my family friendly eyes", the "NicholasEh30" reaction |
| Day 2 | dog: "what have I done?", robbing the grandma on a scooter, "least family-friendly you will ever see me" → wheelie crash |
| Day 3 | "Motorcycle incident", tower karma: WASTED → "I should have just shot her" |
| Day 4 – Villain Arc | "My villain arc starts now", "All I needed was $20", "Clean that blood off the street… allow me to show you" |
| Day 5 | Dogman Easter egg, "I pressed participate" (blurred), "Back to family-friendly GTA 6" |
| Day 6 | "I'm still family friendly, okay? Don't clip it", "not keeping it family friendly on these roads", the Nick Eh 30 classic on Grandpa, "fully gone unfamily friendly" |
| Day 7 – Psycho | "How Twitter thinks I react", beach rampage, sacrifice ritual, "family-friendly emergency" |
| Day 8 – No Witnesses | "no one's around to witness anything", Lucia + electricity, "I sent Lucia to jail" |
| Day 9 – Vice City Reaper | train doors, chat's propeller idea, "Vice City Reaper strikes again" |
| Day 10 – Full Monster | "GTA is really rubbing off on me" → "Never back down, never give up, and keep on being awesome." → 0% end card |

## Re-running
The scripts expect a working folder `nick/` next to them (gitignored) holding `pl_<vod>.txt` (from `m3u8.py <vod>`), `clusters.json` and `audio/cNNN.json` transcripts (copies are in `data/`).
Set `ASSEMBLYAI_API_KEY` in the environment; the key is never stored in the repo. Run `python3 resolve.py` to print the cut list, then `python3 render.py` to build `nick/render/FINAL.mp4`.
