# Guides and scripts

Claude reads these by itself while it works. They are here for when you want to know why it does something, or want to do a part by hand.

**Start**
- [Your first film, very simply](../plugins/product-film/skills/product-film/references/first-film-for-beginners.md)
- [The brief: a form to fill in, with examples](../plugins/product-film/skills/product-film/references/brief-template.md)
- [Recipes: the exact messages to type](../plugins/product-film/skills/product-film/references/recipes.md)
- [Walkthrough: the whole job, step by step](../plugins/product-film/skills/product-film/references/walkthrough.md)

**Make it better**
- [Launch trailer](../plugins/product-film/skills/product-film/references/launch-trailer.md) ·
  [Story](../plugins/product-film/skills/product-film/references/story.md) ·
  [Styles](../plugins/product-film/skills/product-film/references/styles.md) ·
  [Music](../plugins/product-film/skills/product-film/references/music.md) ·
  [Words and claims](../plugins/product-film/skills/product-film/references/copy-and-claims.md)
- [Polish: when the checks pass but it still looks off](../plugins/product-film/skills/product-film/references/polish-review.md)
- [Every rule, and the failure behind it](../plugins/product-film/skills/product-film/references/rules.md)

**When you need them**
- [Change a film you already approved](../plugins/product-film/skills/product-film/references/change-an-approved-film.md)
- [Rework a film after the team's notes](../plugins/product-film/skills/product-film/references/rework-after-feedback.md)
- [Rebuild a teammate's cut with real product screens](../plugins/product-film/skills/product-film/references/rebuild-on-a-teammates-cut.md)
- [Edit footage of someone talking](../plugins/product-film/skills/product-film/references/footage-edit.md)
- [Put your product behind a speaker](../plugins/product-film/skills/product-film/references/in-scene-motion.md)
- [Capture your app safely](../plugins/product-film/skills/product-film/references/capture.md)
- [Capture a white-label or theme change](../plugins/product-film/skills/product-film/references/rebrand-capture.md)
- [Illustrations](../plugins/product-film/skills/product-film/references/illustrations.md)
- [Checks](../plugins/product-film/skills/product-film/references/qa-gates.md)
- [Pipeline, sandbox and tooling traps](../plugins/product-film/skills/product-film/references/pipeline-ops.md)

## The scripts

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

## How approvals work

Your approvals are kept apart from the tools that build the film. If something you approved changes, delivery stops until you
approve it again. [How this works](../plugins/product-film/skills/product-film/references/pipeline-ops.md).
