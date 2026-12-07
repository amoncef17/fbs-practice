# FBS technical stream: lab folder for Session 1

This folder holds everything for the Session 1 lab on 8 December. It is kept in your own GitHub repository. To start, open ChatGPT, click the **three dots** in the narrow bar on the far left, then **Codex**; click the box above the message field, choose **Cloud** and select your environment in the list that opens (the facilitator gives you its name). Before you type, check the two controls below the message field: the approval control must not show **Full access**, and the model and effort should read **GPT-6.2 Sol Medium** (or the model the facilitator names). In every new task after the first one (Hands-on 1), first ask Codex: "Update this task's copy to the latest version of the main branch on GitHub, read AGENTS.md again and follow it for the rest of this task." A new task can start from an older copy of your repository, without work you saved in an earlier task and without the instructions in AGENTS.md that save your work.

| Item | What it is |
|---|---|
| `AGENTS.md` | Instructions that Codex reads when it works in this folder. They guide Codex and do not enforce permissions. |
| `data/` | The lab data: `customers.csv` and `savings_accounts.csv`. Do not change these files. |
| `data_dictionary.csv` | What each column means, and its units. |
| `lab_sheets/` | The Session 1 lab sheet and the assessment checklist. |
| `fallback/` | A tested script. Use it only when a facilitator asks you to. |
| `work/` | Codex saves your scripts here. |
| `outputs/` | Codex saves your tables and charts here. |
| `requirements.txt` | The Python packages and versions the lab was tested with. |

## Dates in the data

Both tables describe the position at 31 December 2024. The data contain deliberate problems for you to find.

## Seeing your results

Codex's reply in the chat is a summary. Open the saved files themselves:

- **On GitHub.** Codex saves your work to the main branch at the end of each request that changes files, and lists the files it saved. Open the file in your repository on GitHub. GitHub shows a CSV as a table and a PNG chart as a picture.
- **In the chat.** For a quick look at a table, ask Codex to print the saved CSV in full.
- **As an HTML page.** To see a chart and its findings together beside the chat, ask Codex to put them on one HTML page and publish it as a private page that only you can see. Do not click **Share**.

A file name in Codex's reply is meant to open the file beside the chat, but in Codex Cloud in the browser this does not yet work reliably: it is an open problem reported to OpenAI (openai/codex issue #64075, November 2026). Until it is fixed, use GitHub.

## Keeping your work

Codex Cloud works on a copy of this folder. AGENTS.md tells Codex to save your changes to the main branch of your GitHub repository at the end of every request that changes files, and to list the files it saved. At the end of the lab, open your repository on GitHub and check that your scripts are on the main branch. If a file is missing, ask Codex: "Commit all my changes to the main branch of my connected GitHub repo and list the files in the commit." Work that is not on GitHub may be gone by the next session.

## If Codex is not available

Call a facilitator. They will show the prepared results on the screen.
