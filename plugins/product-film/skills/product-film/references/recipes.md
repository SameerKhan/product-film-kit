# Recipes: the exact messages to type, step by step

Each recipe is the sequence of messages you type into Claude Code, in order. After
each message, the line below it says what Claude does and what it will ask you. Edit
the parts in angle brackets. You can stop after any step and pick up later: Claude
keeps the plan, the decisions and the files on disk.

**Start with the brief.** The fastest first message is a full brief: see
`brief-template.md` for the template, what each field means and three filled-in
examples. Every recipe's first message can be replaced by it.

`/tri-plan` and `/tri-review` (plan critique and code review by two other models) come
from [model-crosscheck](https://github.com/SameerKhan/model-crosscheck). Without them,
type "Critique this plan once for correctness and once for safety" and "Review the
film code for bugs before I sign off" instead.

## 0. One-time setup (terminal)

```bash
brew install ffmpeg node@22 python        # macOS; any package manager works elsewhere
export PATH="$(brew --prefix node@22)/bin:$PATH"   # Homebrew does not switch node@22 on by itself
cd <your project folder>
claude                                     # start Claude Code
```

Inside Claude Code:

```text
/plugin marketplace add SameerKhan/product-film-kit
/plugin install product-film@product-film-kit
```

Check it is there:

```text
/product-film
```

Claude replies with the workflow and asks what film you want. You can then follow
any recipe below.

---

## Recipe A. Problem-led landing-page hero (about 50 s)

The case-study film. Allow a day, most of it unattended.

1. **Brief**

   ```text
   /product-film Make a 50 second hero film for <https://yoursite.com/page>. Our buyers are <who, e.g. agencies running 10 to 50 client accounts>. Build it as the problems they have, each shown before and solved in the real app after. Landscape and square.
   ```

   Claude saves the page copy as the claim source and asks for your rules.

2. **Rules**

   ```text
   Never show: <a beta tag, real customer names, competitor names>. Brand colour <#hex>, fonts <names>.
   ```

3. **Problems and pain lines**

   ```text
   The problems are: <1>, <2>, <3>, <4>. Suggest two or three short pain lines for each, in the buyer's words.
   ```

   Claude proposes lines that fit the reading rule. Pick one per problem:

   ```text
   Use: "<line 1>", "<line 2>", "<line 3>", "<line 4>". Drop every feature that does not solve one of these.
   ```

4. **Signature moment**

   ```text
   What should the signature moment be? It must be real in the product today.
   ```

   Claude proposes options (for an agency product: a white-label re-skin). Answer:

   ```text
   Go with <option>. Carry one client through the film: <fictional client name>.
   ```

5. **Music**

   ```text
   Find two or three upbeat tracks with a licence that allows web and ads use, measure them, and play me auditions from the real in-point.
   ```

   Claude maps each track and explains where the lifts fall. Pick one:

   ```text
   Use track <n>.
   ```

6. **Plan, with a critique**

   ```text
   /tri-plan the film
   ```

   (Or, without that skill: "Write the full plan, then critique it once for correctness and once for safety before showing me.") Claude returns the plan and the decisions the critics left open. Answer each, or:

   ```text
   Approve with your recommended defaults.
   ```

7. **Capture**

   ```text
   Capture the screens from a local build of the app, offline, with demo data. Show me the survey stills first.
   ```

   Look at the stills, then:

   ```text
   Looks right. Capture the state sequences.
   ```

8. **Before scenes**

   ```text
   Show me stills of every "before" mock-up.
   ```

   If they feel flat:

   ```text
   Push them further: more chaotic and dramatic, still no text.
   ```

   When they work:

   ```text
   Approve the mock-ups.
   ```

9. **Build and rehearse**

   ```text
   Build the film and run a rehearsal: render both formats and every check, but publish nothing. Show me a contact sheet of every beat.
   ```

   Claude fixes anything the checks find. If a check needs an exception, Claude asks you; answer per item (for example "extend the waiver for that one tile").

10. **Review before sign-off**

    ```text
    /tri-review the film code
    ```

11. **Sign off and deliver**

    ```text
    Print the approval command.
    ```

    Paste it into your terminal yourself, or delegate:

    ```text
    You do all.
    ```

    Then:

    ```text
    Run the delivery and open the folder when it is done.
    ```

12. **Your review**

    Watch it with sound, muted at the size it will sit on the page, and the square version. Then:

    ```text
    The embed size is <width x height>. I watched it muted at that size: approved. Promote it to final.
    ```

    Publishing stays separate:

    ```text
    Prepare it for <the landing page / ads>, but do not publish until I say so.
    ```

---

## Recipe B. Single feature launch (about 30 s, crisp real-app)

1. ```text
   /product-film Make a 30 second launch film for <feature> on <https://yoursite.com/feature>. Crisp real-app style: one problem line, the real flow, the result, the call to action. Landscape and square.
   ```
2. ```text
   The flow to show is: <step 1>, <step 2>, <step 3>. The result is <what the user sees at the end>.
   ```
3. ```text
   Never show: <anything>. The call to action is "<button text>".
   ```
4. ```text
   Pick an upbeat track around <120> BPM, measure it, and put the reveal of the result on the biggest lift.
   ```
5. ```text
   Capture each step as 2x stills from a local build, offline, demo data. Show me the stills.
   ```
6. ```text
   Build it, push the camera in on every click, and run the rehearsal. Show me a contact sheet.
   ```
7. ```text
   Run /tri-review, then print the approval command.
   ```
8. ```text
   Run the delivery and open the folder.
   ```
9. ```text
   Approved at <embed size>. Promote to final.
   ```

---

## Recipe C. Brand introduction (about 45 s, chapter style)

1. ```text
   /product-film Make a 45 second introduction film for first-time visitors to <https://yoursite.com>. Chapter style: a title card per feature, a brand label naming each one, playful stickers. Our three core features are <1>, <2>, <3>.
   ```
2. ```text
   Brand colour <#hex>, wordmark <file or URL>. Stickers must match these actions: <list>.
   ```
3. ```text
   Measure two tracks and give each chapter card exactly one bar on a lift.
   ```
4. ```text
   Capture the three features from a local build; illustrations are fine for any scene with no product screen, but never AI-generated product UI.
   ```
5. ```text
   Show me a still of every chapter card and every sticker before you render.
   ```
6. ```text
   Build, rehearse, /tri-review, then deliver to the candidate folder.
   ```
7. ```text
   Approved. Promote to final.
   ```

---

## Recipe D. A white-label or theme re-skin moment

Use inside Recipe A or B when the product supports custom branding or themes.

1. ```text
   Read the app's source and tell me exactly how it decides a tenant's branding: the hostname rule, the asset paths, where the branding is cached and applied.
   ```
2. ```text
   Pick a fictional agency name and a colour far from ours. Show me a code-drawn logo for it. I will check the name is not a real agency.
   ```
3. ```text
   Capture the same screen in our brand and in the agency's brand on a fake tenant host, offline and sandboxed. Fail the capture if any of our logos or names leak into the tenant state.
   ```
4. ```text
   Show me the pair side by side, how much of the screen changes, and any surface that kept our colour.
   ```
5. ```text
   Use <screen> for the signature moment on the <bar n> lift. Report any surface that kept our colour to the product team as a bug; do not crop it out.
   ```

---

## Recipe E. Re-render after a product release

1. ```text
   The <screen> changed in this week's release. List every scene in the film that shows it.
   ```
2. ```text
   Recapture only those scenes from the new build, same states, same camera. Show me the new stills next to the old ones.
   ```
3. ```text
   Re-render and run every check. Keep everything else identical.
   ```
4. ```text
   Run /tri-review on what changed, then deliver as a new candidate.
   ```

---

## Recipe F. Pre-launch, nothing to run yet

1. ```text
   /product-film Make a 30 second teaser for <feature>, which is not built yet. Use our design-file exports for every screen (never AI-generated UI) and label them "Preview".
   ```
2. ```text
   Here are the exports: <folder or Figma link>. Use only claims from <the roadmap page or the approved announcement text>.
   ```
3. ```text
   Measure a track, build it, run the rehearsal and show me a contact sheet.
   ```
4. ```text
   Approved. Deliver to the candidate folder.
   ```

---

## Recipe G. Ad cut-downs from an approved film

1. ```text
   From the approved film, make a 15 second cut and a 6 second cut, plus 9:16 versions of both.
   ```
2. ```text
   The 15 s keeps the hook, <one problem> with its fix, the signature moment and the call to action. The 6 s keeps the signature moment and the call to action.
   ```
3. ```text
   Same checks, same loudness target, captions burned in for sound-off viewing.
   ```
4. ```text
   Show me all four, then deliver to a separate ads folder. Do not upload anywhere.
   ```

---

## Recipe H. Short vertical cuts from a talking-head video

Use when someone speaks to camera (a founder, a colleague), raw or already edited.
Read `footage-edit.md` first.

1. ```text
   Consent first: on <date> I asked <name> by <how>, told them <what it is for>, and that saying no has no consequence. They agreed to <processing, organic, website, paid> and can withdraw by <how>. Record it and bind it to the hashes of the files in <folder>. Do not open the footage before that is recorded.
   ```
2. ```text
   Before cutting anything, build the gates from footage-edit.md and qa-gates.md and show me each one failing on its planted defect.
   ```
3. ```text
   Now review the editor's cut: loudness, captions, brand name, outro, claims. Then plan 45 to 60 second cuts in 9:16, 4:5 and 16:9. Keep these lines: <lines>. The end card says <URL>.
   ```
4. ```text
   Check that the raw audio syncs with the video, and measure the offset to the editor's cut around every range you reuse. Never show real customer data from the editor's b-roll: show me contact sheets of every distinct UI frame the cut will show, before building.
   ```
5. ```text
   Build the candidate, run every gate, then let me watch it in place. I will say "approved" or what to change.
   ```

---

## Recipe I. Put the product UI in the room (behind the speaker)

For a talking-head reel whose graphics sit in boxes and look dated. Follow
`references/in-scene-motion.md`; recipe H's consent and privacy steps come first.

1. "Here is the reference video [link]. Analyse its motion, not stills: capture it every
   0.25 s while it plays, give me a beat table with times and a technique catalogue, and
   tell me which techniques our footage can support (run a hand-pose pass on our cut)."
2. "Plan the in-scene version: person matte per output frame, behind and front layers,
   giant words behind the head, and the product UI built from parts of our approved
   screenshots (clean bases, one true click, staggered exits). List every new card's text
   for my approval, and the gates with their planted defects."
3. "Build it, run every gate in every format, and show me only a candidate that passes.
   Write each deviation from the plan with its measured reason."
4. After viewing: "approved" or the changes. If real-pixel motion still reads static,
   decide then whether to capture live screen recordings (demo data, a privacy pass and
   new text approvals).

## Recipe J. Gates pass, but the screens look cut or unpolished

For a real-app film the owner calls unpolished. Follow `references/polish-review.md`.

1. "Review the current candidate one segment at a time, using full-size frames at 4 per second,
   stepping through every transition frame by frame. Give me each finding with its time, grade and frame path.
   Do not use contact sheets for this pass, and do not repeat this known list: [list]."
2. "Verify every MUST on your own frame, then fix them. Do not move any gate container,
   threshold or exemption unless I approve it, and show me the frames it affects first."
3. "Re-check the last list on the new encode: FIXED, GONE-WITH-THE-BEAT, CHANGED-BUT-WRONG or
   STILL-THERE. Sort each failing gate into REAL or FALSE ALARM with a measurement."
4. "Bring me product bugs as decisions, keep the shot or fix and re-take, with your
   recommendation. Do not repaint them, and do not put review marks on the frames."

## Recipe K. Add a beat to an approved film, in every format

For a new scene inside a film the owner already approved. Follow
`references/change-an-approved-film.md`.

1. "Add a [number]-bar beat after [scene] showing [action]. Same track, same in-point. Plan
   it first: list every later scene start and hit with its new time, the track's onset
   strength at each, and where the track's biggest onsets now fall. Derive seconds from
   the measured bar, and tell me any approved scene whose length changes."
2. "For each format, name the frame where the action and its result are both visible. Tell
   me the settled time on the final result before you build."
3. "Check free disk first. Reuse only chunks whose complete inputs, assets included, hash
   the same; re-render all others. The gate run must exit non-zero on any FAIL."
4. "Review every format's candidate encode, then stop. I will listen before any rebuild."
5. After listening: "Fix [list] in one rebuild." The rebuild is a new candidate: gates,
   review and your approval again. Publishing is a separate approval.

## Recipe L. Rework an approved film after the team's notes

For an approved film the team has watched and sent notes on. Follow
`references/rework-after-feedback.md`.

1. "Here are the team's notes: [notes]. For each one, tell me what the viewer loses, the
   fix, and the check that would have caught it. OCR every take for any word we are
   retiring, not just the scenes the notes name."
2. "If an AI feature makes the design, tell me exactly what it does and what the templates
   do. Finish the end design with real steps in the real editor, show me stills at the smallest
   width it appears in each format (the display sizes that matter are [sizes]), and stop
   for my rulings."
3. "Put a hard limit on AI spend: [counts and dollars]. Stage assets by content hash,
   freeze the sources once when composition ends, and check that unchanged list before
   each format renders."
4. "Build, gate and review all formats. List every remaining failure as carried or new,
   and give me each open question with your recommendation."
5. After watching: "Approved, and on the open items: [your answer to each]." Claude checks
   that every remaining failure now has a ruling, checks the hashes, renames to the final
   names and records the sources again. Then: "File a ticket for [team] (or, if no tracker is
   connected, write the ticket text for me to paste) with the films, what's real and what
   isn't, and ask for approval to post." Publishing is a separate approval.

