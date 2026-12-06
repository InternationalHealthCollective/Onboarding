# Git and GitHub for first-timers (IHC)

This guide is for someone who has never used Git or GitHub and has no coding background. It covers the whole
cycle: clone, branch, commit, push, pull request, review, merge, pull, conflicts and undoing mistakes. If a word is
new to you, open it in the **word bank** in section 1: each one has a picture.

**You don't have to code, or install anything, to use GitHub.** Everything (adding files, branches, pull requests,
reviews, merging) can be done by clicking on the github.com website. If you do work on your computer, you can use
whichever tool you already know: **RStudio**, **VS Code** or the **terminal**. Section 4 helps you pick, and every
tool follows the same steps.

| I want to... | Read |
|---|---|
| Work only on the website, nothing installed | Sections 5 and 6 |
| Use RStudio | Sections 5, 6, 7 and 9 |
| Use VS Code | Sections 5, 6, 7 and 10 |
| Type commands in a terminal | Sections 5, 6, 7 and 8 |

Everyone: sections 11 to 13 (conflicts, undoing mistakes, cheat sheet) when you need them.

Website screenshots were taken in the IHC `Onboarding` repo during a real practice pull request. RStudio and VS
Code screenshots were taken in a practice copy of `Onboarding` with a made-up user, `jdoe-ihc`.

## 1. What Git and GitHub are, in plain words

**Git** is a program that remembers every saved version of a folder of files: who changed what, when and why.
**GitHub** is a website that keeps a copy of that folder and its history online, so a team can work on it
together. You don't need to know how to code to use either one.

IHC uses GitHub for **code**, such as Apps Script, small websites and analysis scripts. Forms, spreadsheets,
meeting notes and anything with real patient, applicant or staff data stay in Google Drive.

### The big picture

<p align="center">
<img src="images/figures/overview.svg" alt="How Git and GitHub fit together: you copy the project to your computer, edit and save there, send your work up on your own branch, and a teammate reviews it before it joins main">
</p>

Read the picture from the top left:

1. The project lives on **GitHub**. Its official version is called **`main`** (the blue line).
2. You **clone** it once to get your own copy on **your computer**, and **pull** later to get teammates' updates.
3. On your computer you **edit files**, **pick** which changes to keep, and **save a snapshot** (a commit).
4. You **push** your snapshots up to GitHub on **your own branch** (the green line), so `main` isn't touched yet.
5. A teammate checks your work in a **pull request**. Once they approve, it is **merged** into `main` (the purple
   dot).

### Word bank

Click any word to open a picture of what it does.

**Places**

<details>
<summary><b>Organization</b> (org): the shared IHC space on GitHub</summary>

<br>
<img src="images/figures/organization.svg" width="640" alt="The IHC organization holds one repository per project; Onboarding is where new members start">

The IHC organization is called `InternationalHealthCollective`. It holds one repository for each IHC project. New
members start in `Onboarding`.

</details>

<details>
<summary><b>Repository</b> (repo): one project's folder, plus its whole history</summary>

<br>
<img src="images/figures/repository.svg" width="640" alt="A repository is a project folder plus a timeline of every saved change">

Think of a shared project folder that also remembers every change ever saved in it: what changed, who changed it
and when. You can look at, or go back to, any earlier version.

</details>

<details>
<summary><b><code>main</code></b>: the official version of a project</summary>

<br>
<img src="images/figures/main.svg" width="640" alt="main is the official line; each piece of work branches off and rejoins it after review">

`main` is the version everyone uses. Work happens on side branches and only joins `main` after a teammate has
checked it, so `main` always works.

</details>

<details>
<summary><b>Branch</b>: your own copy of <code>main</code> to work on safely</summary>

<br>
<img src="images/figures/branch.svg" width="640" alt="A branch splits off main; your changes go on the branch while main stays the same">

A branch starts as a copy of `main`. You can change anything on it and `main` stays exactly as it was. Name it after
the task, for example `fix/avs-footer`.

</details>

**Saving and sharing**

<details>
<summary><b>Commit</b>: a saved snapshot of your change, with a short note</summary>

<br>
<img src="images/figures/commit.svg" width="640" alt="A commit saves the changed file as a snapshot in the history, with a message, author, date and ID">

Like pressing Save, except every save is kept. Each commit has a short message ("Add Spanish footer text"), your
name, the date and an ID such as `7895d7a`, so anyone can see what changed and go back to it.

</details>

<details>
<summary><b>Clone</b>: download a project to your computer (once)</summary>

<br>
<img src="images/figures/clone.svg" width="640" alt="Clone copies a repository from GitHub down to your computer">

You clone a repo once. Your copy includes the history and stays linked to GitHub, so later you can send and
receive changes.

</details>

<details>
<summary><b>Push</b>: send your saved work up to GitHub</summary>

<br>
<img src="images/figures/push.svg" width="640" alt="Push sends your new commits from your computer up to GitHub">

Commits you make on your computer stay there until you push. After you push, your team can see them on GitHub.

</details>

<details>
<summary><b>Pull</b>: bring teammates' new work down to your computer</summary>

<br>
<img src="images/figures/pull.svg" width="640" alt="Pull brings new commits from GitHub down to your computer">

Pull before you start work each time, so you're building on everyone's latest changes.

