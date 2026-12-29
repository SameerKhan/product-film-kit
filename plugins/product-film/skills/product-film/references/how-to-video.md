# The how-to video: one minute, one narrator, real steps

For teaching one feature: a voice explains, the real product does it, and the viewer can
repeat it afterwards. About 50 to 60 seconds, 16:9, for a help page, a feature page,
onboarding or YouTube. To announce a feature with music and no voice, use
`launch-trailer.md` instead.

It comes from three how-to videos made for a social media tool. A teammate had made the
first versions, with a good story but drawn screens, borrowed sounds and a voice from a free
plan. This page is what we kept, what we had to replace, and what each round of review found.

**Where this page differs from the rest of the kit, this page wins for a how-to:** the
voice is recorded first and everything is timed to it, not to the music, and the
"accent at every slide start" and music lift gates do not apply. Real screens, true words,
demo data, no "Sample data" label and posting only with a yes all still hold.

## 1. The order of work

1. **Do the feature yourself** in the app (section 4 says where). Write down the exact button
   names and the order. Then read the help page and the pricing page for the limits and which
   plans have it. For names and steps, the app wins. If the limits, prices or plans do not
   agree, ask the owner: the account you film with may have more than customers do.
2. **List everything the feature can do** and mark what goes in and what stays out, with a
   reason. One video teaches one path from start to result.
3. **Write the lines** (section 2). The owner reads them before anything is recorded.
4. **Pick the voice** (section 3) with two of the real lines, not a demo sentence.
5. **Record every line**, choose the takes, and write down when each word is said.
6. **Capture the screens** (section 4), every state in one session.
7. **Build the film on the word times** (section 5) and look at a still of every click.
8. **Render, then a fresh viewer and a fresh listener** (section 6). Fix, and check again.
9. **The owner watches.** Nothing is posted.

## 2. The lines

About 12 short lines, 130 to 150 words for a minute.

| Lines | What they do | Example, for a made-up invoice tool |
|---|---|---|
| 1 | a question that shows the dream | What if late invoices could chase themselves? |
| 2 | the chore, as actions | Find it, copy the email, send it again. Every week! |
| 3 | the name | Let's fix that with Auto reminders. |
| 4 to 9 | the real clicks, one line each | Open Settings and choose Reminders. |
| 10 | done, and what happens now | That's it! The next late invoice gets its reminder. |
| 11 | the result, seen in the product | And here's who has paid. |
| 12 | the offer with its limit, and the button | It's free for your first five clients. |

- **Name the action, not the feeling.** "Copy, paste, send" is felt at once. "Manual work is
  time consuming" is not.
- **Say it the way a person talks.** Full, natural sentences with a little life in them.
- **The label on screen names the exact button; the voice adds the why.** Say the button's name
  when the click needs it, but do not read whole labels aloud.
- **It must make sense with eyes closed**, so no "look at this".
- **Get to the product fast.** Every fresh viewer found our openings long, at 11 to 13
  seconds. Aim for the first product screen by second 8.

## 3. The voice

This took more attempts than the picture. What we learned:

- **Listen before you show it.** Our first version passed every check and the owner's first
  words were "I don't find expressions in the audio". Nobody had listened.
- **Try another voice before you add more settings.** We went through three narrators. The one
  that was approved needed the fewest settings.
- **Try it plain first.** With no emotion or pause tags, our final voice scored 8 out of 10 with
  blind listeners. The same voice with tags scored about 7. Put the life in the words.
- **Commas and full stops are not brakes.** Extra ones slow a voice down, and also make it
  sound chopped. Write normal sentences and pick a voice whose own pace is right.
- **Fast is not a number.** One voice at 209 words a minute was "speaking too fast"; another at
  207 was "very good". A flat voice feels rushed. Judge by ear.
- **Never stretch or speed up a recording.** Record the line again.
- **Three takes of each line.** A listener that cannot see the names picks the best one.
- **Check every word.** Transcribe the takes and compare with the script. Product names go
  wrong most: write them as they sound, or reword the line.
- **Scores from the maker are too kind.** Ours was 8 to 8.5 where a stricter blind listen gave 6.5.

**Before you use a voice, read four things:** the model's licence, the plan you are on,
whether the version is a preview or test release, and who owns the recording. Free plans often
leave out company use. A free model can still forbid commercial use or have an income limit.

## 4. The screens

- **Capture the real app; never draw it.** Drawn screens looked good and were wrong: old
  button names, missing steps, a switch shown on that really starts off. A viewer who
  follows a drawn step gets stuck.
- **Film in a workspace made for filming**, with fictional people, believable numbers and
  dates in the near future. Fill it just before you film: background jobs can expire
  made-up accounts overnight.
