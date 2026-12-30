# Git and Worktree Workflow

**Status:** Project working procedure  
**Scope:** All development and documentation branches in this repository  
**Canonical reference:** This file  
**Owner authority:** The project owner has final authority over repository changes and GitHub operations.

This procedure is intended to keep local worktrees and GitHub branches synchronized without losing uncommitted work or allowing one module's work to interfere with another.

## 1. Repository model

- GitHub is the authoritative shared repository.
- The local clone contains the shared Git object database and branch references.
- Each Git worktree has its own working directory and checked-out branch.
- Worktrees created from the same local repository share Git history, objects, and refs. They are not separate clones.
- A branch can be checked out in only one worktree at a time in the same linked-worktree repository.
- A GitHub branch is not itself a worktree. Worktrees are local working directories.

Use the dedicated module or task worktree for all commands and edits related to that branch. Before running a Git command, confirm the current directory, branch, and worktree.

## 2. Start-of-task checks

From the intended worktree:

```bash
pwd
git rev-parse --show-toplevel
git branch --show-current
git status --short --branch
git worktree list
```

Confirm that:
1. The path is the intended worktree.
2. The checked-out branch is the authorized task branch.
3. Existing modified, staged, and untracked files are understood and preserved.
4. The worktree is not being used for an unrelated task.

Do not switch branches or move work between worktrees merely for convenience. Do not assume that a clean status in one worktree means all worktrees are clean.

## 3. Receive updates from GitHub

### 3.1 Fetch first

```bash
git fetch origin
```

Fetch updates remote-tracking references (such as `origin/implementation/accounts`) and downloads needed Git objects. It does not merge those updates into the checked-out branch or rewrite working files.

### 3.2 Inspect before integrating

```bash
git status --short --branch
git branch -vv
git log --oneline HEAD..origin/<branch>
git log --oneline origin/<branch>..HEAD
git rev-list --left-right --count HEAD...origin/<branch>
```

Replace `<branch>` with the exact intended branch name. The last command reports local-only commits first and remote-only commits second.

Interpret the result before proceeding:
- No difference: local branch and remote branch point to the same history.
- Remote-only commits: the local branch is behind.
- Local-only commits: the local branch has commits not on GitHub.
- Both sides have commits: the histories have diverged; stop and inspect rather than guessing.

### 3.3 Integrate only when safe

For a branch that is behind, has no local-only commits, and whose worktree changes are understood and safely preserved:

```bash
git pull --ff-only origin <branch>
```

The `--ff-only` option prevents Git from creating an unexpected merge commit. If it refuses, stop and investigate. Do not replace it with an ordinary pull, merge, rebase, reset, or force operation without an explicit plan and authorization.

A pull affects only the current local branch/worktree. It does not update every local branch or every worktree.

## 4. Record local work

Review all changes before staging:

```bash
git status --short
git diff
git diff --check
```

Inspect new untracked files directly; ordinary `git diff` does not show their contents. Stage only the intended paths:

```bash
git add <specific-file-or-directory>
git diff --cached
git diff --cached --check
```

After reviewing the staged content, create a commit only when the project owner has explicitly authorized that commit:

```bash
git commit -m "<clear, scoped message>"
```

Avoid `git add .` when unrelated, generated, secret, or unreviewed files may be present.

## 5. Send commits to GitHub

Before pushing, verify the exact worktree, branch, commit, and remote:

```bash
git status --short --branch
git branch --show-current
git log -1 --oneline
git remote -v
```

Only after explicit owner authorization to push:

```bash
git push origin <branch>
```

Push the intended task branch explicitly. Do not push to `main` unless the owner has specifically authorized that exact operation. If the push is rejected because the remote has advanced, fetch and compare; do not force-push or rewrite shared history to bypass the rejection.

## 6. Create and inspect worktrees

List current worktrees:

```bash
git worktree list
```

Create a worktree for a remote branch that does not yet exist locally:

```bash
git fetch origin
git worktree add <path> -b <branch> origin/<branch>
```

Create a worktree for a branch that already exists locally:

```bash
git worktree add <path> <branch>
```

The branch must not already be checked out in another worktree. If it is, use that existing worktree rather than creating a second checkout of the same branch.

Do not run `git worktree remove`, `git worktree prune`, or delete a worktree directory until its status and any uncommitted or untracked work have been inspected and the owner has authorized removal.

## 7. Safety and authorization rules

- Reading, inspecting, comparing, and fetching are distinct from changing a working tree or publishing commits.
- Never discard or overwrite modified, staged, or untracked work without explicit owner authorization.
- Never use `git reset --hard`, `git clean -fd`, force-push, branch deletion, or worktree removal as a routine synchronization step.
- Do not assume technical access to GitHub grants permission to commit, push, open or submit a pull request, merge, change `main`, or alter repository settings.
- Obtain explicit owner approval for every commit, push, pull request creation/submission, merge, destructive operation, or change to `main`. Approval for one operation does not authorize later operations.
- A successful push does not mean the branch is approved for merging. Review and owner approval are required before merging into `main`.
- If branches have diverged, conflicts occur, the upstream is missing, or the state is ambiguous, stop and report the evidence and options. Do not improvise a history rewrite.

## 8. End-of-task report

Report:
1. Repository path and worktree.
2. Branch name and upstream.
3. Files changed, including untracked files.
4. Checks and tests actually run, with their results.
5. Commit SHA, if a commit was explicitly authorized and created.
6. Push result, if a push was explicitly authorized and performed.
7. Remaining local/remote differences and unresolved issues.
8. Any owner decision or authorization still required.

Never claim a change was committed, pushed, tested, or merged unless that operation actually succeeded and was verified.
