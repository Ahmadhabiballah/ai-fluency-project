# AI-usage disclosure

This file is the running record of how you used AI tools in this project: what you
delegated to them, and where your own judgement stepped in. Add **one line at the end
of every exercise session**, commit it, and keep the file to the end of the course.

Each line says three things:

1. the week;
2. what you used an AI tool for (which tool and model, and what it did);
3. how you checked the result, and what you kept, changed or rejected.

If you used no AI tool in a session, say so in the line.

The format, with an example (copy the shape, not the words):

```text
- WNN · <tool and model> · Used for: <what it did> · Checked by: <how you checked it; what you changed or rejected>
- W02 · none · Used for: nothing; I made the changes myself · Checked by: reading the files on GitHub after the merge
```

## My log

- W02 · Claude (Opus 5.5) · Used for: explaining the lecture slides and course website, guiding the setup (WSL, Git, uv, VS Code, GitHub), suggesting project ideas, and drafting my proposal text · Checked by: running each command myself and checking the output; comparing the project ideas and choosing the inventory one; reading the proposal draft and keeping only what I understand 

- W03 · GitHub Copilot CLI (Copilot Fusion, auto-picked GPT-5.6 Luna) and Claude (Opus 5.5) as a tutor · Used for: Copilot explained cooling.py, checked team/ with the team-check skill, and wrote the commit for that skill; Claude guided me step by step · Checked by: running cooling.py myself and comparing to the table; reading every command before approving; checking the commit with git show --stat HEAD; I published the branch myself

W09 · GitHub Copilot CLI (GPT-5.6 Luna) and Claude (Opus 5.6) as a tutor · Used for: Claude helped me set the success number, design the tables and data problems, and write the prompt; Copilot wrote scripts/build_db.py and its commit · Checked by: running my own read-only queries on the database; I found that the two customers named Maryam had different last names although Copilot reported all checks passed, and had it fixed; I rejected its request to run outside the sandbox; Claude also reviewed the script and explained it to me

- W09 · GitHub Copilot CLI (GPT-5.6 Luna) and Claude (Opus 5.6) as a tutor · Used for: Claude suggested three harder data problems (two date formats, some prices in agorot, trailing spaces in some cities) and the product cost values, and wrote the prompts and check scripts; Copilot changed scripts/build_db.py · Checked by: reviewing the diff and running the checks myself; the 2024 sales (5256.80) matched my own Excel check, and the total profit was 4356.43