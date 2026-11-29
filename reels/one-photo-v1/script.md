# Bopli reel — "One photo" (v4)

Remake of a reference reel (t1mline, "Claude as a director", 60 s, 16:9).
Same story shape, rewritten for Bopli. Format: 9:16, 1080×1920, ~51 s, English VO.

## How the reference is built → how this one maps

| # | Reference beat | Bopli beat |
|---|---|---|
| 1 | Hook: "What if Claude could make this? Not as an editor — as a director." | "What if your mom could see you all day? Not in a chat. On her home screen." |
| 2 | Corkboard of comments: "what's the prompt?" → stamp **WRONG QUESTION** | Wall of family-chat bubbles: "how are you?", "all good?", "send a pic!" → stamp **WRONG QUESTION** |
| 3 | "There is no magic prompt" → typed prompts give slop / "Thinking…" | "There's no perfect text" → "all good" → "ok", a call nobody picks up |
| 4 | "The difference? A director." → 01 script, 02 storyboard … | "The difference? One photo." → 01 snap, 02 widget, 03 all day |
| 5 | "SAME AI, different DIRECTOR." | "SAME MILES, way CLOSER." |
| 6 | Proof: "made with that exact skill" | Proof: mom's home screen, 8:02, you with your coffee |
| 7 | 75 % skill / 25 % you | 1 second Bopli / 86,399 seconds you |
| 8 | CTA: comment, first 100 free | CTA: coming to iPhone and Android, join the waitlist, link in bio |

## Voiceover

Read in short phrases, each with its own pace; `/` marks a pause.

1. What if… / your mom could see you… / all day?
2. Not in a chat. / Right on her home screen.
3. Every family chat asks the same thing.
4. "How are you?" "All good?" "Send a pic!"
5. Wrong question.
6. There's no perfect text.
7. You type, "all good." / They read: "okay."
8. You call. / Nobody picks up.
9. The difference? / One photo.
10. Snap it in the morning.
11. It lands in their widget.
12. And it stays there… all day.
13. Like being in the room.
14. Same miles apart. / Way closer.
15. Mom's home screen, 8:02. / You, with your coffee.
16. Bopli takes one second.
17. The other 86,399? / You just live your day.
18. Bopli is coming to iPhone and Android.
19. Join the waitlist.
20. Link in bio.

## Concept

**One photo carries the whole film.** A blue rounded square (the Bopli widget shape) is the
thing that survives every cut: it is the chat bubble that gets stamped, the camera shutter,
the photo that flies into the widget, the timer that counts the day, and the button in the end card.

Look: Bopli brand — white ground, blue `#1D7CF2`, ink `#3C3C3C`, Nunito 800, the fish mascot.
Small elements, big white ground. Hard-cut bursts only on the chat bubbles and the stamp.

## On-screen text (big type)

- WHAT IF… / ALL DAY?
- WRONG QUESTION (stamp)
- NO PERFECT TEXT
- THE DIFFERENCE? / ONE PHOTO.
- 01 SNAP · 02 WIDGET · 03 ALL DAY
- SAME MILES, / way CLOSER.
- 1 s BOPLI · 86,399 s YOU
- Bopli · Coming to iPhone and Android · Join the waitlist · bopli.jergusino.com

## Production

- **Render:** `reel-one-photo-v4.mp4`, 1080×1920, 30 fps, H.264 + AAC, loudness −14 LUFS.
- **Safe zones:** the whole picture is scaled to 82 % and moved up and left, so content stays between
  y 240 and 1450 and left of x 905: clear of the caption at the bottom, the like/comment icons on the
  right and the header at the top.
- **Composition:** `src/comp.html`, one HTML file where every frame is `__seek(t)`. Captured with
  Playwright at 120 fps (`src/render.js`), 2-of-4 frame blend = 180° shutter motion blur, out at 30 fps.
  The animation is authored on a fixed timeline; `src/warp.js` maps real time onto it so each phrase of
  the VO starts exactly on its visual beat.
- **Voiceover:** Kokoro TTS (open model, voice `af_heart`), `src/vo2.py`: 32 phrases, each with its own
  speed (0.88–1.08) and pause, so the read breathes instead of running at one flat pace. "Bopli" is spelled
  `Bop-lee` for the TTS. Timings in `vo-timings-v4.json`.
- **Sound:** `src/score.py`. No music. Recorded sound effects from SoundKit by Soundza (CC0, non-AI):
  air and cloth whooshes, mouth and bubble pops, keyboard and mouse clicks, a camera shutter, bass thumps,
  a short riser and a logo sting, matched to the reference reels' style (whoosh / riser / impact / pop / click).
  Each sound is placed on its marked hit point, loudness-matched, gain and pan only, and sits under the
  voice (about 4 dB lower than v3). List in `sfx-credits.txt`.
- **Photos:** Adobe Stock, free tier, licensed on the Adobe account:
  569336104 (you, selfie with coffee), 156878050 (Marek, Naples), 485090004 (Tomas), 327236062 (mom).
- **Brand:** app icon = white fish on `#6CC4F4`; text accent and button `#1D7CF2`; Nunito.

## Caption (Instagram)

What if your family could see you all day — without one more "all good?" text?

Bopli: one photo in the morning. It sits on your family's home screen all day.
Coming to iPhone and Android. Join the waitlist — link in bio.

Send this to someone who lives far from home.

#bopli #longdistancefamily #homescreenwidget #familytime
