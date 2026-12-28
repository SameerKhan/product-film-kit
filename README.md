# product-film-kit

<p align="center">
  <img src="media/readme-demo.gif" width="760" alt="Nine seconds of a launch film made with the kit. Unread emails pile up beside the words Still chasing client approvals, a cursor approves a post in the real app, and the whole app changes from orange to blue.">
</p>

Describe your product to Claude Code in plain words, and it makes the launch video from your real app: the story, the screens, the motion, the music and the sound.

You don't need video software, and you don't need to know how to edit. You watch, you say what you feel ("too fast", "this bit is boring"), and Claude goes and fixes it. The clip above is from a film made this way for [Social Champ](https://www.socialchamp.com), and [here is a whole one](media/example-designs-launch-720p.mp4), 60 seconds long. Watch it with the sound on, because a lot of the work went into the music!

## Install

Make a folder for your film, open [Claude Code](https://claude.com/claude-code) in it, and type these one at a time:

```text
/plugin marketplace add SameerKhan/product-film-kit
/plugin install product-film@product-film-kit
```

Then try it on something you have already shipped:

```text
/product-film Make a 20 second trailer for [your feature]. The words come from [its page].
Show me the scenes first. Then build only the first 9 seconds, with sound, and stop.
```

Nine seconds is enough to know if you like the look, and changing your mind at that point is cheap. When it feels right, say "Good. Finish the film in the same look."

## Which film do you want?

Open the one that sounds like you, copy the message, and change the parts in brackets.

<details>
<summary><b>I have one new feature to announce</b> (about 20 seconds)</summary>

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

[How a trailer is built, step by step](plugins/product-film/skills/product-film/references/launch-trailer.md)

</details>

<details>
<summary><b>My landing page needs a film</b> (45 to 60 seconds)</summary>

```text
/product-film Make a 50 second film for [your page URL].
Our buyers are [who]. Their problems are [1], [2] and [3].
Show each problem, then our real app solving it. Landscape and square.
```

[Recipe A has the rest of the messages](plugins/product-film/skills/product-film/references/recipes.md#recipe-a-problem-led-landing-page-hero-about-50-s)

</details>

<details>
<summary><b>I want to show one feature working, step by step</b> (about 30 seconds)</summary>

```text
/product-film Make a 30 second launch film for [feature] on [its page URL]. Crisp real-app
style: one problem line, the real flow, the result, the call to action. Landscape and square.
```

[Recipe B](plugins/product-film/skills/product-film/references/recipes.md#recipe-b-single-feature-launch-about-30-s-crisp-real-app)

</details>

<details>
<summary><b>People don't know who we are yet</b> (a 45 second introduction)</summary>

```text
/product-film Make a 45 second introduction film for first-time visitors to [your site].
Chapter style: a title card per feature. Our three core features are [1], [2], [3].
```

[Recipe C](plugins/product-film/skills/product-film/references/recipes.md#recipe-c-brand-introduction-about-45-s-chapter-style)

</details>

<details>
<summary><b>I already have a film I like, and I need short ads from it</b> (6 and 15 seconds)</summary>

```text
From the approved film, make a 15 second cut and a 6 second cut, plus 9:16 versions of both.
```

[Recipe G](plugins/product-film/skills/product-film/references/recipes.md#recipe-g-ad-cut-downs-from-an-approved-film)

</details>

<details>
<summary><b>Something else</b> (someone talking to camera, a film with team notes, a product that isn't built yet)</summary>

- [Vertical clips of someone talking](plugins/product-film/skills/product-film/references/recipes.md#recipe-h-short-vertical-cuts-from-a-talking-head-video)
- [Your team watched the film and sent notes](plugins/product-film/skills/product-film/references/recipes.md#recipe-l-rework-an-approved-film-after-the-teams-notes)
- [Nothing to show yet, only designs](plugins/product-film/skills/product-film/references/recipes.md#recipe-f-pre-launch-nothing-to-run-yet)
- [All the recipes](plugins/product-film/skills/product-film/references/recipes.md)

</details>

## How it goes

```mermaid
flowchart TD
  A[You describe the product] --> B[Claude plans the scenes]
  B --> C[You watch a short sample or stills]
  C --> D{How does it feel?}
  D -- not yet --> E[You say why, in your own words]
  E --> C
  D -- good --> F[Claude builds every size and checks it]
  F --> G[You watch it all and say Approved]
```

A trailer takes hours, mostly without you. A landing page film takes about a day. Claude does the capturing, the animation, the mixing and the checks, and most of your own time goes into watching and answering.

## Twelve versions (yes, twelve)

The film at the top went through twelve versions before it was right. The notes along the way were "too slow", then "monotonous", then "screens look pretty empty", then "looks nice, but no wow". Each of those became a rule in the kit, so hopefully your film doesn't need twelve. The whole story is in [the case study](plugins/product-film/skills/product-film/references/case-study.md).

The 20 second trailer took a few goes too. Six versions were set aside, and the sixth had passed every single check! It still looked machine made. When we measured it, about 1 frame in 5 was standing still. So now there is a check for that, and you get to see a short sample before anyone builds the whole thing.

This is what we ended up with, drawn here for a made-up invoicing app. Follow the orange, it carries you from the problem to the button:

![Six frames of a made-up trailer: late invoices pile up, the name Auto reminders fills the screen, a setting is shown, the client answers Paid, 12 invoices are paid, and a Start free button.](media/readme-trailer-beats.png)

## What it won't do

It won't draw a fake version of your product with AI, the screens are always real. It won't write a claim that isn't on your page or approved by you. It films your app from a local copy with made-up data, so no real customer shows up in it and nobody touches your live site. And it never posts the film anywhere, that part is yours.

## What you need

On a Mac with [Homebrew](https://brew.sh), one line covers most of it:

```bash
brew install ffmpeg node@22 python
```

You also need music you are allowed to use (read the licence, some forbid cutting the track). [HyperFrames](https://github.com/heygen-com/hyperframes) turns the film into a video file, and Claude downloads it when it first renders. If Claude is going to film your app for you it needs Playwright and Chrome, or you can hand it screenshots.

One of the checks reads the words inside the frames, and that one only works on a Mac.

## Read more

If you have never made a video before, start with [your first launch film, explained very simply](plugins/product-film/skills/product-film/references/first-film-for-beginners.md). It assumes nothing!

[All the guides and scripts](docs/guides.md) · [What's new](CHANGELOG.md) · The people in the [example film](media/example-designs-launch-720p.mp4) are AI-generated photos from the product's own templates · [All my Claude Code skills](https://www.sameerahmedkhan.com/claude-code-skills/)

Issues and pull requests are welcome. Run `bash scripts/check.sh` first, and if you add a rule, tell us which failure it prevents.

The kit is [MIT](LICENSE). The example films and the clip at the top are not, [here is why](media/LICENSE.md).