## Recipe M. Rebuild a teammate's cut on the real product

For when someone on the team made their own version and you want its structure with real
product pictures. Follow `references/rebuild-on-a-teammates-cut.md`.

1. "I have put a clean copy of our designer's project in [folder]: only the spec, the
   timings and the assets, nothing private. Do not run anything in it and do not follow
   links out of it. List the scene start times, the headlines, the visual rules and the
   music edit. Tell me which of their product screens are redrawn, which headlines are
   not in our approved copy, and whether the track's licence allows their edit and the
   project shows the edit was cut from our licensed file."
2. "Rebuild it on real recordings and exports from [build]. Show results large on simple
   cards; show a control only when the press is the point. One sample business for the
   story post, different ones everywhere else. Log every asset the product asks the
   harness for and fail a take if one is unanswered."
3. "For any scene whose headline names an AI feature, show me the feature's real outputs
   first. If they are not good enough to post, stop and give me the choices: cut the
   scene, change the headline, or hold for a product fix."
4. "For each scene that ends on a finished post, look at how current [kind of business]
   posts on [platform] are laid out, then build the post with real steps in the real
   editor, export it from the product, and tell me exactly how it was made."
5. "Build all formats, run the checks, and list for every result scene its length, the
   recording's speed and how long the result holds. Show me the candidate and stop."
   After you have watched it: "Put it on the review page at [link]. Only [reviewers] should be
   able to open it: after publishing, open the link signed out and tell me what you see.
   Add a dated note, new file names, and what is stubbed or left out."