- **A local copy first; a demo workspace only with the owner's yes.** The kit's normal way is a
  local build with the network blocked (`capture.md`). If the feature cannot run there, the
  owner may name one demo workspace on a test server that sends no real emails, posts or
  payments. A blocked browser cannot stop what the server does by itself afterwards. Then, for this film only, the "zero
  requests" check becomes: every request that changes something is refused, except in that
  workspace, and the log proves it. Test the block with a planted write before filming. Never
  publish, connect an account, invite a real person or open billing. Never use a customer's
  account. The owner signs in; Claude never types a password.
- **Take every state in one go**: before the click, after it, and the dialog between. Some
  results disappear when the page reloads, so click through to them.
- **Capture at 2x or more, in a window low enough** that the button you click sits near the
  content.
- **Real typing is one capture for each letter.** Skip the frames where a half-typed
  address shows a warning.
- **Show other companies' apps as plain cards**, never as an imitation of their screen.

**Read the film like an accountant.** What one screen shows must agree with the next: the
three posts in the file are the three posts in the result, with the same dates; a total equals
its rows; a button says "Share" before the click and "Shared" only after it.

## 5. Voice, picture and music together

- **No typed-in seconds.** Tie each scene, click and highlight to a word: the click on
  "Upload" happens when the voice says "upload". Record a line again and the picture follows.
- **The step at the top changes when the screen changes**, not when the next line starts.
- **The arrow tip is on the button** in the still of every click, and never crosses another
  link on the way.
- **After "done", stay on the result** long enough to read it.
- **Give a quick step more silence after its line**, not a faster cursor.
- **The voice sits about 12 dB above the music**, comparing the loudness of the two tracks while
  someone is speaking. Land the last chord on the last click.
- **To make music longer, add whole bars, never change its speed**, and only if its licence, or
  the terms of the tool that generated it, allows editing. Otherwise pick a longer piece and use one unbroken part.
- **Write the mix for the film.** `scripts/mix.py` has no voice track, cuts the music on the last
  hit and checks for accents a how-to does not have. Keep its loudness limits (-14 LUFS plus or
  minus 1, true peak at or below -1 dBTP) and check that the last chord rings out.
- **Small sounds for clicks, keys and pops**, quieter than in a trailer.

## 6. The two reviews

Whoever builds the film never does these. Give each reviewer only the finished film.

- **The viewer** gets two frames a second and the words. Ask: could you now do this yourself?
  Where does the arrow miss? Which numbers disagree? What looks cropped or unfinished?
- **The listener** gets only the sound. Ask for scores on expression, warmth and pace, and for
  every wrong word, odd break or jump in level, with its second. It must say plainly if it
  could not hear the file. Use a model that can hear audio, or a person who has not seen the
  film. With neither, stop and say so; do not report a review that did not happen.

Both end with SHIP or FIX. Fix everything marked as a must, then have **both** look again.
Our three films had seven must-fix faults in the first round, and one still had two in the
second. The maker had missed them all. Among them: two typing cursors at once, an arrow on the wrong row, a seat count that contradicted the list,
headings cut off by the camera, results marked "Shared" before anyone shared, a character
counter stuck at 0, and a click too quick to follow.

## 7. What you may use

"It was in a shared folder" is not a licence. Some creators let anyone use their work, some do
not, and some only if you name them. Keep one table, and give every sound, track, voice, font,
photo and preset its row **before** it goes in the film:

| File | Where from (link) | Licence page | Company use? | Credit needed? | Checked on |
|---|---|---|---|---|---|
| `pop.wav` | generated on our account | the tool's terms | yes | no | 2026-12-28 |

- **No row, no use. No licence found means no.**
- If credit is required, it goes in the video description, or the file is not used.
- Making your own music and effects is usually quicker than proving someone else's.
- Working on a teammate's film? Ask where each file came from before you build on it, and say
  what you replaced and why.

## 8. The message to start with

```text
/product-film Make a how-to video. Follow references/how-to-video.md.

FEATURE: <name, and the help page or feature page>
WHO IT IS FOR: <one person, one job title>
THE CHORE IT ENDS: <what they do by hand today, as actions>
THE STEPS: <the real clicks, or "find them in the app">
THE RESULT: <what they can see afterwards>
OFFER AND LIMITS: <exact words, always together>
APP: <address of the demo workspace; I will sign in myself>
VOICE: <the one we use, or "suggest three and let me hear two lines of each">
LOOK: <brand colour, website font, logo file>
LENGTH: about one minute, 16:9, with a cover picture

First show me the lines and the list of steps. Stop there.
```
