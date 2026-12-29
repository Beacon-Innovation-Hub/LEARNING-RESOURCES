# Git and professional workflow

[Simple English lesson index](clarity.md)

## Git and professional workflow

Git records changes to files so developers can review work, collaborate and return to earlier versions.

### Reviewable Git workflow

Follow one change from the files to review.

**Collaboration**

**Working tree** (Edit files) → **Staging** (git add) → **Commit** (git commit) → **Remote branch** (git push) → **Pull request** (Review and merge)

A pull request is a review step before merging.

### Where is my change?

Switch the Git stage to track a changed index.html.

**Edited**

| Location | State |
|---|---|
| Working tree | index.html changed |
| Staged | Nothing |
| Commit | Previous version |

The changed file is not ready for commit yet.

**Staged**

| Location | State |
|---|---|
| Working tree | index.html changed |
| Staged | index.html selected |
| Commit | Previous version |

The intended change has been selected.

**Committed**

| Location | State |
|---|---|
| Working tree | No uncommitted change |
| Staged | Nothing pending |
| Commit | Add course card |

The staged snapshot is now recorded with a message.

### Your local Git workflow

The working tree holds your files. The staging area holds selected changes for the next commit. A commit records a snapshot with a message. Use git status to see changes, git diff to inspect them, and git add to stage intended files.

Create small commits with useful messages. Avoid secrets, private learner data, generated files and unrelated large files. Use .gitignore where appropriate.

### Collaborate and review

Create a feature branch for your change, push it to a remote and open a pull request. Include what changed, testing evidence and limits. Address comments and resolve conflicts deliberately before merging.

A README explains purpose, setup, structure and testing. AI tools may help explain or suggest code, but review every line, verify the result and disclose meaningful assistance. Never paste secrets or private records into external tools.

### Key terms

- **Working tree**: The current files on your computer.
- **Staging area**: Selected changes for the next commit.
- **Commit**: A recorded version of project files.
- **Pull request**: A proposal to review and merge branch changes.

### Workplace application

A developer adds a new course card on a feature branch, tests it, commits the change and opens a pull request for review.

### Self-check

Does git add create a commit?

<details>
<summary>Show explanation</summary>

No. It stages changes. git commit records the staged snapshot.

</details>

---

