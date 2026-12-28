# Module 04 — Git and professional workflow

FED101 teaching edition 2.0.0-rc.1. The V1 assessment contract, lesson IDs and criteria remain unchanged.

## G01 — Git and professional workflow

**Learning outcome:** Create a reviewable Git repository with small commits, branches, pull requests and responsible AI use.

### Foundation notes

Git records snapshots of changes. The working tree contains your files; the staging area holds changes selected for the next commit; a commit captures a version and message. Run git status before staging, use git diff to inspect changes and git add for intended files. Commit small, meaningful changes with descriptive messages. A remote repository supports collaboration, backed by a branch and review workflow.

Create a feature branch for an independent change, push it to the remote, open a pull request, include testing evidence and request review. Resolve comments before merging. Avoid committing secrets, private learner data, build output or unrelated large files; use .gitignore. A conflict requires understanding and reconciling changes, not blindly choosing one side.

A README should explain the purpose, setup, project structure, testing and limitations. AI-assisted coding is optional: use it to explain concepts or generate ideas, verify the output, read every changed line and disclose meaningful assistance. Never paste secrets or private records into external tools. The preview below models the working tree → staged → committed sequence; it does not run actual Git.

### Understand what Git records

A Git repository stores history. The working tree holds current files, the staging area selects the snapshot for the next commit and HEAD identifies the currently checked-out commit or branch tip. git status summarises changed/staged files and git diff inspects differences. git add selects intended changes; git commit records them with a useful message.

A branch provides an independent pointer for changes. Commit logically cohesive edits, push a feature branch and open a pull request for review. When another branch advances, integrate changes carefully and resolve conflicts by understanding both versions. Do not commit credentials, private records or unrelated build artefacts.

### Reproducible collaboration and AI assistance

A pull request should explain motivation, scope, checks and limitations. A README helps another developer run and verify the work. Use .gitignore for appropriate generated files and sensitive local files; ignoring a file does not remove a previously committed secret. Follow your organisation's incident procedures if a secret was exposed.

AI-assisted coding is optional. Use assistance to learn or review, not to replace understanding. Inspect every proposed change, verify tests, disclose material assistance and do not upload confidential data. Technical defence requires the ability to explain and modify your own work.

### Key terms

- **Working tree** — Files as currently edited.
- **Staging area** — Selected content for next commit.
- **Pull request** — Reviewable proposal to integrate branch changes.

### Worked example and reasoning

```bash
git status
git switch -c feature/course-card
git diff
git add index.html styles.css
git diff --cached
git commit -m "Build responsive course card"
git log --oneline -3
```

**Expected result:** A feature branch containing a reviewable commit of the selected files (when run in a valid local repository).

1. Inspect changes before selecting files.
2. Review staged content using git diff --cached.
3. Commit with a concise message, then review history.

### Concept illustration — Trace a Git change

Select the stage and inspect working tree, index and history.

**Initial**

All files match the current commit.

| Component | Value |
|---|---|
| Working tree | Clean |
| Staging area | Empty |
| History | Commit A |

**Edit**

The file changes in the working tree.

| Component | Value |
|---|---|
| Working tree | index.html modified |
| Staging area | Empty |
| History | Commit A |

**Stage**

Select the intended version for the next commit.

| Component | Value |
|---|---|
| Working tree | Edited file |
| Staging area | index.html selected |
| History | Commit A |

**Commit**

Record the staged snapshot with a meaningful message.

| Component | Value |
|---|---|
| Working tree | Clean if no other edits |
| Staging area | No pending change |
| History | A → B |

**Pull request**

A reviewable branch is pushed and proposed for integration.

| Component | Value |
|---|---|
| Feature branch | Commit B |
| Base branch | Commit A (example) |
| Evidence | Checks + review |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<h1>Git state model</h1><button id="edit">Edit</button> <button id="stage">Stage</button> <button id="commit">Commit</button><p id="state" role="status">Working tree clean</p>
```

```css
button{padding:.5rem;margin-bottom:.3rem;}
```

```javascript
let changed=false,staged=false,commits=0;const state=document.querySelector("#state");function show(){state.textContent="Working change: "+changed+" | staged: "+staged+" | commits: "+commits;}document.querySelector("#edit").onclick=()=>{changed=true;show();};document.querySelector("#stage").onclick=()=>{if(changed){changed=false;staged=true;}show();};document.querySelector("#commit").onclick=()=>{if(staged){commits++;staged=false;}show();};
```

### Study independently

**Try it:** Use a personal demo repository to create a small feature branch and two logical commits. Explain what changed; do not include private or secret data.

**Common misconception:** git add . can stage files you did not intend to publish.

**Debugging check:** Use git status and git diff --cached. If a sensitive value was exposed, do not assume deletion from the latest commit is sufficient.

**Real-world application:** Engineers use small commits and independent peer review to reduce regressions and document decisions.

**Recall question:** If you edit a file again after staging it, does the previous staged snapshot automatically include that edit?

<details><summary>Show explanation</summary>

No. Stage the new change if you intend to include it; inspect working and staged differences separately.

</details>

### Independent laboratory (assessment contract unchanged)

Create a GitHub repository for a prior lab, with separate semantic, responsive and test commits. Open a reviewable feature PR and attach its link and a README.

- [ ] Show git status, meaningful commits and a feature branch.
- [ ] Submit a pull request containing test evidence.
- [ ] Use .gitignore; do not expose secrets or personal data.
- [ ] Disclose AI assistance if used and explain your own code.

[Reference reading](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)

