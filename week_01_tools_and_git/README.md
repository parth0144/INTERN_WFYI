# Week 1: Terminal and Git

## What is in this folder
- `cheatsheet.md` ten commands I actually used
- `conflict-notes.md` how I created and resolved a merge conflict
- `largest-files.txt` output of the largest-files task

## Setup
- Requires Git (check with `git --version`) and a Mac or Linux terminal
- Practice repo: a separate throwaway repo, `git_practice`, kept beside this
  one on my Desktop and never pushed

## How to verify
- Largest files task: `cat largest-files.txt` shows the files, biggest first
- Command used (run from the repo root):
  `find ../git_practice -type f -not -path '*/.git/*' -exec du -h {} + | sort -rh | head -n 5`
- In `git_practice`, `git log --oneline --graph --all` shows the rebased
  commits and the merge commit from the conflict

## What I practised
- Three commits on a branch, then reordered or squashed them with `git rebase -i main`
- A deliberate merge conflict in `greet.txt` and how I resolved it
- A pull request with Problem, Change, Test evidence and Limitation

## Known limitation
- The practice repo is local only, so only its output and my notes are here.
- The practice folder had only 4 files, so `largest-files.txt` lists 4, not 5.