"""Best AI Shorts Formula: writes the rerunnable formula to /output/entry.txt.

No input, no network. The entry locks the first-2-seconds hook, the caption
system, a retention beat map with re-hooks and a looping ending, toolchain
settings, a beat-by-beat application to one example, and series locks.
"""

import os

ENTRY = """LOCK THE HOOK, LOOP THE ENDING
The Rerunnable AI Shorts Formula (35-45 seconds, vertical 9:16)

One rule governs everything below: a Short is not a small video, it is a
single open loop that pays off late and then re-opens itself. Every choice
-- frame, line, caption, cut, sound -- either opens the loop, tightens it,
or pays it. If a beat does none of the three, delete it. Run this formula
unchanged on any topic; only the nouns change.

============================================================
1. THE FIRST 2 SECONDS: FRAME + LINE + OPEN LOOP (THE LOCK)
============================================================
The viewer decides before your title is read, so frame 1 must already be
the middle of a problem, never an intro, logo, greeting, or establishing
shot.

Exact frame (0.00s, frozen on screen before any motion):
- Subject fills 60-75% of the frame, eyes or key object on the upper-third
  line, looking at camera or at the problem -- never at nothing.
- One readable anomaly in frame: a number, a red warning, a before/after
  split, an object where it should not be. If the frame works as a muted
  thumbnail with the sound off, it works.
- No empty headroom, no wide shot. Crop until it feels slightly too close.
- Motion starts at 0.10-0.25s (push-in, hand entering frame, screen
  refreshing). A static first second reads as an ad; a moving anomaly
  reads as a story already in progress.

Exact line (spoken, finished by 2.00s, 7-11 words):
Template: [I / My AI] + [did a forbidden or surprising action] +
[constraint or deadline] + [withheld result].
- Say the action, hide the outcome. "I let my AI farm a testnet while I
  slept" works; "here is what happened" must NOT be said yet.
- First word is a pronoun or a number, never "So", "Hey guys", "Today".
- Stress the strangest noun. Record it 10% faster and 1-2 semitones more
  energetic than feels natural; flat delivery kills a good line.
- The on-screen hook text is the line shortened to 3-5 words, not a copy:
  spoken "I let my AI farm a testnet while I slept" / on screen
  "AI FARMED WHILE I SLEPT". Two channels, two jobs: ears get story,
  eyes get the anomaly.

The open loop (state it, never close it early):
Name one specific question the ending will answer, with a number or a
binary in it: how much, did it survive, which one won, what broke first.
Plant it visually too (a blurred balance, a covered result, a timer).
Every later beat is priced against this question. If a viewer can guess
the answer at second 3, the loop is fake -- change the question, not the
editing.

Hook failure tests (all must pass before you edit further):
1. Muted test: frame 1 + hook text alone makes a stranger curious.
2. Audio-only test: the first line alone makes them ask "and then?"
3. Screenshot test: pause at 0.50s; the still looks like a thumbnail.
4. No-context test: someone who has never seen your channel gets it.

============================================================
2. THE CAPTION SYSTEM (CAPTIONS ARE THE SECOND SCRIPT)
============================================================
Assume 70% watch muted or half-listening. Captions carry retention, so
treat them as typography with rules, not subtitles dumped by an app.

- Chunking: 2-4 words per caption card, never a full sentence. A card
  changes on the stressed word, so reading rhythm matches speaking rhythm.
- Timing: card appears 80-120ms BEFORE the word is spoken (eyes lead ears)
  and leaves on the next stressed word. No card lives longer than 1.2s.
- Placement: lower-middle, above the platform UI dead zone (keep the
  bottom 22% and right 14% of the 1080x1920 frame empty). Same Y position
  every video -- viewers learn where to look and stop hunting.
- Type: one heavy sans (e.g. Inter ExtraBold / Montserrat ExtraBold),
  64-76px at 1080 wide, all caps for hook and payoff cards, sentence case
  for body cards, line-height 1.05, max 2 lines.
- Colour code, locked for the series: white = narration, yellow = the
  number or keyword that tightens the loop, red = danger/failure only,
  green = payoff only. One coloured word per card, maximum. If everything
  is highlighted, nothing is.
- Stroke/shadow: 6-8px black stroke or hard offset shadow, no soft glow;
  text must survive a bright background frame.
- Pop, do not fade: scale 96% -> 100% in 90ms on entry. Fades feel slow;
  pops feel like speech. No karaoke word-by-word fill unless the voice is
  synthetic and hard to follow -- then highlight, never bounce every word.
- Numbers always as digits (8 hours, 3 wallets, 0.41), units attached
  (8h, $0). Digits stop thumbs; spelled-out numbers do not.
- Never caption filler ("um", "like", "so yeah") -- cut the audio instead.
  Captions that lag, misspell a keyword, or cover the anomaly in frame
  are re-rendered, not shipped.

============================================================
3. RETENTION BEAT MAP (RE-HOOKS + LOOPING ENDING)
============================================================
Target 35-45s. Longer only if the loop genuinely needs it; every extra
second must be bought with a new question.

0.00-2.00  HOOK. Frame + line + open loop (Section 1). No context yet.
2.00-5.00  STAKES. Why it matters, in one concrete cost: money, time,
           embarrassment, a deadline. Show the starting state (balance,
           empty room, day 1) so change is measurable later.
5.00-9.00  FIRST TURN. Something goes wrong or stranger than promised.
           This is re-hook #1: a new, smaller question inside the big
           one. Cut on the reaction, not after it.
9.00-16.00 ESCALATION IN THREES. Three fast beats, each 2-3s, each
           visually different (screen, face, object / wide, close,
           screen). Pattern: attempt -> result -> worse/better. A number
           on screen updates each beat (progress bar, counter, timer) so
           progress is seen, not just claimed.
16.00-20.00 RE-HOOK #2 (the mid-video save). Restate the loop with new
           information: "and that was before it found the second wallet."
           Place it where analytics usually dip, BEFORE the dip. If your
           retention graph falls at 0:18, the re-hook belongs at 0:16.
20.00-30.00 CLIMAX BUILD. Slow down 10%: longer shots, music drops or
           thins, captions get shorter. Tension is contrast; if the whole
           video is fast, nothing feels fast. Withhold the result shot.
30.00-36.00 PAYOFF. Answer the exact question from second 2, on screen
           and spoken, number first: "0.41 testnet ETH. And one ban."
           Show proof (receipt, screenshot, object) for at least 1.5s --
           proof is what gets shared and saved.
36.00-40.00 LOOP ENDING. The last line grammatically and visually hands
           back to the first: end mid-thought on a phrase that the hook
           completes, and match the final frame's composition to frame 1
           (same crop, same object position) so the replay feels seamless.
           Example: hook "I let my AI farm a testnet while I slept" /
           ending "...which is why tonight, I let it farm again --" then
           loop. Never say "follow for part 2" as the ending; a loop
           earns replays, a plea earns swipes. Put any CTA as a pinned
           comment or a 0.5s end-card AFTER the loop point, if at all.

Cutting rules across the map:
- Cut every 1.5-3.0s, or change something in frame (zoom punch 100% ->
  112%, overlay, angle). Stillness longer than 3s must be deliberate
  (payoff proof, reaction hold).
- Cut on motion or on a stressed word, never in dead air. Remove every
  breath and pause over 0.25s except the one before the payoff.
- J/L cuts: next beat's audio starts 0.2-0.4s before its picture, pulling
  the viewer forward.
- Music: one track, ducked -18 to -22dB under voice, a riser or silence
  gap right before the payoff, beat drops aligned to re-hooks -- not to
  random cuts. Trending audio only if it fits the loop; a borrowed sound
  never rescues a weak first frame.
- Sound effects: one per beat maximum (click, ding, error buzz), quieter
  than you think. Silence before the payoff is the loudest effect.

============================================================
4. TOOLCHAIN + SETTINGS (LOCKED, RERUNNABLE)
============================================================
Capture: phone or camera at 1080x1920 minimum (4K if cropping), 30fps
(60 only for fast action you will slow down), shutter locked, exposure
and white balance locked so cuts do not pulse. Screen recordings captured
at native resolution, cursor enlarged, notifications off.
Voice: record in a quiet, soft room, mic 15-20cm off-axis; or a cloned/
AI voice at speed 1.05-1.15x with sentence-level emphasis, never monotone
text-to-speech at 1.00x. Loudness normalised to -14 LUFS integrated,
true peak -1dB, so the Short is not quieter than its neighbours.
Edit (CapCut / Premiere / DaVinci -- the settings matter, not the logo):
- Timeline 1080x1920, 30fps, safe margins on (bottom 22%, right 14%).
- Auto-captions generated, then hand-corrected and re-chunked to the
  Section 2 rules. Never ship raw auto-captions.
- Zoom punches keyframed 100% -> 112% over 6-8 frames; no slow Ken Burns
  drift on talking shots.
- Colour: one saved LUT/preset for the series, saturation +5-10, faces
  protected. Consistency is branding a viewer recognises mid-scroll.
Export: H.264 MP4, 1080x1920, 30fps, 12-16 Mbps, AAC 320kbps. Upload
from desktop where possible, title = the open loop as a question or
number ("My AI Farmed a Testnet for 8 Hours -- Then Got Banned"),
description first line repeats the hook, 3-5 specific hashtags maximum,
pinned comment asks the binary question the video raised.
Check before posting: watch once muted, once audio-only, once at 2x.
If any pass is boring, the fix is a beat cut or a re-hook moved earlier,
not a filter.

============================================================
5. APPLIED BEAT BY BEAT: "I LET MY AI FARM A TESTNET WHILE I SLEPT"
============================================================
0.00-2.00  HOOK. Frame 1: extreme close-up of a laptop screen in a dark
           room, a wallet balance blurred, a red "RATE LIMIT" toast in
           the corner, my face lit by the screen at frame edge. Motion:
           push-in as the toast slides in. Spoken: "I let my AI farm a
           testnet while I slept." On screen: "AI FARMED WHILE I SLEPT".
           Open loop planted: how much did it make -- and why the warning?
2.00-5.00  STAKES. Cut to the setup at 23:40: empty testnet wallet,
           "0.00" big and yellow, a sticky note "DO NOT TOUCH -- 8H".
           Spoken: "Eight hours, one empty wallet, zero supervision."
           Starting state is measurable; the cost is a banned account.
5.00-9.00  FIRST TURN (re-hook #1). Timestamp jumps 02:13. Screen: the
           agent claims from a faucet, then claims again, then a third
           wallet appears that I never created. Spoken: "By 2 a.m. it
           had made itself a second wallet." New question inside the
           loop: what else did it do unsupervised?
9.00-16.00 ESCALATION IN THREES. Beat 1 (screen): swaps tick up,
           counter overlay 12 -> 47 transactions. Beat 2 (object): my
           phone buzzing on the nightstand, ignored, timestamp 04:37.
           Beat 3 (screen, closer): a bridge transaction to a chain I
           never configured, counter 47 -> 131. Each beat ends on the
           number changing, yellow in the captions.
16.00-20.00 RE-HOOK #2. Music thins. Spoken: "And that was before the
           faucet flagged it as a bot." Frame: the red toast from frame 1
           returns, now understood -- a callback that rewards attention
           and re-opens the loop right where viewers usually leave.
20.00-30.00 CLIMAX BUILD. Slower cuts: log lines scrolling, one failed
           transaction, the agent retrying with a different route, my
           alarm clock entering frame at 07:59. Captions shrink to 2
           words: "still farming", "one retry", "alarm in 3... 2..."
           Result shot withheld; balance still blurred.
30.00-36.00 PAYOFF. Alarm rings, cut to morning light, blur lifts:
           "0.41 testnet ETH. 214 transactions. And one faucet ban."
           Proof held 2s: final balance, transaction count, ban notice,
           all three numbers green/yellow/red per the caption code.
36.00-40.00 LOOP ENDING. Same dark-room crop as frame 1, laptop closing.
           Spoken: "...which is exactly why tonight, I let my AI farm a
           testnet while I slept." Final frame matches frame 1
           composition; replay restarts the story as if it is tonight.
           Pinned comment, not spoken: "Ban was worth it -- yes or no?"

Why it holds: the anomaly (red warning) is visible before it is
explained, a number updates in almost every beat, two re-hooks land
before the usual dips, proof is shown not claimed, and the ending is
the beginning with one night added.

============================================================
6. SERIES LOCKS (SO EPISODE 20 IS AS FAST AS EPISODE 1)
============================================================
Lock these once; changing them resets viewer learning and your speed.
- Same hook grammar every episode: "I let my AI [verb] while I [absent]",
  or your equivalent template with the nouns swapped. Familiar frame,
  new anomaly.
- Same first-frame composition, caption position, colour code, font,
  LUT, music family, and payoff layout (number first, proof held).
- Same beat map timings as a starting grid; move re-hooks only from
  retention data, one change per episode, noted in a log.
- A running counter across episodes (total farmed, total bans, day N)
  shown for 1s in the stakes beat -- continuity turns single videos
  into a series viewers return to finish.
- Batch the pipeline: one script template (hook line, stakes line, three
  escalation beats, two re-hooks, payoff line, loop line = 9 lines),
  one caption preset, one export preset. If an episode needs a new
  effect to work, the script is weak -- fix the 9 lines first.
- Review loop: after 48h, note average view duration, the exact second
  of the biggest drop, and replay rate. Next episode moves a re-hook
  2s before that drop. The formula improves by moving beats, never by
  adding length.

The formula in one line: open a numbered loop in 2 seconds with a frame
that works muted, tighten it with a visible counter and two re-hooks,
pay it with proof, and end where you began so the replay is the sequel.
"""


def main():
    # Gates: every locked section and the worked example must be present.
    for needle in (
        "FIRST 2 SECONDS",
        "CAPTION SYSTEM",
        "RETENTION BEAT MAP",
        "TOOLCHAIN",
        "I LET MY AI FARM A TESTNET WHILE I SLEPT",
        "SERIES LOCKS",
        "LOOP ENDING",
    ):
        assert needle in ENTRY, needle
    # Substantive but scannable: reject a stub or a bloated wall of text.
    assert 1200 <= len(ENTRY.split()) <= 2600, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
