# Project Collaboration Report — Team 10

## 1. Merge Conflict & Resolution (Part 5)
During Part 5, both Nahin and Arini modified line 1 of `schedule.md` on separate branches (`conflict/nahin-schedule` and `conflict/arini-schedule`).

### How the merge conflict looked in VS Code:
```text
<<<<<<< HEAD
Team Meeting Time: Sunday at 4:00 PM (Campus)
=======
Team Meeting Time: Saturday at 8:00 PM (Online)
>>>>>>> origin/main
```
### How we resolved it:
First, conflict/nahin-schedule was reviewed and merged into main.

Next, on the second branch, we fetched and merged origin/main into our working branch (git fetch origin and git merge origin/main), which triggered the conflict in schedule.md.

We opened schedule.md in VS Code, removed the Git conflict markers (<<<<<<<, =======, >>>>>>>), and combined both meeting times into a single agreed line Team Meeting Time: Saturday 8:00 PM (Online) & Sunday 4:00 PM (Campus)

Finally, we staged the resolved file (git add schedule.md), committed the merge, pushed the branch, and merged it into main via an approved Pull Request.

All required screenshots for both team members (Viewing commit diff, Reverting a deliberate bug via PR, Stashing & restoring changes, Amending an unpushed commit, GitHub Blame view, and GitHub Insights Network graph) are organized in the Google Drive folder below:

Google Drive Link: https://drive.google.com/drive/folders/1TsD6lm9nUbhsiGGWfomX-UNJGFLGi7Bx?usp=sharing
