# Make it yours

The defaults suit one group's taste. Everyone who uses the skill should end up with their own version. Start at level 1 and go further only when a real need shows up.

| Level | You want | Change | Example request |
|---|---|---|---|
| 1 | It to remember how you like things | `~/.group-project-kit/my-style.md` | "I present in Indonesian, translate for me into English" |
| 2 | Other colours, pace or sections | `~/.group-project-kit/style.json` | "Use green, and leave out the glossary" |
| 3 | A rule for one course or lecturer | a section in `my-style.md` | "In Statistics the method always comes first" |
| 4 | A new kind of slide | a function in `scripts/deck.py` | "Add a fishbone diagram slide" |
| 5 | A new output | a new script in `scripts/` | "Also make a poster" |

Levels 1-3 stay on the user's computer, outside the skill. Levels 4-5 change the skill itself.

If this session cannot write to the home folder (for example in a browser chat), give the user the file to keep and ask them to attach it next time. Do not claim it was saved.

## First-use questions

Ask at most these four, in one message, in the user's language. Then write `my-style.md`.

1. Which language do you present in, and which one do you understand best?
2. In a group, do you usually lead or take one part?
3. Do you want short text you can memorise, or fuller text to read?
4. Is there anything your lecturers always ask for?

```markdown
# My style (group-project-kit)
Updated: 2026-01-15

## About me
- Present in Indonesian, translate into English.
- I usually lead: give me the split and the group message first.

## Always
- My own script: at most 3 lines per slide.

## By course
- Statistics: method before results.

## Tried and dropped
- Bar charts with more than 6 bars: unreadable on the projector.
```

## style.json

Every field is optional.

```json
{
  "primary": "#14532D", "accent": "#CA8A04", "accent_light": "#FDE68A", "background": "#F7FAF7",
  "pace": 1.8,
  "hide": ["terms"],
  "labels": {"en": {"know": "Background"}},
  "css_slides": "h2{font-size:48px}", "css_prep": ""
}
```

- `pace`: comfortable words per second. Lower it for someone speaking a second language; the time checks follow it. To measure it, read 60 words aloud and divide 60 by the seconds.
- `hide`: any of `summary`, `qa`, `terms`, `know`, `ask`.
- `labels`: rename any label in `scripts/kit.py`.

Keep dark colours for `primary` and `accent`, because white text sits on them.

## The improvement loop

After each presentation, five minutes:

1. **Ask** what the lecturer said, which slide confused people, and which question nobody could answer.
2. **Sort** the answer. A one-off belongs to that project. A preference goes in `my-style.md`. Something that would help anybody goes in the skill.
3. **Change one thing at a time**, so you know what helped.
4. **Write the reason next to it.** A rule without a reason is hard to judge later, and nobody dares to remove it.
5. **Remove** rules that no longer earn their place. A shorter skill is followed better.

Good candidates for the next version: a checklist from your lecturer's rubric, a layout for charts from your field, a report template, a third language.

## Changing the skill itself

**A new slide layout.** Write a function in `scripts/deck.py` that takes `(s, p)` and returns HTML, add its name to `LAYOUTS`, add its CSS, and document its fields in `project-json.md`. Try it first with `"layout": "html"`; promote it once you have used it twice.

**A new output.** Copy the shape of `scripts/prep.py`: one `build(p)` that reads the same `project.json`. Then add it to the loop at the end of `scripts/build.py`.

**Test before you trust it.** Build both files in `examples/`, open the previews, and run a real project you already finished. Compare with the version you were happy with.

**Keep a copy of the working version** before editing, and note what changed in `CHANGELOG.md`.

## Sharing your version

1. Search the skill folder for names, student numbers, phone numbers, links and local paths. Use invented examples.
2. Leave `my-style.md` out. It describes you, not the skill.
3. Unpack the package in an empty folder and build an example from there.
4. Tell people what it does, what it needs, and that they should adapt it.
