# Session 1 lab: Codex, planning and a data-quality report

Files: `data/customers.csv`, `data/savings_accounts.csv`, `data_dictionary.csv`.

Plan and check in pairs. Each person runs Codex and saves in their own repository.

Each step gives the goal, the file names to use and what to check. Write the requests in your own words. Starter prompts are at the end if you want them.

If Codex stops working or says it cannot save a file, call a facilitator at once.

Write these down when the facilitator gives them:

- My repository on GitHub: ______________________
- My environment in ChatGPT: ______________________

Your repository is where GitHub keeps your lab files and their history. Your environment is the setup that connects Codex Cloud to it.

## Before you prompt

Today Codex will check two tables, customers and their savings accounts, and produce a data-quality report (are the data complete and correct?) and one chart. With your partner, write down:
- what a good data-quality report should contain
- how you will check that it is right

## Hands-on 1: copy the lab files and read AGENTS.md

Your repository is empty at first. In this step Codex copies the lab files into it.

1. In ChatGPT in your browser, click the **three dots** in the narrow bar on the far left, then **Codex**. Click the box above the message field, choose **Cloud**, then your environment. The facilitator gives you its name. Before you type, check the two controls below the message field: the approval control must not show **Full access**, and the model and effort should read **GPT-6.2 Sol Medium**, or the model the facilitator names (the slides show both, after frame 11).
2. Ask Codex exactly this:
   > Copy all files and folders from github.com/Mhod-gad/fbs-lab, except .git, into the top level of this repository, not into a subfolder. Then commit them to the main branch of my connected GitHub repo and list the top-level files.

   If Codex asks for approval to copy from github.com/Mhod-gad/fbs-lab or to commit to your repository, approve it. Ask a facilitator about any other request.
3. Open your repository on GitHub in another tab (the facilitator gives you the address). Check that `AGENTS.md`, `data/` and `lab_sheets/` are there and not inside another folder. You read `AGENTS.md`, `data_dictionary.csv` and the checklist there.
4. Ask Codex to read `AGENTS.md` and tell you, in three bullet points, how it will work in this repository.
5. Compare one of the three bullets with `AGENTS.md` in the GitHub tab.

## Hands-on 2: request and amend a plan

Stay in the same task.

1. Choose one row of `data_dictionary.csv` and note its table and column. Ask for a plan only, for a two-sentence description of that column that uses only `data_dictionary.csv`. Ask what Codex would read and how you can check its answer. Tell it not to change any files and to wait for your reply.
2. Read the plan with your partner.
3. Send one amendment of your own. Make it specific, and ask Codex to update the plan only.
4. Stop there. Do not ask Codex to run the plan. Check in **Changes** that no file changed (the button at the top right of the chat opens it).

## Lab block 1: plan, review, amend, run

Goal: a data-quality report on the two tables, produced by a script that can be rerun.

Start a new task in your environment and stay in it for the whole lab. Before you type, check the two controls below the message field: not **Full access**, and **GPT-6.2 Sol Medium**. A new task holds only files saved to GitHub, and it can start from an older copy of them, without the instructions in AGENTS.md that save your work. So first ask Codex to update the task's copy to the latest version of the main branch on GitHub and to read AGENTS.md again (starter prompt at the end), and check that `AGENTS.md`, `data/` and `lab_sheets/` are in the list it gives.

1. **Ask for a plan only.** Name the two data files and `data_dictionary.csv`. Ask for the checks Codex would make, anything unclear and the assumptions it would make, the files it would create and how you can check its results. Tell it not to change any files and to wait for your reply. When it replies, check in **Changes** that no file changed.
2. **Review the plan** with your partner. Does it:
   - say what one row means in each file?
   - check duplicates, missing values, impossible values and units?
   - check whether every savings `customer_id` appears in `customers.csv`?
   - save a script in `work/` that can be rerun?
3. **Send at least one amendment** of your own. State the exact change. Ask for counts, tell Codex not to delete any rows, and ask it to update the plan only.
4. **Ask Codex to run the amended plan.** Use these names:
   - script: `work/session_01_quality.py`
   - report: `outputs/session_01/data_quality_report.csv`
5. **Open the report.** When Codex finishes, it saves your work to the main branch and lists the files it saved. Check that no file in `data/` is in that list (if one is, ask a facilitator). Then open `outputs/session_01/data_quality_report.csv` in your repository on GitHub; GitHub shows it as a table. If it is not there, ask Codex to save your work (starter prompt at the end). For a quick look, you can instead ask Codex to print the saved CSV in full. Do not rely on the summary in the chat.

## Lab block 2: one chart and a check of your report