</details>

<details>
<summary><b>Fetch</b>: check GitHub for news, without changing anything</summary>

<br>
<img src="images/figures/fetch.svg" width="640" alt="Fetch checks GitHub and reports new commits but does not change your files">

Fetch asks GitHub "what's new?" and tells you, but leaves your files alone. Pull does the same check and then
updates your files.

</details>

<details>
<summary><b>Remote</b> / <b><code>origin</code></b>: your computer's name for the GitHub copy</summary>

<br>
<img src="images/figures/remote.svg" width="640" alt="origin is the name your computer uses for the GitHub copy you push to and pull from">

When you clone, Git remembers where the project came from and calls that place `origin`. That's why commands say
things like `git push origin`.

</details>

**Working as a team**

<details>
<summary><b>Issue</b>: a to-do item or problem report</summary>

<br>
<img src="images/figures/issue.svg" width="640" alt="An issue card with a title, number, description, assignee and label">

Each issue gets a number, such as `#12`. Put that number in your pull request so everyone can see which task it
finishes.

</details>

<details>
<summary><b>Pull request</b> (PR): ask for your branch to join <code>main</code></summary>

<br>
<img src="images/figures/pull-request.svg" width="640" alt="A pull request asks for your branch to join main; a teammate reviews it and approves or requests changes">

A pull request shows your changes side by side with the old version. A teammate reads it, can leave comments, and
then approves it or asks for changes.

</details>

<details>
<summary><b>Merge</b>: your approved work becomes part of <code>main</code></summary>

<br>
<img src="images/figures/merge.svg" width="640" alt="After approval the branch joins main at a merge point, and the branch is deleted">

Merging copies the branch's changes into `main`. After that the branch has done its job and is deleted.

</details>

<details>
<summary><b>Merge conflict</b>: two people changed the same line</summary>

<br>
<img src="images/figures/conflict.svg" width="640" alt="Your version and a teammate's version of the same line differ, so a person chooses the final text">

Git can combine changes to different lines on its own. When two people changed the **same** line in different
ways, it stops and asks a person to pick the final text. It's normal and easy to fix: see section 11.

</details>

<details>
<summary><b>Fork</b>: your own copy of someone else's repo, on GitHub</summary>

<br>
<img src="images/figures/fork.svg" width="640" alt="A fork copies IHC's repository into your own GitHub account; you suggest changes back with a pull request">

You only need a fork if you can't make branches in the original repo, for example before you've joined the IHC
organization. You suggest changes back with a pull request. See section 14.

</details>

> **The IHC repos are public.** Anyone on the internet can read every file and every old version. Never put real
> patient, applicant or staff data, passwords or keys in GitHub. Deleting the file afterwards does not remove it
> from the history.

## 2. Set up your account (once)

1. Go to **github.com** and click **Sign up**. Use an email you will keep after IHC, and a username you're happy
   for others to see. A plain name like `jdoe-ihc` is fine.
2. Confirm your email from the message GitHub sends you.
3. Turn on **two-factor authentication** (2FA): click your profile picture (top right) → **Settings** →
   **Password and authentication** → **Enable two-factor authentication**. This means signing in also needs a
   code from your phone. An authenticator app (such as Google Authenticator or Microsoft Authenticator) is the
   easiest choice. Save the recovery codes somewhere safe: they get you back in if you lose your phone.
4. **Hide your email**: **Settings** → **Emails** → tick **Keep my email addresses private**. GitHub then gives you a
   stand-in address ending in `@users.noreply.github.com` that hides your real one. Copy it; you'll use it in
   section 7. Every commit records an email, and in a public repo anyone can read it.
5. Send your GitHub **username** (not your password) to an IHC org owner and ask to be added to the organization
   and to your project's team.
6. You'll get an email invitation. Click **Join InternationalHealthCollective**.

## 3. Find your way around

### The organization page

All IHC repos are listed at **github.com/orgs/InternationalHealthCollective/repositories**.

![IHC organization repository list](images/01-org-repos.png)

- `triage-form-upload`: Triage form upload
- `after-visit-summary`: After Visit Summary
- `password-generator`: Password generator
- `pqi-dashboard`: PQI dashboard
- `car-annual-report`: Annual CAR report
- `timesheet-analysis`: Timesheet analyses
- `Onboarding`: where you practice and where the rules live

### A repository page

![Parts of a repository page](images/02-repo-page.png)

- **Tabs**: **Code** shows the files. **Issues** holds to-dos. **Pull requests** holds proposed changes.
- **Branch button** (`main`): which branch you're looking at.
- **Add file** and the green **Code** button: create or upload files, or get the clone address.
- **File list**: click a folder to open it, or a file to read it.
- **README**: shown below the file list. Read it first: what the project is, who owns it and how to run it.

Every IHC project repo has the same layout:

| Item | What it holds |
|---|---|
| `README.md` | What the project is, who owns it, how to run and deploy it |
| `HANDOFF.md` | Current status and next steps, for whoever picks it up next |
| `src/` | The code |
| `docs/` | Design notes, protocols, sign-off records |
| `examples/` | Made-up sample data only |
| `.gitignore`, `.github/` | Settings files. You can leave these alone. |

## 4. Pick how you'll work

