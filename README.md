# Group Project Kit

A Claude skill that organizes a group assignment from the lecturer's brief to presentation day.

[![Watch the 33-second demo](docs/demo.jpg)](https://aplis101.github.io/group-project-kit/)

**[Watch the 33-second demo](https://aplis101.github.io/group-project-kit/)**

## What you get

Give Claude the assignment and your teammates' names. It builds one folder where the names, colours and numbers match everywhere.

| # | Output | What it does |
|---|---|---|
| 1 | **Work split** | One page per person: their question, what to cover, the deadline |
| 2 | **Slides** | A 16:9 PDF with the presenter's name on every slide |
| 3 | **Presentation prep** | What each person says, a translation, likely questions and answers |

**1. Work split**

<img src="docs/work-split.png" width="520" alt="A page for one team member with their question, points to cover and deadlines">

**2. Slides**

<img src="docs/slides.png" width="720" alt="A slide showing a process flow, with the presenter's name at the top right">

**3. Presentation prep**

<img src="docs/prep.png" width="720" alt="A script in English beside its Arabic translation, with a likely question and its answer">

The people and numbers in these pictures are invented.

## Install

Copy this and send it to [Claude Code](https://claude.com/claude-code):

```
Add this skill: https://github.com/aplis101/group-project-kit
```

It needs Python 3.9+ and Chrome, Edge or Chromium. For the Word pages and image previews: `pip install python-docx pymupdf`.

<sub>For Claude: the skill is the [`group-project-kit`](group-project-kit) folder of this repository. Copy that folder to `~/.claude/skills/group-project-kit`. In a Claude app without access to your computer, use the `.skill` file from the [latest release](../../releases/latest) instead.</sub>

## Use

Ask in your own words:

- "Split this assignment between Nadia, Bagas and Yusuf."
- "Make our slides. We have 4 minutes."
- "Help us get ready for tomorrow. I present in English but understand Arabic better."

If your Claude is already connected to your course platform or chat, it can read the assignment and names from there. Connecting it is a separate setup and is not part of this skill. For WhatsApp, use the companion skill [WhatsApp Assistant](https://github.com/aplis101/whatsapp-assistant).

## Make it yours

Tell Claude what to change: colours, shorter scripts, a rule for one course. Your preferences are saved outside the skill, so an update does not remove them. See [make-it-yours.md](group-project-kit/references/make-it-yours.md).

English, Indonesian and Arabic are built in, in any pair.

## Good to know

- Check every number and claim before you present. The skill marks assumptions, but you answer the questions.
- Follow your course's rules on using AI.
- Before you share the folder, check who can open it. It holds your teammates' names.

## License

Code: [MIT](LICENSE). Bundled fonts: [SIL Open Font License](group-project-kit/assets/fonts/OFL.txt).
