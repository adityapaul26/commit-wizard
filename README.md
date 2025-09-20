# Commit Wizard ✨

A simple Python CLI tool to automatically **stage, commit, and push** changes to your Git repository with ease.  
No more typing long git commands – just run `commitwizard` and you’re done!

---

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/adityapaul26/commit-wizard.git
cd commit-wizard
```
### 2. Install using pipx(recommended)

If you don’t already have pipx, install it:

```bash
sudo apt install pipx -y
pipx ensurepath
```

Now install Commit Wizard globally:

```bash
pipx install .
```

This makes the commitwizard command available from anywhere on your system.

⚠️ Important Note

Commit Wizard only works inside a Git repository.
If you try to run it in a folder that is not a Git repo, it will exit with an error:

```bash
❌ Not a Git repository. Please run inside a Git repo.
```

Make sure your repo is initialized with git init or cloned from GitHub before using this tool.

## 🛠️ Usage

Navigate to any git repository and run:

```bash
commitwizard
```

It will ask you for a commit message.

If you press Enter without typing anything, it will generate a default commit message with a timestamp.

It will then:

Stage all changes (git add .)

Commit the changes

Push them to the current branch

Example:

```bash
$ commitwizard
Enter commit message (press Enter for default):
Added login feature
✅ Changes pushed successfully!
```


## 📜 License

This project is licensed under the MIT License – see the LICENSE
 file for details.