<p align="center">
<img src="images/figures/tools.svg" alt="Four ways to work: the website needs nothing installed; RStudio, VS Code and the terminal work on your computer and push and pull to GitHub. Issues, pull requests, reviews and merges always happen on the website.">
</p>

- **Website only.** Nothing to install. You edit, upload and download files on github.com. Every save goes
  straight to GitHub, so there is no separate pull or push step. Good for documents, small text changes,
  uploading a file someone sent you, and reviewing. Not good for code you need to run and test first.
- **RStudio.** If you already use R, its **Git** tab does clone, branch, commit, pull and push with buttons.
- **VS Code.** Its **Source Control** panel does the same with buttons. Good for Apps Script, websites and
  other code.
- **Terminal.** You type short `git` commands. Works the same on every computer, and every Git step is possible
  here. The other tools hide some steps; when they can't do something, this guide shows the one command to type.

Whatever you pick, **issues, pull requests, reviews and merges always happen on the website** (section 5). RStudio,
VS Code and the terminal all need Git installed first (section 7). You can mix tools: a commit made in RStudio
looks the same on GitHub as one made on the website.

## 5. The workflow, in the browser

Every change follows the same steps. **Nobody commits to `main` directly**, even though GitHub may let you: it is
an IHC rule, so always choose the branch option.

<p align="center">
<img src="images/figures/workflow.svg" alt="The five steps of every change: issue, branch and commit, pull request, review, merge">
</p>

1. **Issue**: write down what you're going to do.
2. **Branch + commit**: save your change on a new branch.
3. **Pull request**: ask for the change to go into `main`.
4. **Review**: a teammate checks it.
5. **Merge**: the change joins `main`, and the branch is deleted.

### Step 1: Open an issue

Repo → **Issues** tab → **New issue**. Give it a short title ("Add Spanish wording to AVS footer") and a sentence
or two of detail, then click **Create**. Note its number, e.g. `#12`.

![Creating a new issue](images/06-new-issue.png)

### Step 2: Make a change on a new branch

1. To change a file: open it and click the **pencil icon** (Edit). To add a file: **Add file** → **Create new
   file**.

   ![The Add file menu](images/03-add-file.png)

2. Type the file name (typing a `/` makes a folder) and your text.

   ![The new-file editor](images/08-new-file-editor.png)

3. Click **Commit changes...**. In the box that opens:
   - **Commit message**: one short line saying what changed. GitHub may suggest one; replace it if it's vague.
   - The box starts on **Commit directly to the `main` branch**. Change it to **Create a new branch for this
     commit and start a pull request**, and name the branch, e.g. `practice/jdoe-ihc` or `fix/avs-footer`.
   - Click **Propose changes**.

   ![The commit box with the new-branch option chosen](images/09-commit-dialog.png)

**If you see "You need to fork this repository to propose changes"**, you don't have edit access to that repo
yet. Ask an org owner to add you to the right team. (Or fork it: see section 14.)

