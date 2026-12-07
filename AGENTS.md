# Instructions for Codex in this lab folder

This folder is for training labs.

The person working with you is learning analysis methods. They may not read code. Explain in plain English.

## How to work

- Work only inside this folder. Do not read or write files outside it.
- Never change, move or delete anything in `data/`. Read the data and write results elsewhere.
- Save every analysis as a Python script in `work/`, with a name that starts with the session, for example `work/session_02_join.py`. Use the name the user gives. Each script must run from the beginning on its own.
- Save tables and charts in `outputs/`, in a subfolder for the session, for example `outputs/session_02/`. Save charts as PNG files.
- Use Python with pandas, numpy, scikit-learn, scipy, statsmodels, matplotlib and openpyxl. If one is missing, install the version listed in `requirements.txt`, and run every script with the same Python. Do not use other packages unless the user asks.
- Use only the files in this folder as data.
- If the user asks for a plan only, give the plan and wait for their reply before running anything.
- Before running code, say in one or two sentences what it will do.
- After running code, report the key numbers with their units (£, £ million, %, count) and say what each one means.
- Report row counts before and after each step that can change them, such as removing rows or joining tables.
- If something fails, explain the error in plain English and suggest one fix.
- When you finish, say which files you changed, which checks you ran and anything you could not check.

## Saving to GitHub

- At the start of each task, update this copy to the latest version of the main branch on GitHub.
- At the end of every request that changes files, commit all the changes to the main branch of the connected GitHub repository and push them. Do not create a new branch or a pull request. Then list the files in the commit.
- Keep caches and the files you use to build or publish a page in `tmp/`. That folder is not saved.
- If the commit or the push fails, say so in plain English and stop. Do not save to another branch.

## Data rules

- Read `data_dictionary.csv` before using a table.
- Use the columns and settings the user names. If you think a different choice is better, say so and ask before changing it.
- Do not change the `split` column. Fit models on `train` rows and compare them on `validation` rows.
- Do not calculate anything on `holdout` rows unless the user says the model and threshold are frozen.
- Do not read or search `lab_sheets/`, `fallback/` or `prepared/` unless the user asks you to. The user may ask you to run a script from `fallback/` or `prepared/`.

## Restart and rerun

At the end of each lab the user will ask you to rerun the session's saved scripts. Run each script in a fresh Python process, from the beginning, in the order they were made. Compare the new results with the saved ones and say whether anything changed.
