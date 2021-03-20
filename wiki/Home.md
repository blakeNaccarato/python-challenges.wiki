# python-challenges

This repo will allow us to solve Python challenges collaboratively. We will catch up in the occasional remote meeting, usually on Saturdays @ 10AM PST. The next meeting will be on **Saturday, May 01 @ 10AM PST**. Closer to the meeting time, check back here for [links to remote collaboration]. In the meantime, you can start to progress through the [first-time setup] section below if you like. Use the new [Discussions] feature in the banner of [this repo on GitHub] if you have any questions, troubles, or if you just want to share your progress on challenges!

[links to remote collaboration]: #links-for-the-meeting
[first-time setup]: #first-time-setup
[Discussions]: https://github.com/blakeNaccarato/python-challenges/discussions
[this repo on GitHub]: https://github.com/blakeNaccarato/python-challenges

- [Links for the next meeting](#links-for-the-next-meeting)
- [Anatomy of this repo](#anatomy-of-this-repo)
- [Challenge sources to be implemented in the future](#challenge-sources-to-be-implemented-in-the-future)

## Links for the next meeting

*Check back later for links*.

## Anatomy of this repo

If you've already done the [first-time setup], then you're ready to explore the repo. We will discuss the anatomy of the repo in more detail in our meeting. By the way, "repo" is short for "repository". For now, here is a brief overview of the anatomy of this repo:

- `.lint_config` – Configuration files for our "linters". Linters make sure we're writing clean code.
- `.template` – Blank template challenges, code tests (to check if you did it correctly), and shared code goes here.
- `.vscode` – The settings in here will automatically apply when viewing in VSCode. Also has extension recommendations.
- `user` – Find the subfolder with your name on it and you can start solving challenges.
- `.gitignore` – Lists patterns/files/folders that we don't want to push to GitHub, for example the `.venv` folder.
- `copy_challenges.py` – This script creates `user` subfolders and propagates new challenges, tests, and shared code.
- `LICENSE` – Every repo needs a `LICENSE` file. It tells others the conditions for using your code. MIT is a good one.
- `README.md` – GitHub automatically renders this file if it exists. You're reading it now.
- `requirements.txt` – In a `.venv`, run `pip install -r requirements.txt` to prepare a Python environment.
- `setup.ps1` – PowerShell script that creates a `.venv` and sets it up.

## Challenge sources to be implemented in the future

Here are some sources to free, open-source coding challenges. Once you are familiar with solving the existing Python challenges, and you get accustomed to Git and GitHub functionality, try to implement some interesting challenges from the following links! You will be adding challenges to the `user\.template` folder, and optionally updating `copy_challenges.py` to copy the new type of challenge to other user folders. You can make these changes through a standard `git push` directly to branch `main`, or you can try doing so through "Pull Requests".

- <https://github.com/hurricanemark/DailyCodingChallenge>
- <https://github.com/ledwindra/codewars>
- <https://github.com/donnemartin/interactive-coding-challenges>
- <https://github.com/nyghtowl/Interview_Problems>
- <https://github.com/pybites/challenges>
- <https://github.com/freeCodeCamp/python-coding-challenges>
