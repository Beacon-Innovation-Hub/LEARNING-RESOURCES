# Module 04 — Git and professional workflow

FED101 · 1.0.0-rc.1

## G01 — Git and professional workflow

**Outcome:** Create a reviewable Git repository with small commits, branches, pull requests and responsible AI use.

Git records snapshots of changes. The working tree contains your files; the staging area holds changes selected for the next commit; a commit captures a version and message. Run git status before staging, use git diff to inspect changes and git add for intended files. Commit small, meaningful changes with descriptive messages. A remote repository supports collaboration, backed by a branch and review workflow.

Create a feature branch for an independent change, push it to the remote, open a pull request, include testing evidence and request review. Resolve comments before merging. Avoid committing secrets, private learner data, build output or unrelated large files; use .gitignore. A conflict requires understanding and reconciling changes, not blindly choosing one side.

A README should explain the purpose, setup, project structure, testing and limitations. AI-assisted coding is optional: use it to explain concepts or generate ideas, verify the output, read every changed line and disclose meaningful assistance. Never paste secrets or private records into external tools. The preview below models the working tree → staged → committed sequence; it does not run actual Git.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<h1>Git state model</h1><button id="edit">Edit</button> <button id="stage">Stage</button> <button id="commit">Commit</button><p id="state" role="status">Working tree clean</p>
```

```css
button{padding:.5rem;margin-bottom:.3rem;}
```

```javascript
let changed=false,staged=false,commits=0;const state=document.querySelector("#state");function show(){state.textContent="Working change: "+changed+" | staged: "+staged+" | commits: "+commits;}document.querySelector("#edit").onclick=()=>{changed=true;show();};document.querySelector("#stage").onclick=()=>{if(changed){changed=false;staged=true;}show();};document.querySelector("#commit").onclick=()=>{if(staged){commits++;staged=false;}show();};
```

### Independent laboratory

Create a GitHub repository for a prior lab, with separate semantic, responsive and test commits. Open a reviewable feature PR and attach its link and a README.

- [ ] Show git status, meaningful commits and a feature branch.
- [ ] Submit a pull request containing test evidence.
- [ ] Use .gitignore; do not expose secrets or personal data.
- [ ] Disclose AI assistance if used and explain your own code.

[Reference reading](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)