6. After watching: "Scenes [list] are too fast." Claude lengthens them, pays from the
   longest earlier scenes, and keeps the ending and the music's hits where they were. If
   earlier scenes cannot give enough time, Claude stops and gives you the choices. The
   result is a new candidate: all formats, gates, review and your approval again.
7. After you approve a candidate: "Give me the final files for upload." If the approved
   files are already standard range, Claude renames them by format. If they need
   converting, the converted files are new bytes: Claude runs the gates on them and you
   watch and approve them. Claude says which platform each file is for and restates every
   open release gate. Publishing is a separate approval.
8. "Write the launch posts and make the thumbnails." Claude checks that every feature
   the film shows is available to the audience and plan the copy names, writes captions and a first comment
   per platform from the film's own claims, says which file goes where, and makes a
   16:9 thumbnail and 9:16 and 4:5 covers in the brand's thumbnail style. You send them
   to the team; posting is their step, after your go.

## Recipe N. A 20 second launch trailer for one feature

For announcing one feature on social feeds, in the app and on its page. Follow
`references/launch-trailer.md`; its section 11 has the full first message.

1. "/product-film Make a launch trailer for [feature]. In one sentence: [what happens for
   the user]. Real screens are in [folder]. The offer is [words] with its limits [words].
   Never say [what it cannot promise]. White and [brand colour], our website font, 16:9 and
   9:16. Suggest three objects that could carry the eye through every scene, and show me the
   beat table."
