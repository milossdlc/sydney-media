# Sydney Jacobson media: notes for agents

## Start: read it first (Milos, 10.12.2026)

Start is the pinned panel at the top of Milos's TODO tabla. It holds the rules that always apply,
the boundary of what Claude does without asking, the map of where things live and the groups
with their fronts. A Claude chat knows where Start is from Milos's saved preferences and reads it
first. The link is not written here on purpose.
If this file and Start differ, Start wins.

- Group: #sydney (everything on Milos's KDP account). A message that starts with the group tag alone (or with "stanje") asks for the
  status only: answer from Start, start no work.
- The state of a front lives in its stanje.md and changes in the same commit as the work.
- Milos's own actions go onto the TODO tabla as a card that works without the chat.
- Nothing below 9 from an independent judge goes out. Secrets never go into the repo, a chat or a card.

## Repo access for scheduled tasks (Milos, 15.12.2026)

- A scheduled task run cannot add a repository (add_repo does not work there). It sees only the
  repositories selected in the task's settings (claude.ai/code/routines, Edit, Repository row).
- A chat that creates a scheduled task first adds every repository the task uses to its own
  session, then creates the task. When an existing task needs a new repository, Claude tells
  Milos to tick it in that task's Repository row; never change only the task's prompt.
- Every scheduled task checks its repositories first (gh api repos/milossdlc/<repo>). If one is
  missing, it sends Milos a phone notification naming the repository and stops. No silent failures.
- Do not give every task every repository: each one is cloned at the start of every run.
