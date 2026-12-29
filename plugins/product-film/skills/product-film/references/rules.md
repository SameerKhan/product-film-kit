# Rules, and the failure each one prevents

## Story and pacing
- **Hook = pain + product + brand, from frame 0.** A slogan over a mascot did not
  stop anyone; a blurred product frame behind the pain line did. Payoff by about 2 s.
- **One continuous journey, not a feature list.** "Frame flies in, headline, next"
  repeated for 30 s read as a catalogue. Match cuts that carry an object across
  (the approved card becomes the post that publishes) read as a story.
- **Shots average 2 to 4 s; sections are 2 or 4 bars.** A measured 6.3 s average
  shot was the main reason a 62 s cut felt slow.
- **Word budget.** About 90 words for 50 s. Long page sentences forced 4 to 10 s
  static holds.
- **One hero move per film** (for example a spotlight lift of one card). Reusing it
  cheapens it.
- **Promotional copy may drop negative caveats only when the owner decides**, and
  only if what remains is still true. The same holds for a "beta" tag: the default
  is to show it; the owner may waive it, and the waiver is recorded with a date and
  then enforced as a forbidden string so it cannot drift back in half-way.
- **Never add a "Sample data" label.** The owner had it removed from two films and
  then banned it: it is ugly on marketing and nobody needs it. It is a forbidden string in
  every film, with no owner question and no exception.
- **Shorter lines must stay narrower, never broader.** "Approval emails from your
  domain" is a fair cut of "Supported approval and client emails from your verified
  domain"; "Emails from your domain" claims more than the page does.
- **Cover feature categories, not every detail.** "Everything on the page in 50 s"
  is mathematically unreadable; group the long tail into one card or a 90 s explainer.

## Music and sound
- **Measure the track before the storyboard.** Per-bar energy shows lifts and
  breakdowns. A track that looked right by ear had a 15-bar breakdown that would
  have put the call to action on quiet music.
- **Big turns on measured lifts; the ending not in a breakdown.**
- **Every slide start gets an audible accent of at least 6 dB above the 300 ms
  before it.** A cut where 7 of 9 transitions sat on flat or falling music was
  called "monotonous".
- **Peak-align every SFX.** Library SFX start with 50 to 900 ms of silence, so hits
  placed at the cue time land after the beat. Shift each cue by its own time-to-peak.
- **At most 3 big impacts.** Everything else is ticks, pops, sweeps.
- **Duck the music about 3 dB for 300 ms under big hits**, and 6 dB for 2 beats
  before the biggest reveal (a breath). Ducking is mixing, not remixing.
- **Respect "no remix" licences**: one continuous excerpt from one in-point.
- **A gate that combines music and SFX can be gamed**: measure the music alone for
  lifts (M1), measure the onset in the final mix (M2) AND require an SFX cue on every
  slide start, so a music transient cannot pass M2 alone; then a human listens (M3).

## Story (see `story.md`)
- **Problems, not features.** A crisp catalogue of nine features got no "aha". Build
  three or four buyer problems, each a short "before" then the real product solving it.
- **Show the pain.** A blurred window next to a question is not painful; graphic
  mock-ups of the buyer's bad day are. Mock-ups carry no text and no real product's UI.
- **One signature moment on the biggest lift**, real in the product today, framed on
  the largest surfaces that change.
- **Push in on payoffs** to about 0.97 of the sharp-zoom limit and back within a beat.
- **Say how it escalates in numbers** (events per beat), and gate it.
- **Product bugs found while filming are reported, never hidden** (no cropping around
  them, no recolouring product pixels).

## Copy and claims
- **The landing page is the claim source.** Every on-screen string is page copy, a
  shortened page phrase the owner approved, or a closed list of system strings.
- **Conditions stay attached and visible** for the whole time the claim is visible.
- **Lists must be exact.** If the page says "publish to 12 platforms" and two
  messaging apps are inbox-only, they cannot appear in the publish grid.
- **Status truth.** A frame showing a Pending approval is never animated to Approved.
- **Integrations get a "Works with" label**, or they read as customers.
- **Third-party logos need owner clearance**, and customer-logo claims must be current.

## Typography
- **Break by phrase**: each phrase is its own `display:block; white-space:nowrap`
  span ("Still chasing / client approvals?"), never wherever the width runs out.
- **Reading rule R per text node**: on screen at least `0.3 s x words + 0.9 s`,
  measured from the entrance of the last element of a block.
- **Logo contrast**: switch the wordmark to solid white on coloured backgrounds.

## Visuals
- **Never AI-generate product UI.** Real app or design-file exports only.
- **Empty scenes get illustrations**: one consistent style, no text, no logos, no UI.
- **Real footage**: short micro-interactions on beats; frame out the
  app's own demo banner; cards may be tagged "Real app", never "Sample data".
