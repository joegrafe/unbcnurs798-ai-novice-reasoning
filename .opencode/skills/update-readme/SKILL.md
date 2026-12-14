---
name: update-readme
description: Refresh README.md in the NURS798 vault so it shows an accurate, plain-language tree diagram of the vault's folders and files, plus the paper's table of contents and the Miscellaneous list. Use when Joe asks to update, refresh or regenerate the README, or runs /update-readme. Edits README.md only.
metadata:
  copilot-enabled-agents: claude, opencode
---

# Update the README

Brings `README.md` in line with what is actually in the vault, for readers who have never used Obsidian, Git or Zotero (for example Joe's faculty supervisor, Dr. Waters).

## Hard limits

- **Edit `README.md` and nothing else.** Do not create, rename, move or delete any other file or folder, and do not change any other note, even to fix something you notice. Report problems in your reply instead.
- **Describe what each part of the vault is for, never what the paper says.** `AGENTS.md` forbids AI-drafted paper text. Do not read, summarize or quote the Abstract, Introduction, Background, Methods, Results, Discussion or Conclusion notes, or literature notes. Only their names, locations and counts go in the README.
- Do not commit or push. The vault's own backup handles that.
- Use the Edit tool on `README.md` (or Write if the file is missing), so Copilot shows Joe a diff.

## Steps

### 1. Read the current README

Read `README.md` in full. Keep:

- the `#` title line exactly as Joe wrote it
- Joe's wording in the Miscellaneous list for any item that still exists. Change an entry only if its link is broken, the item is gone, or a fact in it (such as "empty for now") is now wrong.

### 2. List what is in the vault

From the vault root, run (PowerShell):

```powershell
Get-ChildItem -Recurse -Force | Where-Object { $_.FullName -notmatch '\\(\.git|\.obsidian|\.claude|\.copilot|\.pandoc|\.stfolder|\.trash|\.smart-env)(\\|$)' } | ForEach-Object { $_.FullName.Substring((Get-Location).Path.Length + 1) + $(if ($_.PSIsContainer) { '\' } else { '' }) }
```

Also read `.gitignore` and leave out anything it ignores.

### 3. Decide what to show (keep it simple)

**Leave out entirely:**

- hidden folders and files, i.e. any name starting with `.` (`.git`, `.obsidian`, `.claude`, `.copilot`, `.pandoc`, `.stfolder`, `.gitignore`). These are settings, not project content.
- everything inside `copilot/skills/`. Show the folder as a single line.
- backups and scratch files (`*.bak`, `~$*`, `*.tmp`)

**Summarize instead of listing:**

- `copilot/copilot-conversations/`: one line with the number of saved chats, never the file names.
- `Zotero/Sources/` and `Literature Notes/`: one line with the count (for example "12 reference notes"). List file names only if there are 3 or fewer.
- Any folder with more than 5 files: give a count, not the names.

**Show by name:**

- the seven numbered paper folders (`01 Abstract` … `07 Conclusion`) and the note inside each
- `README.md`, `AGENTS.md`, templates, and Pandoc files

**Depth:** at most 3 levels below the vault root. Mark empty folders "(empty for now)".

### 4. Write the plain-language labels

Give every line in the tree a short label after `←`, of 8 words or fewer, in everyday words. Rules:

- Say what it is for, not how it works: "your reading notes on each study", not "Zotero-integration output".
- Explain each tool name once, the first time it appears: Zotero = "reference manager", Pandoc = "converts the paper to Word", Copilot = "AI assistant inside Obsidian".
- No jargon such as repo, vault config, YAML, frontmatter, CSL or JSON in the labels. Say "citation style" instead of CSL, and "library export" instead of JSON.

Use these labels for the known parts, and write new ones in the same style for anything new:

| Item | Label |
|---|---|
| `README.md` | this page: map of the project |
| `AGENTS.md` | rules for how AI may be used |
| `01 Abstract` … `07 Conclusion` | one folder per section of the paper |
| `Literature Notes/` | Joe's reading notes on each study |
| `Zotero/` | reference manager files |
| `Zotero/Sources/` | one note per reference (citation + abstract) |
| `Templates/` | blank formats for new notes |
| `Pandoc/` | converts the paper to Word |
| `Exports/` | finished Word/PDF copies of drafts |
| `copilot/copilot-conversations/` | record of every AI chat |
| `copilot/skills/` | AI formatting instructions (not the paper) |

### 5. Draw the tree

Put it in a fenced `text` code block with box-drawing characters. Folders end in `/`. Folders come first, in the same order as the vault's file list (numbered paper folders first), then files. Line up the `←` labels in one column.

Example of the expected shape (counts and items must come from step 2, not from this example):

````markdown
```text
NURS798/
├── 01 Abstract/              ← one folder per section of the paper
│   └── Abstract.md
├── 02 Introduction/
│   └── Introduction.md
│   …
├── 07 Conclusion/
│   └── Conclusion.md
├── Literature Notes/         ← Joe's reading notes on each study (empty for now)
├── Zotero/                   ← reference manager files
│   └── Sources/              ← 1 reference note (citation + abstract)
├── Templates/                ← blank formats for new notes
├── Pandoc/                   ← converts the paper to Word
├── Exports/                  ← finished Word/PDF copies (empty for now)
├── copilot/
│   ├── copilot-conversations/ ← record of every AI chat (3 saved)
│   └── skills/               ← AI formatting instructions (not the paper)
├── AGENTS.md                 ← rules for how AI may be used
└── README.md                 ← this page: map of the project
```
````

Code blocks cannot hold clickable links, so the clickable links stay in the lists below the tree.

### 6. Put the README together

Use this order. Keep Joe's title and other text, and replace only the parts this skill owns:

1. `# <Joe's title>` (unchanged)
2. One plain sentence saying what this is: the working files for Joe's NURS 798 integrative review, kept in Obsidian (a note-taking app).
3. `## Map of the project`: the tree from step 5, then the line `_Last updated: YYYY-MM-DD_` with today's date.
4. `## Table of contents`: numbered links to each paper section in the form `[Abstract](01%20Abstract/Abstract.md)`, one for every numbered folder that exists.
5. `## Miscellaneous`: keep Joe's entries (step 1). Add an entry for any new top-level item using the label style above, and remove entries whose item no longer exists.

**Links must work on GitHub as well as in Obsidian:**

- Use standard Markdown links only: `[Name](path)`. **Never use wikilinks** (`[[...]]`), because GitHub shows them as plain text. If the README already has any, convert them.
- Write the path from the vault root, include the `.md` extension for notes, and encode spaces as `%20`: `[Literature Note](Templates/Zotero/Literature%20Note.md)`.
- For folders, end the path with `/`: `[Literature Notes](Literature%20Notes/)`. These open on GitHub but not inside Obsidian, which is expected.

If the README has other sections Joe wrote, keep them unchanged, after Miscellaneous.

### 7. Check before finishing

- Every file and folder named in the tree exists. Every count matches step 2.
- Every link in the Table of contents and Miscellaneous points to something that exists, and none is a `[[wikilink]]`.
- No hidden or ignored items appear, and no paper content was quoted or summarized.
- Only `README.md` changed (`git status --short` should show nothing new besides `README.md` and any chat log Copilot saves itself).

Then tell Joe in 2–4 lines what changed, for example "added Exports/, Sources count 1 → 4, removed a broken link". List anything odd you noticed but did not fix, such as an empty paper folder or a file in the wrong place.
