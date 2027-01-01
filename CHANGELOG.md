# Changelog

Plugin versions live in `plugins/product-film/.claude-plugin/plugin.json`.

## 1.12.0 (2027-01-01)

- New `references/find-the-idea.md`, for when there is a product but no idea yet: whether it should
  be a film at all, one line for the customer's problem, eight ways into an idea, and when to throw
  one out. It ends with a message to copy.
- README: the example film comes first, the kit can be installed with `npx skills add`, and the long
  messages moved to `docs/messages.md`.

## 1.11.0 (2026-12-29)

- New `references/how-to-video.md`: a one minute how-to video with a narrator, from three
  films that started as a teammate's drafts. It covers the lines, choosing a voice by ear,
  why emotion tags and extra commas made voices worse, recording the voice first and tying
  every scene to its words, real screens in a workspace made for filming, a fresh viewer
  and a fresh listener who both check again after fixes, and a licence table for every
  sound, voice, photo, font and preset.
- A how-to may film an approved demo workspace on a test server; the network gate and rule 8 say how.
- Recipe O, a how-to section in `rules.md`, and pointers from SKILL.md, the brief template
  and the beginner's guide. `/product-film` now also answers to how-to, tutorial,
  walkthrough and explainer.
- README: a picture of the three kinds of video, a short message to copy for each, a drawn
  how-to example, and one place for every command, including how to update and remove the kit.

## 1.10.0 (2026-12-23)

- New `references/launch-trailer.md`: a 20 second trailer for one feature, from a 22 second
  film whose first six versions were set aside. It covers the measured difference between
  the version its owner found machine made and the approved one, building a short sample with sound
  first, one object that carries every scene change, flat colour and very large type, a
  sound on every visible action, generated music and effects, separate tall design, fresh
  viewer and listener reviews, checks with limits, copy-ready briefs and hand-over.
- New `scripts/stillness.py`: finds frozen stretches in a film and fails a trailer whose
  picture repeats more than 6 times in a row. `--selftest` plants a freeze and a damaged file.
- `styles.md` style D, `music.md` on generated music, `rules.md`, `qa-gates.md`, recipe N, and
  pointers from the brief template, the beginner's guide and SKILL.md. For a trailer the new
  page replaces three defaults: music before storyboard, an accent at every slide start
  (headlines arrive silently), and no enlargement of screens (up to 1.6 times, looked at full size).
- README rewritten to be shorter and clearer: three steps to start, a table to pick a film,
  a drawn example of a trailer, a moving preview, who does what, and grouped guides.

## 1.9.3 (2026-12-22)

- A "Sample data" label is now banned in every film, thumbnail and post. It was required
  by default (rule 6) unless the owner waived it. The rule, gates, examples, recipes and
  guides now say never to add it, and the example checks fail a film that shows it.
  Screens still use demo data with checked fictional names. A film's own `claims.json`
  and `checks.json` made from the old examples need the label moved to the forbidden list.

## 1.9.2 (2026-11-25)

- `media/`: a second example film, the approved 60 s feature launch film the 1.9.0 page
  came from (720p, poster, storyboard sheet). Its brand, footage, photos and music are not
  MIT. `.gitignore` now lets example videos in `media/` be committed, which also restores
  the first example's video link.
- `rebuild-on-a-teammates-cut.md` and README: the three disclosed gaps are now told as
  closed, with how: a real AI reply recorded again after the prompt changed, ending posts
  rebuilt by hand in the editor, and headlines checked against the product and approved.
- `rebuild-on-a-teammates-cut.md`: new section 11, closing the gaps and the launch: a
  recorded AI reply goes stale when the feature changes, building a design by hand through
  the real controls, refreshing what the harness serves for a newer build, claims checked
  against code, feature flags read for the audience the copy names, launch copy per platform, and
  thumbnails in the brand's own pattern with the product as the subject. Section 10's
  white-level check now measures a flat area.
- `recipes.md`: recipe M step 8, launch posts and thumbnails. `rules.md`: two rules.

## 1.9.1 (2026-11-16)