![The message shown when you don't have edit access yet](images/04-fork-notice.png)

### Step 3: Open the pull request

GitHub now shows **Open a pull request**.

![The Open a pull request page](images/10-open-pr.png)

1. Check the bar at the top: **base: main** ← **compare: your branch**. "Able to merge" means there are no
   conflicts.
2. The title is your commit message. The description already holds the IHC template: fill in **What and why** and
   **How I tested it**, write `Closes #12` (your issue number) to link the issue, and tick the checklist items
   that are true. In the text box a ticked box is `- [x]`.
3. On the right, under **Reviewers**, click the gear and pick a teammate.
4. Scroll down and click **Create pull request**. Below the button you can see your commit and the changed file.

   ![The Create pull request button, with the commit and file list below](images/11-create-pr-button.png)

The pull request now has a number and is **Open**:

![An open pull request](images/12-pr-conversation.png)

Every repo's **Pull requests** tab lists its open PRs. **Review requests** on the left shows the ones waiting
for you. (This screenshot was taken before any PR existed, so the list is empty.)

![The Pull requests tab](images/05-pull-requests.png)

If the reviewer asks for changes, edit the file again on **your branch** (branch button → your branch name) and
commit to that same branch. The pull request updates by itself.

### Step 4: Review (the teammate's part)

1. Open the PR → **Files changed**. Green lines were added; red lines were removed.

   ![The Files changed tab](images/13-files-changed.png)

2. Click **Submit review** (older screens call it **Review changes**). A **Finish your review** box opens: write a
   comment, then choose **Comment**, **Approve** or **Request changes**, and click **Submit review**.

   ![The Finish your review box](images/14-review-panel.png)

   You can't approve your own pull request. In the screenshot, the author is looking at their own PR, so only
   **Comment** can be chosen.

### Step 5: Merge

After approval, on the PR's **Conversation** tab:

1. Scroll to the merge box. "No conflicts with base branch" means it's ready.

   ![The merge box](images/15-merge-box.png)

2. Click the **arrow** next to the green button and choose **Squash and merge**. (The button starts on "Create a
   merge commit". IHC uses squash, which turns the PR into one tidy commit on `main`.)

   ![Merge options](images/16-merge-options.png)

3. Click **Squash and merge**, check the message, then **Confirm squash and merge**.

   ![Confirming the squash merge](images/17-confirm-squash.png)

4. The PR turns purple (**Merged**). Click **Delete branch**. The branch's work is safe in `main`; deleting it just
   keeps the branch list clean. (**Restore branch** brings it back if needed.)

   ![A merged pull request with the Delete branch button](images/18-merged.png)

Changes to clinical logic (triage rules, lab thresholds, patient-facing wording) also need a clinical lead's
sign-off, written down in the repo's `docs/` folder, before merging.

### Pull, push and merge without installing anything

If you only use the website, you never need to "pull" or "push". Those words are about keeping a copy on **your
computer** in step with GitHub. On the website you are editing GitHub itself, so every **Commit changes** is
already saved online, and the page always shows the latest version. Here is what to click instead:

| What people say | What it means | On the website |
|---|---|---|
| **Clone** / get a copy | Get the files | Green **Code** button → **Download ZIP** (all files). For one file: open it → **Download raw file** (the download arrow above the text). This is a plain copy: it won't update itself or send changes back. |
| **Pull** | Get teammates' latest work | Nothing to do. Reload the page. |
| **Branch** | Start your own line of work | **Branch button** (`main`) → type a new name → click **Create branch `<name>` from `main`** |
| **Commit** | Save a change | Edit (pencil) or **Add file** → **Commit changes...** |
| **Push** | Send your work to GitHub | Nothing to do: committing on the website already did it. |
| **Merge** | Put a branch's work into `main` | Pull request → **Squash and merge** (step 5 above) |
| **Bring `main` into your branch** | Catch up with work merged since you started | On your pull request, click **Update branch** if GitHub shows it. If it doesn't, you only need to act when the PR says there are conflicts (**Resolve conflicts**) |
| **Fix a conflict** | Choose between two versions | On your pull request, **Resolve conflicts** (section 11) |

**Uploading files you made elsewhere** (a Word file, a PDF, an R script someone emailed you):

1. Open the folder where the file should go. **Add file** → **Upload files**.

   ![The Add file menu with Upload files](images/03-add-file.png)

2. Drag the files onto the page, or click **choose your files**.
3. Below, write the **Commit summary** (one line: what you added and why).
4. Choose **Create a new branch for this commit and start a pull request**, name the branch, and click the green
   button. Then open the pull request as in step 3 above.

To **replace** a file with a new version, upload a file with exactly the same name into the same folder. GitHub
keeps the old version in the history.

**Several changes on one branch:** first create the branch with the branch button (see the table). While that
branch is shown on the branch button, every edit and upload you make goes onto it, and the commit box offers
**Commit directly to the `<your-branch>` branch**. That's fine, because it's your branch, not `main`. When you're
done, open one pull request for all of it.

## 6. Practice exercise (do this first)

Do the whole cycle once in **Onboarding**, where mistakes don't matter:

1. In `Onboarding`, **Add file** → **Create new file**, named `practice/<your-username>.md`.
2. Write one line saying which project you'll work on. Only your GitHub username: no real name, email or phone.
3. **Commit changes...** → **Create a new branch** named `practice/<your-username>` → **Propose changes**.
4. **Create pull request**, and ask a teammate to review.
5. After approval, **Squash and merge**, then **Delete branch**.

When your file shows up in `Onboarding/practice/`, you've done it. If you'll work on your computer, do it again
with your tool (section 8, 9 or 10) using a second file, e.g. `practice/<your-username>-2.md`. Website-only users
can try **Upload files** for the second file instead.

## 7. Set up Git on your computer (once)

1. **Install Git**: download it from **git-scm.com** and install with the default options. On Windows this also
   installs **Git Bash** and **Git Credential Manager**, which handles signing in to GitHub. On a Mac, running
   `git --version` in Terminal offers to install it.
2. Open a **terminal**: a window where you type commands instead of clicking (Windows: **Git Bash** or
   PowerShell; Mac: **Terminal**). Type this and press Enter to check Git works:

   ```
   git --version
   ```

3. Tell Git who you are. Use your GitHub username and the **noreply** address from section 2:

   ```
   git config --global user.name "jdoe-ihc"
   git config --global user.email "12345678+jdoe-ihc@users.noreply.github.com"
   git config --global pull.rebase false
   ```

   The first two lines put your name on every commit you make. The last line tells `git pull` what to do when
   both your copy and GitHub have new commits: combine them. Without it, Git stops and asks (you'll see "Need to
   specify how to reconcile divergent branches").

4. **RStudio users:** RStudio finds Git by itself. To check, open **Tools** → **Global Options** → **Git/SVN**: the
   **Git executable** box should show a path ending in `git.exe` (Windows) or `git`. If it's empty, restart
   RStudio after installing Git. You can type the three `git config` lines above in RStudio's own terminal:
   **Tools** → **Terminal** → **New Terminal**.
5. **VS Code users:** VS Code also finds Git by itself; the **Source Control** icon in the left bar works once Git
   is installed. Type the `git config` lines in **Terminal** → **New Terminal**.

**Prefer a separate app?** **GitHub Desktop** (desktop.github.com) does the same steps with buttons. Section 13
lists its button for each step.

## 8. On your computer: the terminal

In the examples, lines starting with `$` are what you type (don't type the `$`); the rest is what Git printed when
we ran it. Press Enter after each command. `cd <folder>` means "go into this folder".

### Clone the repo (once per repo)

On the repo page, click the green **Code** button and copy the **HTTPS** address.

![The Code button menu](images/07-code-menu.png)

```
$ cd Documents
$ git clone https://github.com/InternationalHealthCollective/Onboarding.git
Cloning into 'Onboarding'...
$ cd Onboarding
```

You now have a folder `Onboarding` with all the files, linked to GitHub as `origin`.

### Start each piece of work: update `main`, then branch

```
$ git switch main
$ git pull
$ git switch -c practice/jdoe-ihc
Switched to a new branch 'practice/jdoe-ihc'
```

`git pull` gets everyone else's merged work first. `git switch -c` creates a branch and moves onto it. (Older
guides use `git checkout -b`, which does the same.)

### Edit, then check what changed

Edit files with any editor (VS Code, Notepad, etc.). Then:

```
$ git status
On branch practice/jdoe-ihc
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	practice/

nothing added to commit but untracked files present (use "git add" to track)
```

`git status` is the command you'll run most: it says which branch you're on and what has changed. `git diff`
shows the changed lines themselves.

### Add and commit

```
$ git add practice/jdoe-ihc.md
$ git commit -m "Add practice file for jdoe-ihc"
[practice/jdoe-ihc 7895d7a] Add practice file for jdoe-ihc
 1 file changed, 1 insertion(+)
 create mode 100644 practice/jdoe-ihc.md
```

- `git add` picks which changes go into the next commit (the "staging area"). `git add .` adds everything that
  changed; run `git status` first so you don't add something you didn't mean to.
- `git commit` saves them with a message. Make small commits, each about one thing.
- On Windows you may see `warning: ... LF will be replaced by CRLF`. That's about line endings and is harmless.

### Push your branch to GitHub

The first push of a new branch needs `-u origin <branch-name>`, which tells Git to send this branch to `origin`
(GitHub) and remember that for next time:

```
$ git push -u origin practice/jdoe-ihc
branch 'practice/jdoe-ihc' set up to track 'origin/practice/jdoe-ihc'.
To https://github.com/InternationalHealthCollective/Onboarding.git
 * [new branch]      practice/jdoe-ihc -> practice/jdoe-ihc
```

After that, plain `git push` is enough for that branch. GitHub's reply may also print a link to open a pull
request.

**The first time you push**, Git asks you to sign in to GitHub. On Windows a Git Credential Manager window opens:
choose to sign in with your browser and approve it. GitHub no longer accepts your account password typed into the
terminal. If you get `Permission denied` or `403`, you don't have write access to that repo yet (see section 5).

### Open the pull request

Go to the repo on GitHub. A yellow bar offers **Compare & pull request** for the branch you just pushed. Click it
and continue from **Step 3** in section 5. Review and merge are always done on the website.

### After the PR is merged: sync and tidy up

```
$ git switch main
$ git pull
Updating d2511e7..c382a7e
Fast-forward
 practice/jdoe-ihc.md | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 practice/jdoe-ihc.md
$ git fetch --prune
 - [deleted]         (none)     -> origin/practice/jdoe-ihc
$ git branch -d practice/jdoe-ihc
error: the branch 'practice/jdoe-ihc' is not fully merged
hint: If you are sure you want to delete it, run 'git branch -D practice/jdoe-ihc'
$ git branch -D practice/jdoe-ihc
Deleted branch practice/jdoe-ihc (was 7895d7a).
```

- `git pull` brings the merged change into your `main`.
- `git fetch --prune` forgets branches that were deleted on GitHub.
- The "not fully merged" error is **normal after a squash merge**: squashing made a new commit on `main`, so Git
  can't match your old branch commits to it. Once the PR shows **Merged** on GitHub, `git branch -D` (capital D,
  meaning "delete anyway") is safe.

### Keeping a long-running branch up to date

If `main` moves on while you're still working, bring its changes into your branch:

```
$ git pull origin main
```

Do this before opening a PR if the PR page says your branch is out of date, or if it shows conflicts.

## 9. On your computer: RStudio

Same steps as section 8, with RStudio's buttons. You need Git installed and set up first (section 7). Everything
happens in the **Git** tab, in the top-right pane next to **Environment** and **History**. The tab only appears
when you're inside an **RStudio Project** that is a Git repo, which the Clone step below makes.

![RStudio's Git tab with one new file](images/19-rs-git-pane.png)

The buttons along the top of the Git tab, left to right:

| Button | What it does |
|---|---|
| **Diff** (page with red and green lines) | Shows what changed |
| **Commit** (ticked box) | Opens the **Review Changes** window, where you pick files and save a commit |
| **Pull** (blue down arrow) | Gets new commits from GitHub |
| **Push** (green up arrow) | Sends your commits to GitHub |
| **History** (clock) | Lists past commits |
| **More** (gear) | **Revert...**, **Ignore...**, **New Terminal** |
| **New Branch** (purple boxes) | Makes a branch |
| Branch name (e.g. `practice/jdoe-ihc`) | Shows the branch you're on; click it to switch |

The **Status** column shows what happened to each file: yellow **?** new file Git doesn't know yet, blue **M**
modified, green **A** added, red **D** deleted, orange **U** conflict.

### Clone the repo (once per repo)

1. On the repo page, green **Code** button → copy the **HTTPS** address (picture in section 8).
2. In RStudio: **File** → **New Project...** → **Version Control** → **Git**.
3. In the **Clone Git Repository** box, paste it into **Repository URL**. **Project directory name** fills itself
   in. Under **Create project as subdirectory of**, click **Browse...** and pick a folder such as Documents.
4. Click **Create Project**. RStudio downloads the repo, opens it as a project, and the Git tab appears.

Next time, open it with **File** → **Open Project...** (or the project menu at the top right of RStudio).

RStudio adds a `<name>.Rproj` file and an `.Rproj.user/` folder. Don't commit them unless the repo already has
them: leave their **Staged** boxes empty, or click **More** → **Ignore...** to hide them for good.

### Start each piece of work: update `main`, then branch

1. Click the branch name at the top right of the Git tab and choose `main` under **(LOCAL BRANCHES)**.

   ![RStudio's branch menu](images/22-rs-branch-menu.png)

2. Click **Pull** (blue down arrow). A box shows what came down; click **Close**.
3. Click **New Branch**. Type the name, leave **Remote** on `origin` and **Sync branch with remote** ticked, and
   click **Create**. RStudio makes the branch, moves onto it, and also puts it on GitHub, so you won't need a
   separate first push.

   ![RStudio's New Branch box](images/21-rs-new-branch.png)

### Edit, then save a commit

1. Edit and save files as usual. Changed files appear in the Git tab.
2. Click **Commit**. The **Review Changes** window opens.
3. Tick **Staged** next to each file you want in this commit. The bottom half shows the changed lines: green added,
   red removed.
4. Write a short **Commit message** on the right, and click **Commit**. A box shows the result; click **Close**.

![RStudio's Review Changes window, with one file staged and a message written](images/20-rs-review-changes.png)

### Push your branch to GitHub

Click **Push** (green up arrow), in the Git tab or at the top right of **Review Changes**. A box shows the result;
click **Close**. The first time, Git asks you to sign in to GitHub in your browser (section 8 explains it).

If **Push** is greyed out, your branch isn't linked to GitHub yet (for example, you made it without **Sync branch
with remote**). Open **More** → **New Terminal** and type `git push -u origin <branch-name>` once.

### Open the pull request, then sync

Open the pull request on the website, as in section 8 (**Compare & pull request**, then **Step 3** in section 5).
After it's merged, click the branch name → `main`, then **Pull**.

### Things RStudio has no button for

RStudio's Git tab has no button to **bring `main` into your branch** or to **delete a branch**. Use its built-in
terminal for those: **More** (gear) → **New Terminal**, or **Tools** → **Terminal** → **New Terminal**. Then type
the command from section 8, for example:

```
$ git pull origin main
```

The terminal opens in your project folder, so you don't need `cd`. Click the **Refresh** arrow at the far right
of the Git tab afterwards so RStudio shows the result.

R users who like functions can also try the `usethis` package (for example `usethis::create_from_github()`),
but you don't need it for anything in this guide.

## 10. On your computer: VS Code

Same steps as section 8, with VS Code's buttons. You need Git installed and set up first (section 7). Open the
**Source Control** panel with the branch-shaped icon in the left bar (or **Ctrl+Shift+G**). The branch you're on is shown at the bottom left of the window, in the status bar.

### Clone the repo (once per repo)

1. On the repo page, green **Code** button → copy the **HTTPS** address (picture in section 8).
2. In VS Code, open **Source Control** and click **Clone Repository** (if a folder is already open, use the
   **...** menu at the top of the panel → **Clone**).
3. Paste the address into the box at the top and press Enter. (**Clone from GitHub** lets you pick from a list
   instead, after signing in.)

   ![VS Code asking for the repository address](images/24-vsc-clone.png)

4. Pick a folder such as Documents, then click **Open** when VS Code offers to open the cloned repo.

### Start each piece of work: update `main`, then branch

1. Click the branch name in the bottom-left status bar and pick `main`.
2. If the panel shows **Sync Changes** with a down arrow and a number, click it to bring down teammates' work.
   (Or **...** → **Pull**.) If VS Code asks you to confirm, click **OK**.

   ![VS Code's Sync Changes button: one new commit on GitHub](images/29-vsc-sync.png)

3. Click the branch name again → **+ Create new branch...** → type the name → Enter. VS Code moves you onto it.

   ![VS Code's branch picker](images/25-vsc-branch-picker.png)

### Edit, then save a commit

1. Edit and save files. They appear under **Changes** in Source Control. Click a file to see the changed lines
   side by side.
2. Hover over a file and click **+** to stage it (pick it for this commit). It moves to **Staged Changes**.

   ![A changed file in VS Code, with the + button to stage it](images/26-vsc-changes.png)

3. Type a short message in the **Message** box and click **Commit**.

   ![A staged file and a commit message in VS Code](images/27-vsc-commit.png)

If you click **Commit** without staging anything, VS Code asks whether to stage all your changes and commit them.
Say yes only if you've checked every file in the list.

### Push your branch to GitHub

The first time, the button reads **Publish Branch**. Click it (and pick `origin` if asked). After that, the
button reads **Sync Changes** with an up arrow: it sends your new commits and gets any new ones. The first time,
Git or VS Code asks you to sign in to GitHub in your browser.

![VS Code's Publish Branch button after the first commit on a new branch](images/28-vsc-publish.png)

### Open the pull request, then sync

Open the pull request on the website, as in section 8 (**Compare & pull request**, then **Step 3** in section 5).
After it's merged, switch to `main` in the status bar and click **Sync Changes**.

### Bring `main` into your branch

**...** (top of the Source Control panel) → **Pull, Push** → **Pull from...** → pick `origin` → pick `main`. This
is the same as `git pull origin main` in section 8. Or type that command in **Terminal** → **New Terminal**.

The **...** menu also has **Branch** → **Merge...**, **Delete Branch...** and the other branch commands, plus
**Fetch**, **Stash** and **Show Git Output** (a log of every Git command VS Code ran).

## 11. Merge conflicts

A conflict happens when your branch and `main` changed the **same lines**. Git can't guess which version is right,
so it stops and asks you. It's normal and fixable.

<p align="center">
<img src="images/figures/conflict.svg" width="640" alt="Your version and a teammate's version of the same line differ, so a person chooses the final text">
</p>

```
$ git pull origin main
Auto-merging NOTE.md
CONFLICT (content): Merge conflict in NOTE.md
Automatic merge failed; fix conflicts and then commit the result.
$ git status
On branch fix/note
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   NOTE.md
```

Open the file. Git has marked both versions:

```
<<<<<<< HEAD
Welcome to IHC! Start with the README.
=======
Welcome to IHC. Read CONTRIBUTING.md before anything else.
>>>>>>> 51c56793fd35c882e434d59272e1a74cd08def00
```

- Between `<<<<<<< HEAD` and `=======`: your version. (`HEAD` is Git's name for "where you are now".)
- Between `=======` and `>>>>>>>`: the version coming from `main`.

To fix it:

1. Edit the file so it says what it should, keeping one version, the other or a mix. **Delete all three marker
   lines.**
2. Mark it fixed and finish the merge:

   ```
   $ git add NOTE.md
   $ git commit --no-edit
   $ git push
   ```

Changed your mind halfway? `git merge --abort` puts everything back to how it was before the pull.

If you can't tell which version is right (for example, someone else's clinical wording), ask the person who
wrote it. Don't guess.

### In RStudio

After `git pull origin main` in RStudio's terminal (section 9), the conflicted file shows an orange **U** in the
Git tab. Open it: the markers look the same as above.

![A conflict in RStudio: the markers in the file, and an orange U in the Git tab](images/23-rs-conflict.png)

1. Edit the file, delete the three marker lines, and save.
2. In the Git tab, tick **Staged** for the file (or open **Commit**). Write a message such as "Merge main" if the
   box is empty, and click **Commit**.
3. Click **Push**.

### In VS Code

VS Code colours the two versions and puts clickable words above them: **Accept Current Change** (keep yours),
**Accept Incoming Change** (keep `main`'s), **Accept Both Changes** and **Compare Changes**. Clicking one also
deletes the marker lines for you. The file is listed under **Merge Changes**, and the commit button reads
**Continue**.

![A conflict in VS Code, with the Accept buttons above it](images/30-vsc-conflict.png)

1. Click the **Accept** option you want for each conflict (or edit by hand), and save.
2. Stage the file with **+**.
3. Click **Continue** (the merge message is already filled in), then **Sync Changes**.

**Resolve in Merge Editor** (bottom right) opens a bigger three-panel view; you don't need it for small conflicts.

### On the website

If a pull request says "This branch has conflicts that must be resolved", click **Resolve conflicts** on the PR
page. You get the same markers in an editor; fix them, then **Mark as resolved** → **Commit merge**. Complicated
conflicts are easier on your computer.

## 12. Undoing mistakes

| Situation | Command | What it does |
|---|---|---|
| Edited a file and want the last committed version back | `git restore <file>` | Throws away your uncommitted edits to that file. **They're gone.** |
| Added a file with `git add` by mistake | `git restore --staged <file>` | Takes it out of the next commit; your edits stay. |
| Typo in the last commit message, not pushed yet | `git commit --amend -m "Better message"` | Rewrites the last commit. |
| Last commit was wrong, not pushed yet | `git reset --soft HEAD~1` | Undoes the commit but keeps the changes, ready to fix and commit again. |
| A commit that's already pushed or merged was wrong | `git revert <commit>` | Makes a new commit that reverses it. History stays intact. |
| Made changes on the wrong branch, not committed | `git switch -c <new-branch>` | Moves your uncommitted changes onto a new branch. |
| A merged PR broke something | **Revert** button on the merged PR | Opens a new PR that undoes it. |

**The same fixes with buttons:**

- **RStudio:** to throw away uncommitted edits, select the file in the Git tab → **More** (gear) → **Revert...**.
  To take a file out of the next commit, untick **Staged**. To fix the last commit message, tick **Amend previous
  commit** in **Review Changes**. For anything else, type the command above in **More** → **New Terminal**.
- **VS Code:** hover a file under **Changes** → **Discard Changes** (curved arrow) throws away its edits. Under
  **Staged Changes**, **−** (**Unstage Changes**) takes it out of the next commit. **...** → **Commit** → **Undo
  Last Commit** is the same as `git reset --soft HEAD~1`.
- **Website:** a change that isn't merged yet is fixed by editing the file again on your branch. After merging,
  use the **Revert** button on the merged pull request.

What two of them look like:

```
$ git reset --soft HEAD~1
$ git status
On branch fix/note
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	modified:   NOTE.md

$ git revert --no-edit HEAD
[fix/note 9e5d8b0] Revert "Add second line"
 1 file changed, 1 deletion(-)
```

`HEAD` means the commit you're on now, and `HEAD~1` the one before it. Find commit IDs (like `7895d7a`) with
`git log --oneline`.

**Never** use `git push --force` on `main` or on a branch someone else is using: it overwrites their work. If Git
refuses a push with "rejected ... fetch first", run `git pull` and push again.

**Committed a secret or real patient data?** Don't try to fix it quietly. Tell an org owner right away. A
password or key must be changed at its source; removing it from GitHub isn't enough, because the history and
any copies keep it.

## 13. Cheat sheet

| Task | Website | RStudio (Git tab) | VS Code (Source Control) | Terminal |
|---|---|---|---|---|
| Get a repo | Nothing needed. To download: **Code** → **Download ZIP** | **File** → **New Project...** → **Version Control** → **Git** | **Clone Repository** | `git clone <url>` |
| What changed? | Pull request → **Files changed** | Git tab list; **Diff** | **Changes** list; click a file | `git status`, `git diff` |
| Update `main` | Nothing needed: reload the page | Branch menu → `main`, then **Pull** | Status bar → `main`, then **Sync Changes** | `git switch main` then `git pull` |
| New branch | Branch button → type name → **Create branch** | **New Branch** | Status bar branch → **+ Create new branch...** | `git switch -c <name>` |
| Switch branch | Branch button → pick one | Branch menu → pick one | Status bar branch → pick one | `git switch <name>` |
| Save a change | Edit or **Add file** → **Commit changes...** | **Commit** → tick **Staged** → message → **Commit** | **+** on each file → message → **Commit** | `git add <file>` then `git commit -m "..."` |
| Send to GitHub | Nothing needed | **Push** | **Publish Branch**, later **Sync Changes** | `git push` (first time: `git push -u origin <name>`) |
| Open a PR | Opens after **Propose changes**, or **Compare & pull request** | On the website | On the website | On the website |
| Bring `main` into your branch | PR → **Update branch** | Terminal: `git pull origin main` | **...** → **Pull, Push** → **Pull from...** → `origin` → `main` | `git pull origin main` |
| Fix a conflict | PR → **Resolve conflicts** | Edit file → tick **Staged** → **Commit** | **Accept ...** → **+** → **Continue** | Edit file → `git add` → `git commit --no-edit` |
| History | **Commits** link on the repo page | **History** (clock) | **Graph** at the bottom of the panel | `git log --oneline` |
| Delete a merged branch | PR → **Delete branch** | Terminal: `git branch -D <name>` | **...** → **Branch** → **Delete Branch...** | `git branch -D <name>` |

<details>
<summary><b>GitHub Desktop</b> (a separate app, if you prefer it)</summary>

| Task | GitHub Desktop |
|---|---|
| Get a repo | File → Clone repository |
| What changed? | Changes tab |
| Update `main` | Current branch: main → Fetch origin → Pull origin |
| New branch | Current branch → New branch |
| Switch branch | Current branch → pick one |
| Save a change | Tick files, write summary → Commit to `<branch>` |
| Send to GitHub | Push origin (first time: Publish branch) |
| Open a PR | Branch → Create pull request |
| Bring `main` into your branch | Branch → Update from main |
| History | History tab |
| Delete a merged branch | Branch → Delete |

</details>

## 14. Forks (when you can't push)

If you're not on a repo's team yet, or you want to suggest a change to someone else's public repo:

1. On the repo page, click **Fork** → **Create fork**. You get a copy under your own account.
2. Clone **your fork**, branch, commit and push as in section 8, 9 or 10. You push to your fork, which you own.
3. On your fork's page, click **Contribute** → **Open pull request**. The PR goes to the original repo's `main`.
4. To get later changes from the original into your fork: **Sync fork** on your fork's page, then `git pull`.

For IHC work, asking an org owner for team access is simpler than forking.

## 15. Rules (short version)

- No real patient, applicant or staff data anywhere in GitHub: not in code, examples, screenshots or logs. Use
  made-up records.
- No passwords, API keys or service-account files. If one gets committed by mistake, tell an org owner right away.
- Always work on a branch and open a pull request. Someone else reviews before anything is merged. GitHub doesn't
  always stop you from skipping this, so it's on you.
- Pull `main` before you start, keep PRs small, and delete branches after merging.
- Before you leave a role or project, update the repo's `HANDOFF.md` so the next person can pick it up.

The full rules are in [`CONTRIBUTING.md`](https://github.com/InternationalHealthCollective/Onboarding/blob/main/CONTRIBUTING.md)
in the Onboarding repo.

## 16. Where to get help

- Stuck or unsure? Ask in your team's channel, or ask an org owner. Contact: _fill in_.
- Lost track of where you are? Run `git status`. It usually says what to do next.
- GitHub's beginner docs: docs.github.com → "Get started". Git's own book (free): git-scm.com/book.