- **Crisp means captured sharp, not sharpened.** "The screenshots are blurred"
  came from upscaling 1x captures. Capture at 2x, cap the camera zoom so no
  raster exceeds 1.0x, and gate it on every frame. See `styles.md`.
- **Feature labels must not repeat.** A pill, an eyebrow and a card title that
  all say "Approvals" read as filler; keep one per moment.
- **Before calling a product feature broken, check which component the route
  renders.** A commented-out handler in a legacy component was wrongly reported as
  a broken drag-and-drop that worked fine in the live component.

## Real footage of people (see `footage-edit.md`)
- **Consent first, per person and per channel, bound to the file hashes.** A consent record
  that names no recording let any video run under it.
- **Cut on the waveform, not on transcript word times.** Whisper-based cut points
  clipped two words; a word the transcript placed 240 ms early would have been
  captioned but never heard.
- **Measure the burned-caption band before cropping an editor's b-roll**, and check
  every crop against it. The plan's guess was 120 px off.
- **Snap layout changes to caption starts.** A caption that straddles a layout
  change jumps position mid-phrase.
- **Never show a real inbox or account list.** An editor's b-roll showed real
  people's handles. Crop to first-party text, have a person review every distinct
  frame the cut shows, and bind the cut to those frames by hash, because an OCR
  allowlist fails open.
- **Measure the dialogue level first.** A -43.5 LUFS mic track left speech 0.5 dB
  over the music until a measured pre-gain was added.
- **Export finals only.** The first export accepted candidates and would have copied
  unreviewed face and voice footage to a shared folder before the owner's review.
- **The final is the candidate the owner watched**, copied and verified. A
  re-render after approval ships bytes the owner never saw.

## In-scene UI and motion (`in-scene-motion.md`)
- **Study a reference at 0.25 s through the whole film, not in stills.** Six stills read
  "cards on a wall"; the motion (builds, clicks, live UI) only showed at 4 fps.
- **Product pixels stay real.** Parts are crops of the approved source; the only other
  product-card pixels are row-sampled fills under parts not yet arrived, proven by a gate.
- **Click only where the result is true.** A button that opens a settings page does not
  "approve"; no click there.
- **Redact personal data in the input**, not with an overlay; then gate for email-shaped text.
- **Pick spring damping from the overshoot cap**, and size cards at fit / peak multiplier,
  so overshoot never leaves the zone or passes 1.0x source.
- **One place computes easing** (dense keyframes); the renderer interpolates and the gates
  read the same numbers.
- **When a rule cannot fit the owner's cut, declare a measured exception**; never lower a
  floor silently.

## Polish review (`polish-review.md`)
- **Only stills of the current candidate count.** An inventory filled while building said "none
  found" on a cut with 25 must-fix faults.
- **Do the polish pass on full-size frames, not contact sheets.** Reduced sheets missed what
  the owner saw. The privacy sheet in `footage-edit.md` still applies.
- **Re-review every rebuild, and audit gate changes.** Widened containers and new full-bleed
  declarations hid three real faults behind a PASS.
- **Never burn a review mark into a frame.** A "not approved" tag forced a re-render after
  approval. Ask in chat instead.
- **Use the track the owner named.** Options built on another track were thrown away.
- **A faster backdrop does not make a screen alive.** Show a real state change.
- **Separate the owner's rulings from the agent's in the ledger.** A builder recorded the
  agent's cut as an owner ruling.

## Rework after feedback (`rework-after-feedback.md`)
- **OCR every take for a retired word.** It was removed from the main design but lingered
  in a template in another scene, and that take had to be re-shot.
- **Know what the AI feature really does.** In one production it wrote only the words, and
  the product's templates made the weak layout. Check where the AI stops before scripting
  or claiming anything.
- **Finish the end design in the real editor, with real steps,** and end on a design a
  customer would post. The first end design was unreadable at posting size.
- **Stage assets by content hash.** Name-only staging into a frozen folder would have kept
  stale pixels.
- **Fix the frame, not the privacy regex.** A press ring over "at" and a tilted card both
  read as handles.
- **Label every exemption with who ruled, and keep exempt targets measured.** Four old open
  items were wrongly marked as covered by a new ruling, and a payoff removed from a gate's
  list was no longer measured at all.
- **Never put code after a comment marker on the same line.** A comment inserted mid-line
  silently disabled an animation, and a parser check passed it.
- **Every size shown is a real export from the product,** checked against a manifest of
  hashes. A size fan cut from one screenshot showed cropping, not the product.
- **Measure lockups on a rendered still.** Correct-looking CSS left a feature name 13 px
  off the wordmark's baseline and 22 px off centre.