- `rebuild-on-a-teammates-cut.md`, recipe M and `rules.md`, after a three-model review of
  1.9.0: recipe M now requires real editor steps for an ending post, shows the candidate
  to the owner before it goes on a shared page, reads only a clean copy of a teammate's
  project, and treats converted delivery files as new bytes to gate and approve. The
  page states music provenance as records rather than similarity, drafts a product
  ticket for the owner instead of filing it, corrects the colour-range failure (crushed
  blacks, not washed out) and checks pixels plus all four colour tags, resets timestamps
  before trimming a mix, reports true peak in dBTP, gates the sound of web copies, and
  lists a third disclosed gap (two headlines without a recorded approval). The six rules
  get their own heading and a seventh on web-copy sound.

## 1.9.0 (2026-11-15)

- New `references/rebuild-on-a-teammates-cut.md`, from rebuilding a designer's own 60 s
  cut of a launch film on real product output, 13 versions in four formats: what to take
  from their project and what to rebuild, design-led scenes instead of dense screens,
  answering every asset request in the capture harness, holding the film for a product
  fix rather than showing hand-made designs under an AI-feature headline, ending posts a
  brand would share, pacing a before, action and result, sound effects made in-house with
  measured headroom, narrow-format traps, one review page for everyone, standard-range
  final files, and tooling traps. Docs only; the production's scripts are not ported.
- `rules.md`: six rules from the same production.
- `recipes.md`: recipe M, rebuild a teammate's cut on the real product.
- README and SKILL.md point to the new page.

## 1.8.0 (2026-11-09)

- `rework-after-feedback.md`: new section 9, the second round of notes on the same film:
  real per-size exports checked against a hash manifest instead of crops of one
  screenshot, lockups measured on a rendered still, layout branches that lose an
  entrance in one format, stale fingerprints from the previous round, inserting after a
  line rather than into it, claims entries for owner-requested copy, statement cards that
  drift, naming a reviewer's fallback model, and proving the gate runner's exit status.
- `rules.md`: four rules from the same round.

## 1.7.0 (2026-11-08)

- New `references/rework-after-feedback.md`, from reworking an approved 91 s launch film in
  four formats after the team's notes (an irrelevant motif, an end design too small to
  post, an unknown word): turning notes into viewer problems, searching every take for a
  retired word, what the product's AI feature really does, finishing the end design with
  real editor steps, recorded AI replays and a hard spend limit, content-hash staging and
  three baselines, four narrow-format traps, OCR false alarms fixed in the frame, gate
  conflicts and exemptions labelled by who ruled, build-tool faults review caught, and the
  approval, final-file and hand-off steps. Docs only; the production's scripts are not
  ported.
- `rules.md`: rules from the same production.
- `recipes.md`: recipe L, rework an approved film after the team's notes.
- README and SKILL.md point to the new page.

## 1.6.0 (2026-11-02)

- New `references/first-film-for-beginners.md`: the whole job in very simple words, ten
  steps with what to type, what Claude does and what to check, using a real Design editor
  launch film as the example.
- New `references/change-an-approved-film.md`, from adding a 9.6 s beat to an approved
  79 s film in four formats: every later hit re-measured on the track's onsets (the final
  hit slid onto a weak onset while every gate passed), never rounding the bar, time ramps
  for long real takes, payoffs that must happen inside each narrow crop, an owner colour
  rule recorded as a line-by-line waiver while the contrast gate keeps measuring, an
  onset-strength gate to build (algorithm, starting numbers, planted defect), reused chunks that must hash their assets,
  gate drivers that fail on FAIL, broken detectors, disk floors, and waiting for the owner
  to listen before rebuilding. Docs only; the production's scripts are not ported.
- `music.md`: never round the bar; gate hits on onset strength.
- `recipes.md`: recipe K, add a beat to an approved film in every format.
- README and SKILL.md point to both pages.

## 1.5.0 (2026-11-01)