Goal: one chart that shows a data-quality problem you found, and a report you have checked yourself.

Stay in the same task as Lab block 1.

1. **Ask for one chart.** Use these names and requirements:
   - script: `work/session_01_chart.py`
   - chart: a PNG file saved in `outputs/session_01/`
   - a two-sentence explanation of what the chart shows

   Check that no file in `data/` is in the list of files Codex saved, then open the PNG on GitHub and check that it shows what the explanation says. If you also want the chart and the explanation together beside the chat, ask Codex to put them on an HTML page and publish it as a private page that only you can see (starter prompt at the end). Do not click **Share**.
2. **Check your report yourselves**, without Codex, with items 1–6 of `lab_sheets/assessment_checklist.md`. Mark each item met, not met or not relevant, with one line of evidence.
3. **Near the end of the block** the facilitator shows the expected counts. Compare them with your own report.
4. **A flawed report.** The facilitator then goes through the report below, which a colleague wrote, using checklist items 1–6. Say any problem you spot.

   > customers.csv has 12,000 rows and no data problems. The average customer age is 47.3 years. savings_accounts.csv contains 12,236 accounts. 15 accounts pay less than 0.1% interest, so some customers get very poor rates.

   The counts and the problems in this report are in the Session 1 slides, which are shared after the session.

## Lab block 3: rerun and save

Stay in the same task.

1. **Rerun.** Ask Codex to rerun every script in `work/` whose name starts with `session_01_`, each in a fresh Python process, in the order they were made. Ask it to compare the new outputs with the ones saved before the rerun and to tell you whether anything changed.
2. **Check which files changed.** If the rerun changed any file, Codex saves it and lists the files it saved. Nothing in `data/` should be in that list.
3. **Confirm your work is saved.** Open your repository on GitHub and check that `work/session_01_quality.py` and `work/session_01_chart.py` are on the main branch. If one is missing, ask Codex:
   > Commit all my changes to the main branch of my connected GitHub repo and list the files in the commit.

   If Codex saves to another branch or opens a pull request, ask a facilitator. Work that is not on GitHub may be gone by the next session.

## Starter prompts, if you want them

These are tested. You may use them as they are or change them.

**Hands-on 1**
> Read AGENTS.md and tell me, in three bullet points, how you will work in this repository.

**Hands-on 2** (replace `region` and `customers` with the column and table you chose)
> I want a two-sentence description of the column region in the customers table, using only data_dictionary.csv. Give me a plan only: what you would read and how I can check your answer. Do not change any files. Wait for my reply.

**Lab block 1, first request in the new task**
> Update this task's copy to the latest version of the main branch on GitHub, read AGENTS.md again and follow it for the rest of this task. Then list the top-level files and folders.

**Lab block 1, plan only**
> I want a data-quality report on data/customers.csv and data/savings_accounts.csv, using data_dictionary.csv. Give me a plan only: the checks you would make, anything unclear and the assumptions you would make, the files you would create, and how I can check your results. Do not change any files. Wait for my reply.

**Lab block 1, an example amendment**
> Also count the savings accounts whose customer_id is not in customers.csv. Report counts only; do not delete any rows. Update the plan only and wait for my reply.

**Lab block 1, run**
> Run the plan with my changes. Save the script as work/session_01_quality.py and the report as outputs/session_01/data_quality_report.csv.

**Lab block 2, chart**
> Make one chart that shows a data-quality problem you found. Save the script as work/session_01_chart.py and the chart as a PNG in outputs/session_01/, and tell me its file name. Explain the chart in two sentences.

**Lab blocks 1–3, if a file you made is not on GitHub**
> Commit all my changes to the main branch of my connected GitHub repo and list the files in the commit.

**Lab block 2, an HTML page beside the chat** (tested with other data)
> Put the chart and your two-sentence explanation on one HTML page, outputs/session_01/chart_page.html, and publish it as a private page that only I can see, linked so I can open it beside this chat.

**Lab block 3, rerun**
> Rerun every script in work/ whose name starts with session_01_, each in a fresh Python process, in the order they were made. Keep each saved output until you have compared the new one with it, and remove any temporary copy afterwards. Tell me whether anything changed.

## If you are stuck

Try these first:
- Ask Codex to explain the error in plain English and to suggest one fix.
- Restate the limit it broke, for example "Do not change anything in data/."
- Ask for the row counts before and after each step.

Ask a facilitator after 10 minutes. They may ask you to type:
> Run python fallback/session_01.py and show me the results.

The results are saved in `outputs/fallback_session_01/`. Use them for the check in Lab block 2, and tell the facilitator which of your own scripts are still to be made.