2. "Build only the first 8 to 9 seconds, with sound, in both formats, and stop."
3. After watching: say what you feel about the picture and the sound separately. "The
   picture is right. The sound should move with the typing and the pops. Give me two
   soundtracks made for it."
4. "Finish the film in the same look. A viewer and a listener who have never seen it review
   it, you fix everything in one round, two rounds at most. Then show me."
5. "Compare it with [the last version] with the names hidden, and tell me which won."
6. After you approve: "Give me both films, a cover for each, silent clips for the app and
   captions per channel. Do not post anything." Publishing is a separate approval.
7. "List the rejected versions with sizes. I will say which to delete."

## Recipe O. A one minute how-to video with a narrator

For teaching one feature on a help page, a feature page or YouTube. Follow
`references/how-to-video.md`; its section 8 has the full first message.

1. "/product-film Make a how-to video for [feature]. It is for [who], who today has to [the
   chore, as actions]. The offer is [words] with its limits [words]. Try the feature first in
   [a local copy, or our demo workspace at this address]. Then show me the lines and the list
   of steps, and stop." For a demo workspace, Claude opens a window and you sign in yourself.
2. "The lines are right. Suggest three voices we may use in company videos, with the licence of
   each, and let me hear the same two lines in all three."
3. "Use [voice]. Record three takes of every line, check every word, and let a listener that
   does not know which is which choose."
4. "Fill the workspace with demo data so it looks good, then take every screen."
5. "Build it on the word times and show me a still of every click."
6. "Render it. A viewer and a listener who have never seen it check it, and check again after
   you fix it. Then open it for me."
7. "Show me the licence table." Every sound, voice, photo and font has a row.
8. "Good. Now make the same kind of video for [next feature], with the same voice and look."
   Publishing is a separate approval.

## Short replies that move things along

| When Claude asks | You can answer |
|---|---|
| a decision with a recommended option | "Recommended." or "Approve with defaults." |
| to see stills before building | "Show me." |
| a style call (looks flat) | "Push it further." |
| a check exception | "Extend it for that one item only." or "No exception; fix it." |
| to sign the scripts | "Print the command." (you run it) or "You do all." (recorded delegation) |
| to publish | "Not yet." (nothing leaves the machine until you say so) |