- **Check every format, not the one you changed.** A narrow-only layout branch lost a
  card's entrance, and the card never appeared there.
- **Read expected hashes from this round's baseline (2),** never from a constant embedded
  in the script or from the live file. A hash left over from the last round failed a capture for no real reason.

## Rebuilding on a teammate's cut (`rebuild-on-a-teammates-cut.md`)
- **Never show hand-made designs under an AI-feature headline.** The feature's real
  output was not postable; the film was held for a product fix, then re-recorded on the
  fixed build, using only the outputs that cleared the bar.
- **Allowlist and serve every asset the product needs in the capture harness,** from its
  own files, with everything else still blocked. Unanswered library-photo requests drew
  orange placeholder boxes in every template take.
- **A post a scene ends on must be one a brand would share.** Real but plain endings were
  rejected twice; study current posts of that kind, then make the post in the real editor
  and export it from the product.
- **Give a before, an action and a result enough time, and record the owner's numbers as
  gate thresholds** (here 3 s a scene, 1.6 times at most for a recording, 0.8 s or more
  on the result). Two 1.8 s scenes passed every check and were unreadable.
- **Give every version's web copies a new file name, and name the version a reviewer
  should skip.** Reused names showed cached video, and a reviewer was two versions behind.
- **Deliver standard-range video, converted and tagged, from an approved candidate.**
  Masters encoded straight from JPEG frames were full range, which some players show
  with crushed blacks and clipped whites. Check the pixels and all four colour tags.
- **Record a recorded AI reply again when its prompt, parser or call settings change.** A
  product fix changed the prompt, and the old reply's heading would no longer have come
  out.
- **Check that every feature the film shows is available to the audience and plan the
  launch copy names, by reading each flag's rules.** A film can show a feature still
  limited to the team.
- **Gate the sound of every encode, web copies included.** A small copy with re-encoded
  sound peaked at +0.8 dBTP while its master was at -2.9.

## Launch trailer (`launch-trailer.md`)
- **Show the owner an 8 to 9 second sample with sound before building the film.** A version
  that passed every check and scored 8.8 out of 10 was still rejected as machine made.
- **Measure stillness.** That version was frozen on about one frame in five, with a 68-frame
  freeze. `scripts/stillness.py` fails a trailer whose picture repeats more than 6 times in a row.
- **One object carries every scene change, and no container arrives empty.** The frames that
  looked machine made were an empty phone, an empty panel and a blank button between scenes.
- **Every visible action has its sound, on its frame;** headlines arrive silently. A finished track with three effects was
  heard as music laid over a video.
- **The film ends once**, on the button press. A flourish before it sounded like two endings.
- **A pause in the music keeps its tail.** Digital silence sounded like a fault.
- **Design the tall version separately.** Cropped or reflowed, it scored lower every time.
- **Test blind before calling a newer version better.** Two newer versions lost to the first.

## How-to videos (`how-to-video.md`)
- **Record the voice first and tie every scene to its words.** Films timed by hand had to be
  rebuilt each time a line changed.
- **Someone listens before the owner does.** A narrator with no expression passed every
  scripted check.
- **Plain, lively sentences before emotion tags.** Tags and extra commas made voices worse in
  blind listening.
- **Never draw the product.** Drawn screens taught button names and steps that no longer existed.
- **What one screen shows agrees with the next**: rows, totals, dates, names, before and after.
- **No licence row, no use**, for every sound, voice, photo, font and preset. A shared folder is
  not a licence, and a free plan often leaves out company use.
- **After a fix, both reviewers look again.** One of our three films still
  had two must-fix faults in the second round.

## Operations
- **Never keep a production in a temporary directory.** A reboot wiped one; recovery
  needed a transcript replay and every approval hash to prove it.
- **Disk gates before every heavy step**; a full disk breaks other people's work.
- **Clean up on SIGTERM, not just Ctrl-C**: killed runs leave browser temp profiles.
- **Package caches inside the scratch folder**, empty registry config, install
  scripts off except the named steps; record the resolved versions.
- **Pin every external tool and asset**, hash it, and keep a licence ledger.
- **Owner decisions are explicit and recorded**; never fake reviewer consensus.
- **Approvals live outside the sandbox**, written by the owner (or with a recorded
  delegation), and the pipeline refuses to run if an approved file changed.
- **A rehearsal can never promote.** Render and gate before sign-off, then sign off,
  then deliver; never the other way round.
- **Fix the checker, not the threshold.** Every late failure in the case study's v12
  was a checking-tool fault (blank OCR in the sandbox, a reused temp file, a Cyrillic
  lookalike letter); each was fixed in the tool, and no floor was lowered.
