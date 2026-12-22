# Music: choose, measure, cut

Licensed tracks first; generated music is at the end of this page.

## Choosing
1. Shortlist 5 to 10 licensed tracks (check the licence page itself: ads and web
   use allowed? remixing allowed? Content ID registration banned?). Save a dated
   copy of the licence page and the item URL; hash every file.
2. Run `scripts/music_map.py track.mp3`. Reject tracks with no lifts (a flat
   energy line). Prefer a clear early lift followed by sustained energy.
3. For each finalist, pick the in-point so the first lift lands on bar 3 of the
   film (after a 2-bar hook). Check the map: the last 8 bars of the film must not
   fall into a breakdown.
4. Give the owner full-length auditions cut from the real in-point.

## Measuring (what `music_map.py` prints)
- BPM from the onset autocorrelation (80 to 180 BPM search).
- Beat phase from the onset grid, cross-checked on a 120 Hz low-passed kick band.
  If the two disagree by about half a beat, anchor the downbeat to the measured
  section lift (section changes land on downbeats) and confirm by ear.
- Per-bar energy (0 to 9) for the whole track, and the music-only lift ratio at
  every candidate section boundary.

## Cutting
- Build the timeline in integer bars; derive seconds from BPM and phase. Never
  round the bar to a tidy number: 2.4 s against a measured 2.412 s drifted about
  0.45 s by bar 38.
- Gate each hit on the track's onset strength at the hit against its neighbours,
  not only on bar energy. A hit on a high-energy bar can still sit on a weak onset.
  `music_map.py` does not measure this yet; `change-an-approved-film.md` gives an
  algorithm with starting numbers and its planted defect.
- `music_map.py` assumes four beats to a bar. Use songs in four, or count bars yourself.
- Section starts snap to downbeats; inside a section, motion lands on beats.
- If the reading rule leaves no slack before a lift, snap to half-beats rather
  than lengthening the film.
- Button ending: cut the music on the final hit (25 ms fade) and let the hit ring.

## Generated music (for a launch trailer, or when licences keep causing claims)

A licensed track can still draw an automatic copyright claim after publishing; it happened
to one of our films. Music generated for the film avoids sharing a track with
other videos, but it is not a guarantee. A private test upload can show a claim
early; ask the owner first, naming the file and the place.

- **Fix the grid first.** 120 BPM at 30 frames a second gives 15 frames a beat and 60 a bar.
  Animate on that grid, then order music at 120 BPM and measure what comes back: one of our
  takes was 119.79, more than a frame out by the end of a 20 second film. Cut it back on
  bar lines, move the picture's grid to it, or make another take.
- **Say what happens at which second**, name the instruments, ask for a bright start and one
  resolved final chord, and list what to leave out. Do not name artists or songs.
- **Order the effects separately**, dry, one shot at a time with silence between them. Expect
  minutes of extra audio back; cut out the good hits.
- **Takes often sag about two thirds in.** Ask for "the biggest lift at N seconds, hold the
  peak to the end", then measure again.
- **Judge by ear, blind**, with a person or a model that can hear audio, before looking at
  numbers.
- **You may cut your own generated track** on bar lines if the generator's terms allow edits.
  Never change its speed or pitch.
- **Keep a record** of the tool, plan, prompt, date and the terms that allow commercial use.

`launch-trailer.md` section 7 has the full method, from cue list to final mix.
