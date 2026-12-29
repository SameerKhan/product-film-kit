<p align="center">
  <img src="media/readme-banner.png" alt="Launch films from your real product. You describe it, Claude Code makes it." width="100%">
</p>

<p align="center">
  <a href="#start-in-four-steps"><b>Start here</b></a> ·
  <a href="#pick-your-film"><b>Pick your film</b></a> ·
  <a href="#commands"><b>Commands</b></a> ·
  <a href="#watch-two-films-it-made"><b>Watch examples</b></a> ·
  <a href="#guides"><b>Guides</b></a> ·
  <a href="CHANGELOG.md"><b>What's new</b></a>
</p>

# product-film-kit

Tell [Claude Code](https://claude.com/claude-code) about your product in plain words, and it
makes the video: the story, your real screens, the motion, the voice or the music, and the
sound. You watch, say what you think, and approve. You do not need video software or
editing skills.

<p align="center">
  <img src="media/readme-kinds.png" alt="Three made-up examples. Launch trailer, about 20 seconds: huge words that say a feature is here. How-to video, about one minute: a voice and real steps that teach it. Landing page film, about 50 seconds: a problem, then your product." width="100%">
</p>

## Start in four steps

You need [Claude Code](https://claude.com/claude-code) and [a few free tools](#what-you-need).

**1. Open Claude Code in a new folder.** On a Mac or Linux, open Terminal and type these three lines, one at a time.
New to it? Here is the [Claude Code quickstart](https://code.claude.com/docs/en/quickstart).

```bash
mkdir -p ~/my-film
cd ~/my-film
claude
```

**2. Install the kit, once.** Type these two lines inside Claude Code, one at a time:

```text
/plugin marketplace add SameerKhan/product-film-kit
/plugin install product-film@product-film-kit
```

**3. Say what you want.** Copy one of these and change the parts in brackets.

```text
/product-film Make a 20 second launch trailer for [feature]. Its page is [link].
```

```text
/product-film Make a one minute how-to video with a narrator for [feature]. Show me the lines first.
```

```text
/product-film Make a 50 second film for [your page URL]. Our buyers are [who].
```

If `/product-film` is not found, or something else answers, type `/reload-plugins`, then try `/product-film:product-film`.

Claude asks for anything that is missing. For a better first try, use a
[full message](#full-messages-to-copy).

**4. Watch and answer.** You see a plan first, then stills or a short sample, then the film. Say
what you feel in your own words: "too fast", or "the voice sounds bored". When it is right,
reply **"Approved."** Claude does not post it anywhere.

> [!TIP]
> Never made a video before? Read
> **[your first launch film, explained very simply](plugins/product-film/skills/product-film/references/first-film-for-beginners.md)**.

## Pick your film

| You want | Length | Tell Claude to follow |
|---|---|---|
| **To announce one new feature** on social, in your app and on its page | about 20 s | [Launch trailer](plugins/product-film/skills/product-film/references/launch-trailer.md) |
| **To teach one feature**, with a voice and real steps | about 1 min | [How-to video](plugins/product-film/skills/product-film/references/how-to-video.md) |
| **A film for your landing page** that shows buyers their problem being solved | 45 to 60 s | [Recipe A](plugins/product-film/skills/product-film/references/recipes.md#recipe-a-problem-led-landing-page-hero-about-50-s) |
| **To show one feature working**, with music and no voice | about 30 s | [Recipe B](plugins/product-film/skills/product-film/references/recipes.md#recipe-b-single-feature-launch-about-30-s-crisp-real-app) |
| **To introduce your brand** | about 45 s | [Recipe C](plugins/product-film/skills/product-film/references/recipes.md#recipe-c-brand-introduction-about-45-s-chapter-style) |
| **Short ads** from a film you already like | 6 and 15 s | [Recipe G](plugins/product-film/skills/product-film/references/recipes.md#recipe-g-ad-cut-downs-from-an-approved-film) |
| **Vertical clips** of someone talking to camera | up to 60 s | [Recipe H](plugins/product-film/skills/product-film/references/recipes.md#recipe-h-short-vertical-cuts-from-a-talking-head-video) |
| **To change a film** after your team has watched it | any | [Recipes K and L](plugins/product-film/skills/product-film/references/recipes.md#recipe-k-add-a-beat-to-an-approved-film-in-every-format) |

Every recipe lists the exact messages to type, in order.
[See all of them](plugins/product-film/skills/product-film/references/recipes.md).

## Commands

There is one command to learn: **`/product-film`**, followed by what you want. After that you
just talk.

| When | Say |
|---|---|
| **Start** | `/product-film Make a ...` |
| **You want to see it early** | "Show me stills before you build." or "Build only the first 9 seconds, with sound, and stop." |
| **The look is right** | "Good. Finish the film in the same look." |
| **Something feels off** | "The picture is right. The sound should move with the typing." |
| **You want a second opinion** | "Let a viewer and a listener who have never seen it check it." |
| **You need another size** | "Make the tall version." or "Make a 6 second cut." |
| **You want proof** | "Show me the licence table." or "Which checks ran, and what did they find?" |
| **Your team sent notes** | "Here are the notes. List what you will change first." |
| **It is right** | "Approved." |

**Look after the kit.** Type these in Terminal, not inside Claude Code. Restart Claude Code after an update.

| To | Type |
|---|---|
| Get the newest version | `claude plugin marketplace update product-film-kit`<br>then `claude plugin update product-film@product-film-kit` |
| See what is installed | `claude plugin list` |
| Turn it off, or on again | `claude plugin disable product-film@product-film-kit`<br>`claude plugin enable product-film@product-film-kit` |
| Remove it | `claude plugin uninstall product-film@product-film-kit` |

### Full messages to copy

<details>
<summary><b>Launch trailer</b>, about 20 seconds</summary>

```text
/product-film Make a launch trailer.
PAGE: [link to the feature's page, or the lines you may use]
ONE SENTENCE: [late invoices get a reminder without you writing it]
WHY THEY WOULD WANT IT: [no more chasing clients]
SCREENS: [folder with screenshots, or how to start the app with made-up data]
OFFER AND LIMITS: [free for your first 5 clients]
BUTTON: [Start free, example.com]
NEVER SAY: [guaranteed, always]
LOOK: white and [brand colour], [your website font], logo at [file]
FORMATS: wide and tall
Show me the scenes and their timing. Then build only the first 8 to 9 seconds, with
sound, in both formats, and stop.
```

</details>

<details>
<summary><b>How-to video</b>, about one minute, with a narrator</summary>

```text
/product-film Make a how-to video.
FEATURE: [name, and its help page or feature page]
WHO IT IS FOR: [one job title]
THE CHORE IT ENDS: [find it, copy it, send it again, every week]
THE RESULT: [what they can see afterwards]
OFFER AND LIMITS: [free for your first 5 clients]
APP: [address of a demo workspace; I will sign in myself]
VOICE: suggest three we may use in company videos, and let me hear the same two lines in each
LOOK: [brand colour], [your website font], logo at [file]
First show me the lines and the list of steps, and stop.
```

</details>

<details>
<summary><b>Landing page film</b>, about 50 seconds</summary>

```text
/product-film Make a 50 second film for [your page URL].
Our buyers are [who]. Their problems are [1], [2] and [3].
Show each problem, then our real app solving it. Landscape and square.
```

</details>

More, for every kind of film and every kind of change: [the recipes](plugins/product-film/skills/product-film/references/recipes.md).

## How a 20 second trailer works

One object carries the viewer from the first second to the button. In this made-up example
it is the orange highlight: it marks the problem, fills the screen, lands in the real
setting, marks the result and becomes the button.

![Six frames of a made-up trailer: late invoices pile up, the name Auto reminders fills the screen, a setting is shown, the client answers Paid, 12 invoices are paid, and a Start free button.](media/readme-trailer-beats.png)

Four things made our own trailer work after six earlier versions were set aside:

- **Watch a short sample first.** Judge the look and sound in 9 seconds before anyone
  builds 20.
- **It keeps moving.** The version that looked machine made stood still on about 1 frame in 5.
- **Actions have a sound**: typing, pops, sweeps, the press of the button.
- **Keep it flat and big.** Two colours, one headline, one piece of the real product.

[Read the full method, with prompts to copy](plugins/product-film/skills/product-film/references/launch-trailer.md).

## How a one minute how-to works

The voice is recorded first, and every click lands on its word. This is the same made-up
invoice tool:

![Six frames of a made-up how-to video: the question, the chore done by hand, a click on Settings, a close up of one choice, the list of reminders sent, and a Start free button.](media/readme-howto-beats.png)

What we learned making three of them:

- **Film the real app.** Drawn screens taught buttons that no longer existed.
- **Listen before anyone else does.** A flat voice passed every scripted check.
- **Plain, lively sentences beat emotion settings.** Blind listeners agreed.
- **Check the licence of every sound, voice and photo.** "It was in a shared folder" is not one.

[Read the full method, with a licence table to copy](plugins/product-film/skills/product-film/references/how-to-video.md).

## Watch two films it made

<p align="center">
  <img src="media/readme-preview.gif" alt="A few seconds of a launch film made with the kit: a design editor opens from a post, a croissant advert is edited, and a caption becomes three designs." width="720">
</p>

| | |
|---|---|
| [![Six moments from the agency film](media/example-agency-hero-storyboard.jpg)](media/example-agency-hero-720p.mp4) | [![Moments from the design editor film](media/example-designs-launch-storyboard.jpg)](media/example-designs-launch-720p.mp4) |
| **[Agency page film](media/example-agency-hero-720p.mp4)** (54 s). Four problems agencies have, each solved in the real app. | **[Design editor launch](media/example-designs-launch-720p.mp4)** (60 s). A new feature shown through real posts made in it. |

Both were made for [Social Champ](https://www.socialchamp.com). The product screens are real,
with demo data. In the second, the people are AI-generated photos from the product's own
templates and the names are made up. The story of how the first one went through twelve versions is in the
[case study](plugins/product-film/skills/product-film/references/case-study.md).

## Who does what

| Step | You | Claude |
|---|---|---|
| **Brief** | describe the product, the viewer and the offer | reads your page and asks what is missing |
| **Plan** | cut anything untrue or boring | writes the scenes, timed to the beat |
| **Screens** | check that no real customer shows | captures your real app from a local copy, with demo data |
| **Build** | watch the stills or the sample | animates and renders every format |
| **Sound** | listen, choose a voice or a track | records and checks the voice, fits the music, puts sounds on the action |
| **Checks** | nothing | checks the words, motion and sound, then fixes faults |
| **Approve** | watch every format, say yes or no | hands you the files; posting stays with you |

You get the film in the formats you ask for, a cover image, smaller web versions, and a list of which checks ran and what they found.

## The promises it keeps

- **Your real product.** Screens are never AI-generated.
- **True words.** Every line comes from your page or from you, and limits stay next to the claim.
- **No real customers.** Made-up data only, and names are searched for first.
- **Your live site is left alone.** The app is filmed from a local copy with network requests
  blocked or answered by test data. No test signups. A how-to may film a demo workspace instead,
  on a test server, only with your yes, and with changes blocked everywhere else.
- **Your approvals count.** They are kept apart from the tools that build the film. If something you approved changes, delivery stops until you
  approve it again. [How this works](plugins/product-film/skills/product-film/references/pipeline-ops.md).
- **Checked before you watch.** Some checks are ready-made scripts, others are written for
  your film, and Claude says which ones ran. [See the checks](plugins/product-film/skills/product-film/references/qa-gates.md).
- **Nothing is published for you.** Posting is always your own step.

## What you need

| Needed | For |
|---|---|
| [Claude Code](https://claude.com/claude-code) | running the skill |
| `ffmpeg`, Python 3.9 or newer, Node 22 | sound, checks and rendering |
| [HyperFrames](https://github.com/heygen-com/hyperframes), or another tool that renders HTML to video | turning the film into MP4 |
| Music, sound effects and, for a how-to, a voice you may use | licensed, or generated for the film (you bring the account) |

On a Mac with [Homebrew](https://brew.sh), type these in Terminal before
you start Claude Code. The last line should answer with `v22` and more numbers.

```bash
brew install ffmpeg node@22 python
export PATH="$(brew --prefix node@22)/bin:$PATH"
node -v
```

Type the `export` line again whenever you open a new Terminal window for a film.

Claude can guide you through the rest.

Two more, depending on the film: Playwright with Chrome if Claude should capture your app (or
supply screenshots yourself), and a Mac with `swiftc` for the check that reads the text in the
frames. For a sound review, use a model that can hear audio, or ask someone who has not seen the film.
If you have neither, Claude stops and says so.

## Guides

**Start**
- [Your first film, very simply](plugins/product-film/skills/product-film/references/first-film-for-beginners.md)
- [The brief: a form to fill in, with examples](plugins/product-film/skills/product-film/references/brief-template.md)
- [Recipes: the exact messages to type](plugins/product-film/skills/product-film/references/recipes.md)
- [Walkthrough: the whole job, step by step](plugins/product-film/skills/product-film/references/walkthrough.md)

**Make it better**
- [Launch trailer](plugins/product-film/skills/product-film/references/launch-trailer.md) ·
  [How-to video](plugins/product-film/skills/product-film/references/how-to-video.md) ·
  [Story](plugins/product-film/skills/product-film/references/story.md) ·
  [Styles](plugins/product-film/skills/product-film/references/styles.md) ·
  [Music](plugins/product-film/skills/product-film/references/music.md) ·
  [Words and claims](plugins/product-film/skills/product-film/references/copy-and-claims.md)
- [Polish: when the checks pass but it still looks off](plugins/product-film/skills/product-film/references/polish-review.md)
- [Every rule, and the failure behind it](plugins/product-film/skills/product-film/references/rules.md)

<details>
<summary><b>More guides: changing a film, filming people, capturing your app</b></summary>

- [Change a film you already approved](plugins/product-film/skills/product-film/references/change-an-approved-film.md)
- [Rework a film after the team's notes](plugins/product-film/skills/product-film/references/rework-after-feedback.md)
- [Rebuild a teammate's cut with real product screens](plugins/product-film/skills/product-film/references/rebuild-on-a-teammates-cut.md)
- [Edit footage of someone talking](plugins/product-film/skills/product-film/references/footage-edit.md)
- [Put your product behind a speaker](plugins/product-film/skills/product-film/references/in-scene-motion.md)
- [Capture your app safely](plugins/product-film/skills/product-film/references/capture.md)
- [Capture a white-label or theme change](plugins/product-film/skills/product-film/references/rebrand-capture.md)
- [Illustrations](plugins/product-film/skills/product-film/references/illustrations.md)
- [Checks](plugins/product-film/skills/product-film/references/qa-gates.md)
- [Pipeline, sandbox and tooling traps](plugins/product-film/skills/product-film/references/pipeline-ops.md)

</details>

<details>
<summary><b>For developers: the scripts</b></summary>

They live in `plugins/product-film/skills/product-film/scripts/`, and each explains itself
at the top of the file. Claude runs them for you.

| Script | Does |
|---|---|
| `music_map.py` | measures a track: tempo, beats, where it builds and drops |
| `mix.py` | mixes music and sound effects and checks the result |
| `stillness.py` | finds frozen stretches in a film |
| `reading_rule.py` | checks a list of lines and times for reading speed |
| `claims_gate.py` | checks the text in the film's HTML against the approved copy |
| `ocr_gate.py` + `ocr.swift` | reads sampled frames to find required and forbidden text (macOS) |
| `rename.py` | swaps demo names in a copy of your app's source |
| `fetch.sh` | downloads assets safely (https only, allowed hosts, hashed) |
| `render.sh` | renders with a timeout and clean shutdown |
| `capture/harness.mjs` | captures real app screens with the browser's network access blocked |

Checks that depend on a film's own layout (safe areas, empty containers, camera pushes) are
described in the guides, and Claude writes them for your film. The film-specific pipelines
behind the examples are not in this repo.

</details>

## Questions

**Does it work without a finished product?** Yes, from design-file exports, clearly worded as
a preview. [Recipe F](plugins/product-film/skills/product-film/references/recipes.md#recipe-f-pre-launch-nothing-to-run-yet).

**How long does it take?** Hours of mostly unattended work for a trailer or a how-to, about a day for a
landing-page film. Most of your own time goes into watching and answering.

**What if I do not like it?** Say so in your own words. That is how both example films got good.

**Can I reuse the example films?** No. They are shown with permission, and their music, photos,
brand and customer logos have their own owners. The kit itself is free to use.

## Contributing

Issues and pull requests are welcome. Run `bash scripts/check.sh` before pushing. A new rule
must say which failure it prevents.

## Licence

[MIT](LICENSE) for the kit. The example films, their stills and the preview clip above, with
the brand, footage, photos, music and customer logos in them, are not covered by it and may
not be reused. Music, sounds and logos you add keep their own licences: read each one (some
forbid cutting or remixing) and keep a record.
