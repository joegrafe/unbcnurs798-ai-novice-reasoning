---
epoch: 1797717369174
mode: agent
backendId: claude
sessionId: "f30a6753-2542-4765-8730-9e04f1ad671a"
topic: "MMAT critical appraisal template table"
model: '{"baseModelId":"default","effort":"medium"}'
tags:
  - copilot-conversation
usage: '{"usedTokens":110299,"contextWindow":1000000,"inputTokens":2,"outputTokens":3,"cacheReadTokens":106833,"cacheWriteTokens":3461,"updatedAt":1797718353560}'
---

**user**: Make this table in this note for me to use as a template to import in future critical appraisals

<!-- copilot-image:7f48d3a1b89301cfcc8181ae71fecccd357e65cc94d95dd6fa041970ea8a3a72 -->
![[copilot-image-7f48d3a1b89301cfcc8181ae71fecccd357e65cc94d95dd6fa041970ea8a3a72.png]]
<!-- /copilot-image -->
<!-- copilot-message {"notes":["Templates/Critical Appraisal/MMAT.md"]} -->
[Timestamp: 2026/12/19 13:56:09]

**ai**: I've made the blank MMAT 2018 Part I table in [[MMAT]]. It has the same columns as your screenshot (Category, Criteria, Yes, No, Can't tell, Comments), all 5 categories and the S1–S2 screening questions. The wording is copied exactly from the tool.

A few things work differently in Markdown:

- **Merged cells:** Markdown tables can't merge cells. The category name appears only in the first row of each group, and the other rows in that group leave it blank.
- **Red caution line:** the note that further appraisal may not be feasible is now an italic row under S2. Markdown has no red text.
- **Filling it in:** type an `X` (or ✓) in the Yes, No or Can't tell cell.

To use it, insert the template into each study's appraisal note. If the Templates folder is already set in Obsidian's core Templates or Templater settings, it will appear in the insert list.

This is a blank form for you to fill in. The ratings and comments for each study will be yours, as your project's AI rules require.
<!-- copilot-message {"tools":["Read (read): Templates/Critical Appraisal/MMAT.md","Write (edit): Templates/Critical Appraisal/MMAT.md"]} -->
[Timestamp: 2026/12/19 13:56:09]

**user**: Now make a separate template file for each of the study designs with only the screening questions and the questions for those study designs
[Timestamp: 2026/12/19 13:57:48]

**ai**: I made 5 new template files in `Templates/Critical Appraisal/`, one for each study design:

- [[MMAT - 1 Qualitative]]
- [[MMAT - 2 Quantitative RCT]]
- [[MMAT - 3 Quantitative non-randomized]]
- [[MMAT - 4 Quantitative descriptive]]
- [[MMAT - 5 Mixed methods]]

Each one has the S1–S2 screening questions, the italic caution row, and the 5 criteria for that design only. The columns, wording and layout are the same as the full table. I left the full [[MMAT]] template as it is.

The numbers in the file names keep them in MMAT order when you pick one from the insert-template list. If the README lists the Templates folder, it will need updating to show the new files. Just ask if you want that done.
<!-- copilot-message {"tools":["Write (edit): Templates/Critical Appraisal/MMAT - 1 Qualitative.md","Write (edit): Templates/Critical Appraisal/MMAT - 2 Quantitative RCT.md","Write (edit): Templates/Critical Appraisal/MMAT - 3 Quantitative non-randomized.md","Write (edit): Templates/Critical Appraisal/MMAT - 4 Quantitative descriptive.md","Write (edit): Templates/Critical Appraisal/MMAT - 5 Mixed methods.md"]} -->
[Timestamp: 2026/12/19 13:57:48]

**user**: now add a citation at the bottom of each table to Hong2018MixedMethodsAppraisala
[Timestamp: 2026/12/19 14:09:13]

**ai**: I added this line under the table in all six templates: the full [[MMAT]] and the five study-design files.

```
*Source:* [@Hong2018MixedMethodsAppraisala]
```

This uses the Pandoc citekey format, so it becomes a full APA citation when you export. In Obsidian it shows as plain text unless you have a citation plugin. I left a blank line between the table and the citation so Markdown doesn't treat it as another table row.
<!-- copilot-message {"tools":["Grep (read)","Edit (edit): Templates/Critical Appraisal/MMAT.md","Edit (edit): Templates/Critical Appraisal/MMAT - 1 Qualitative.md","Edit (edit): Templates/Critical Appraisal/MMAT - 2 Quantitative RCT.md","Edit (edit): Templates/Critical Appraisal/MMAT - 3 Quantitative non-randomized.md","Edit (edit): Templates/Critical Appraisal/MMAT - 4 Quantitative descriptive.md","Edit (edit): Templates/Critical Appraisal/MMAT - 5 Mixed methods.md","Read (read): Templates/Critical Appraisal/MMAT.md"]} -->
[Timestamp: 2026/12/19 14:09:13]

**user**: change to this format "Note. Adapted from "Sleep Patterns in College Students," by J. K. Lee and M. Patel, 2023, Journal of Health Studies, 14(2), p. 88" for page 2
[Timestamp: 2026/12/19 14:11:54]

**ai**: The citation under the table in all six templates now reads:

> *Note.* Adapted from *Mixed Methods Appraisal Tool (MMAT), Version 2018* (p. 2), by Q. N. Hong, P. Pluye, S. Fàbregues, G. Bartlett, F. Boardman, M. Cargo, P. Dagenais, M.-P. Gagnon, F. Griffiths, B. Nicolau, A. O'Cathain, M.-C. Rousseau, and I. Vedel, 2018, Canadian Intellectual Property Office, Industry Canada.

I took the details from the `Hong2018MixedMethodsAppraisala` entry in your Zotero export.

It differs from your example in two ways, because your example is a journal article and this source is a standalone document (a copyright registration):

- **Title in italics, not quotation marks.** APA puts article titles in quotes and standalone works in italics.
- **Page number after the title.** For standalone works APA puts "(p. 2)" there. For journal articles it goes after the volume and issue. The publisher takes the journal's place.

**Reference list:** the citekey is gone, so Pandoc will no longer add the MMAT to your references from these templates. Wherever you use the tool you'll need to cite `[@Hong2018MixedMethodsAppraisala]` in your own text so it still makes the reference list.
<!-- copilot-message {"tools":["Grep (read)","Grep (read): Pandoc/NURS798 - NP Project.json","Bash (execute)","Edit (edit): Templates/Critical Appraisal/MMAT.md","Edit (edit): Templates/Critical Appraisal/MMAT - 1 Qualitative.md","Edit (edit): Templates/Critical Appraisal/MMAT - 2 Quantitative RCT.md","Edit (edit): Templates/Critical Appraisal/MMAT - 3 Quantitative non-randomized.md","Edit (edit): Templates/Critical Appraisal/MMAT - 4 Quantitative descriptive.md","Edit (edit): Templates/Critical Appraisal/MMAT - 5 Mixed methods.md"]} -->
[Timestamp: 2026/12/19 14:11:54]