- New `references/polish-review.md`, from a 79 s feature launch film that passed its gates
  while the owner called its screens cut. It covers reviewing full-size frames of each
  candidate, re-checking the last list row by row, gate changes that hid real faults, polish
  and lifeless gates, recurring cursor and transition faults, product faults as owner
  decisions, and what stays open before release. Docs only; the production's scripts are
  not ported.
- `SKILL.md`: new non-negotiable, no review marks on frames.
- `rules.md`, `qa-gates.md`: rules and gates from the same production.
- `recipes.md`: recipe J, gates pass but the screens look cut.
- README and plugin descriptions point to the new page.

## 1.4.0 (2026-10-30)

- New `references/in-scene-motion.md`: product UI composited BEHIND a speaker (a person
  matte per output frame, behind and front layers, giant words passing behind the head)
  and made to move like a modern explainer from real screenshots. It covers:
  - studying a reference's motion at 0.25 s instead of stills (capture during playback
    when the video should not be downloaded);
  - parts declared on the source and verified with OCR line boxes;
  - clean bases (row-sampled fills under parts not yet arrived, proven by a gate) and
    nested parts as holes;
  - chart bars grown with a monotone reveal;
  - one cursor click whose result is true, and redacting personal data at ingest;
  - spring damping chosen from the overshoot cap, rest scale = fit / peak;
  - easing computed once as dense keyframes, and timing against a fixed cut with declared,
    measured reading-time exceptions;
  - what the gates caught in the first runs, and recovering a production after a reboot
    wiped its temporary workspace.
  Docs only; the production's scripts are not ported.
- `qa-gates.md`: gates for in-scene UI and motion, each with its planted defect.
- `rules.md`: rules for in-scene UI and motion; never keep a production in a temporary
  directory.
- `recipes.md`: recipe I, put the product UI in the room.
- SKILL.md, README and plugin descriptions point to the new page.

## 1.3.0 (2026-10-27)

- New `references/footage-edit.md`: editing real footage of people. Consent per person
  and channel bound to the recordings' hashes; a measured review of an editor's cut;
  measuring the raw-to-edit offset around every reused range against a recorded value; cut points from the waveform, not
  transcript word times (with a written exception for joins that have no silence);
  reusing an editor's b-roll (measured burned-caption band, crop tables, hold instead
  of stretch, layout changes snapped to captions); privacy for reused product footage
  (a person reviews every distinct frame the cut shows and the cut is bound to those
  frames by hash, because an OCR allowlist fails open); quiet mic tracks; vertical layouts without upscaling; promoting the
  exact candidate the owner watched, consent recorded before any processing, exact final manifests, finals-only export, and
  retention implemented in code. Docs only; the two productions' scripts are not
  ported.
- `rules.md`: a section of rules for real footage of people.
- `qa-gates.md`: gates for footage edits, each with the planted defect that proves it
  (none ships as a script), and three lessons from building them.
- `recipes.md`: recipe H, short vertical cuts from a talking-head video.
- SKILL.md, README and plugin descriptions point to the new page.

## 1.2.3 (2026-10-06)

- New `references/brief-template.md`: the one message to write first. A copy-and-fill
  template, what each field is for with a good and a bad answer, and three filled-in
  briefs (a problem-led hero, a feature launch, a brand introduction).
- README quick start, recipes and SKILL.md point to it.

## 1.2.2 (2026-10-06)

- New `references/recipes.md`: the exact messages to type into Claude Code, one by one
  and in order, for seven kinds of film (problem-led hero, single feature launch, brand
  introduction, white-label or theme re-skin, re-render after a release, pre-launch from
  design exports, ad cut-downs), with one-time setup, what happens after each message,
  and short replies for common decisions.
- README links the recipes from the examples section.

## 1.2.1 (2026-10-05)

- New `references/walkthrough.md`: the whole job from the owner's side in nine steps
  (what you say, what Claude asks, what it runs, what you check), feedback phrasings
  that work, seven worked example prompts, doing it by hand with the example files,
  and a troubleshooting table from the case study's failures.
- README: a step-by-step section and a table of example prompts to start from.

## 1.2.0 (2026-10-05)

