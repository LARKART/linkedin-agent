"""Happy New Month motion-graphic video (narrated, brand-styled). Reusable each month.

Run on the 1st: `python3 make_newmonth.py` builds the clip for the CURRENT month and,
with LINKEDIN_ACCESS_TOKEN set (loaded from .env), publishes it. Pass --dry to only build.
Reuses the agent.video engine (gradient bg + Ken Burns + text overlays + xfade + gTTS)."""
import random
import sys
from pathlib import Path

from agent import config, linkedin, video

dry = "--dry" in sys.argv
now = config.state_now() if hasattr(config, "state_now") else __import__("datetime").datetime.now()
month = now.strftime("%B")
date = now.strftime("%Y-%m-%d")
slug = f"happy-new-month-{month.lower()}"

scenes = [
    {"kicker": "NEW MONTH", "line": "Happy New Month."},
    {"kicker": month.upper(), "line": "A fresh page. Same direction."},
    {"kicker": "THE PLAN", "line": "Automate one more handoff this month."},
    {"kicker": "THE PLAN", "line": "Remove the busywork. Keep the judgment."},
    {"kicker": "LARK AI", "line": "Let's build a quieter, faster workflow."},
]
narration = (
    "Happy new month. "
    "A new month is a fresh page, but the direction stays the same. "
    f"This {month}, pick one more handoff in your business and automate it. "
    "Take out the busywork. Keep the human judgment where it actually matters. "
    "Small changes, stacked over a month, are what quietly compound. "
    f"Here is to a calmer, faster {month}. Let's build."
)
caption = (
    "Happy new month.\n\n"
    "A new month is a fresh page, but the direction stays the same.\n\n"
    f"This {month}, pick one thing.\n\n"
    "One more handoff in your business that still runs on someone remembering to do it.\n\n"
    "Automate that one.\n\n"
    "Take out the busywork. Keep the human judgment where it actually matters.\n\n"
    "Small changes, stacked across a month, are what quietly compound.\n\n"
    f"Here is to a calmer, faster {month}.\n\n"
    "What is the one process you want off your plate this month?"
)

out_dir = Path(config.CAROUSELS).parent / "videos" / date / slug
out_dir.mkdir(parents=True, exist_ok=True)

audio = video._tts(narration, out_dir / "vo.mp3")
total = video._audio_duration(audio) if audio else None
n, xf = len(scenes), 0.5
per = min(max(((total + (n - 1) * xf) / n) if total else 4.0, 3.0), 10.0)

bg = out_dir / "bg.png"
video._gradient_bg(bg, seed=random.randint(1, 10**6))

clips = []
for i, s in enumerate(scenes):
    ov = video._text_overlay(s["kicker"], s["line"], i, n, out_dir / f"ov{i}.png")
    clips.append(video._scene_clip(bg, ov, per, out_dir / f"scene{i}.mp4", variant=i))

silent = out_dir / f"{slug}.mp4"
video._concat_xfade(clips, silent, dur=per)

final = silent
if audio:
    final = out_dir / f"{slug}-narrated.mp4"
    video._mux(silent, audio, final)
print("VIDEO:", final, "| dur~", round(total or 0, 1), "s")

if dry:
    print("dry run: not publishing")
else:
    res = linkedin.create_post(caption, video=final, title=f"Happy New Month — {month}", publish=True)
    print("PUBLISHED:", res)
