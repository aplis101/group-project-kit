# project.json

Start from `examples/canteen.en-ar.json` (English with Arabic), `examples/canteen.id-ar.json` (Indonesian with Arabic) or `examples/parcels.en.json` (English only). All use invented people and numbers.

`**bold**` works in slide and brief text. In `say` and `next`, use `|` for a pause and `*word*` for stress.

## Top level

| Field | Required | Content |
|---|---|---|
| `lang` | yes | `id`, `en` or `ar`: language of the slides and script |
| `lang2` | no | `id`, `en` or `ar` for the side-by-side translation, or `null` |
| `course`, `group`, `task`, `title` | yes | `task` is also the slide footer |
| `lecturer`, `when`, `due_parts`, `due_final` | no | Plain text |
| `time_limit` | no | The lecturer's limit in minutes. The build warns when the scripts run longer |
| `style` | no | Settings for this project only, same fields as `style.json` in [make-it-yours.md](make-it-yours.md) |
| `brief` | yes | `task_text` (original wording), `context` (list), `links` (`[name, url]`), `rules` (optional) |
| `team` | yes | See below |
| `core` | yes | `[label, text, translation]` |
| `info` | no | `[text, translation]` |
| `slides` | yes | See below |
| `appendix` | no | Slides without a presenter |
| `summary`, `terms` | no | `[label, text, translation]` |
| `qa` | no | `[member key or "all", question, answer, question2, answer2]` |

## team

An object keyed by a short id. Slides refer to that id in `by`.

`name`, `role` (`[text]`), `part`, `question` and `role_answer` (`[text, translation]`) are required. Optional: `color`, `short`, `status`, and the lists `cover`, `facts`, `explain`.

## slides

Every slide has `by`, `sec`, `layout`, `title`, and `say` as `[label, text, translation]`. Optional: `next` (`[text, translation]`), `know` (`[label, text, translation]`), `ask` (`[question, answer, question2, answer2]`).

| `layout` | Its own fields |
|---|---|
| `cover` | `kicker`, `sub`, `visual`: `{left, right, sign, caption}`, each side `{label, big, note}` with `big` up to 3 characters |
| `flow` | `nodes`: `{t, d, key, mark, marks}`; `cards`: `{mark, t, d}`. `mark` is a number on the arrow before the node, `marks` a list of numbers on the node |
| `stats` | `items`: `{v, t, d, tone}`; `bars`: `{label, value, show, tone}`; `bars_title`; `cards`. `tone` is `good` or `bad` |
| `options` | `items`: `{t, d: [..], pick}`; `cards` |
| `plan` | `phases`: `{t, d}`; `cols` and `rows`; `cards`; `end` |
| `table` | `cols`, `rows`, `cards` |
| `html` | `html`: raw, not escaped |