From three more cuts of the case-study film (v10 correct, v11 problem-led, v12 "wow"),
and the pipeline that delivered them.

- New `references/story.md`: why a crisp feature catalogue got no "aha", the
  problem-led structure (pain line, graphic "before", real "after", recap, proof,
  ask), showing pain instead of naming it, one signature moment on the biggest lift,
  payoff push-ins, escalation measured in events per beat, layout bugs that look like
  story problems.
- New `references/rebrand-capture.md`: capturing a real white-label or theme re-skin
  (fake tenant host mapped in the browser only, rewritten asset paths, seeding the
  branding the app hydrates from, fail-closed brand gates with a negative control,
  changed-pixel exit, verified colour targets, attestation).
- New `references/pipeline-ops.md`: the S0 to S3 one-command pipeline, owner gates kept
  outside the sandbox (decisions, footage and mock-up approvals, script approval
  record, protected-tree baseline, candidate versus final), measured macOS Seatbelt
  facts, process and cleanup rules, and tooling traps (Vision OCR blank inside the
  sandbox until warmed, ffmpeg without `-y` keeping an old file, Cyrillic lookalikes
  from OCR, a Homebrew upgrade changing a pinned binary).
- Gates: empty, push, no-text mock-ups, rendered events, event-cue sync, re-skin brand
  colour and re-skin text, final text on every encode; lessons (SSIM cannot tell two
  brands apart, OCR gates must fail closed, sample the whole moment, overlaps change
  what OCR sees); every gate planted with a defect on every run.
- Styles: a third style, problem-led story. Rules: a story section and operations rules.
- Case study: v10 to v12. README: rewritten with the why, the example film, the
  structure, the checks, safety and sign-off.
- `media/`: the v12 example film (720p), its poster and a storyboard.

## 1.1.0 (2026-10-03)

From two more cuts of the case-study film (v8 crisp real-app, v9 chapter style).

- New `references/styles.md`: the crisp real-app style (2x state-sequence
  capture, zero upscale, cursor inside the camera layer, reframe instead of
  retouch) and the chapter style (brand pill, one-bar chapter cards on the
  standard reading rule, typed lead phrase, stickers in action order, chips cut
  from real UI), plus rendering facts: hide with opacity not visibility,
  `immediateRender: false` on later `fromTo` tweens, emoji as PNGs.
- Gates: crisp, fidelity, cursor, hold and leak gates documented, with lessons
  (a probe page is not the renderer, cap masks, re-read OCR misses at a second
  scale, exclude designed moments explicitly, gates exit nonzero).
- Capture: state sequences with pin checks and atomic promotion.
- Case study: v7 to v9 rows and what their reviews found.

## 1.0.1 (2026-10-02)

- Illustrations: use real transparency, not `mix-blend-mode: multiply` (animated
  layers are isolated and the blend stops applying); Codex image runs need
  `--skip-git-repo-check` outside a repo.
- Rules: disclosures (sample-data chips, beta tags) may be waived by the owner,
  recorded and then enforced as forbidden strings; shortened lines must stay
  narrower than the page line.

## 1.0.0 (2026-10-02)

Hardened after a /tri-review (Claude + Codex + Gemini, walkthrough and operations passes) before
the first public push; see the commit log for each fix.

- First release: the `/product-film` skill, distilled from a 50 s agency hero
  film (see `references/case-study.md`).
- Rules with the failure behind each one, a 10-phase workflow, and references
  for music, claims, safe real-app capture, illustrations and QA gates.
- Scripts: `music_map.py` (BPM, phase, per-bar energy, lifts), `mix.py`
  (one-excerpt music, peak-aligned SFX, ducking, loudness, M1/M2 gates),
  `reading_rule.py`, `ocr_gate.py` + `ocr.swift` (every-frame OCR on macOS),
  `rename.py`, `fetch.sh` (quarantined, hashed asset fetch), `render.sh`
  (HyperFrames render with staging, timeout, process-group cleanup, disk floor)
  and an offline deny-by-default Playwright capture harness template.
