## **Objective(s):**
1. To understand the basic concepts of Git and GitHub.
2. To create and initialize a Git repository for a project.
3. To create a README file describing the student's learning journey.
4. To perform Git operations such as adding and committing changes.
5. To push the local repository to GitHub.

## **Outcome**
After completing this practical, students will be able to:
1. Create and initialize a local Git repository.
2. Track project files using Git.
3. Write a README file to document their learning journey.
4. Commit changes to a local repository.
5. Create a GitHub repository and push local changes to it.

## **Problem Statement:**
Create a Git repository, add a README with a description of your learning journey, commit changes, and push it to GitHub.

## **Background Study:**

### 1. Introduction to Version Control System (VCS)

A Version Control System (VCS) is a tool that records changes made to files over time. It allows developers to track modifications, restore earlier versions, and collaborate with other developers.

For example, while developing a project, a student may:
- Create a file.
- Modify the file several times.
- Add new features.
- Need to check an earlier version.

A version control system helps manage these changes systematically.

### 2. Introduction to Git

Git is a distributed version control system used to track changes in source code and other files.

Important features of Git:
- Tracks changes made to files.
- Maintains the history of project modifications.
- Allows users to create commits.
- Supports branching and merging.
- Enables collaboration among developers.

Git is installed and used on the local computer.

### 3. Introduction to GitHub

GitHub is an online platform used to host Git repositories. It allows developers to store projects online, share code, and collaborate with others.

**Difference between Git and GitHub:**

| Git | GitHub |
|---|---|
| Version control system | Online platform for hosting Git repositories |
| Works on a local computer | Provides remote repository hosting |
| Tracks changes and maintains commit history | Stores and shares repositories online |
| Used through commands or graphical tools | Accessed through a web browser or Git tools |

### 4. Important Git Terminologies

| Term | Description |
|---|---|
| Repository | A directory where Git tracks project files and their changes |
| Working Directory | The folder where users create or modify files |
| Staging Area | An area where changes are prepared before committing |
| Commit | A saved snapshot of staged changes |
| Remote Repository | A repository hosted on a platform such as GitHub |
| Push | Sends local commits to a remote repository |
| Clone | Creates a local copy of an existing remote repository |
| README | A document that explains the project or repository |

### 5. Git Workflow

The basic Git workflow consists of the following steps:

1. Create or modify project files.
2. Add the required files to the staging area.
3. Commit the staged changes.
4. Push the commits to the remote GitHub repository.

Common Git commands:

| Command | Purpose |
|---|---|
| `git --version` | Checks whether Git is installed |
| `git init` | Initializes a new Git repository |
| `git status` | Displays the current repository status |
| `git add .` | Adds changes to the staging area |
| `git commit -m "message"` | Saves staged changes as a commit |
| `git log` | Displays commit history |
| `git remote add origin URL` | Connects a remote repository |
| `git push -u origin main` | Pushes the local main branch to GitHub |

### 6. README File

A README file provides information about a repository. It is generally written in Markdown and named `README.md`.

For this practical, the README file should describe the student's learning journey.

It may include:
- Student introduction.
- Course or subject information.
- Topics learned.
- Practical activities completed.
- Skills developed.
- Future learning goals.

Example:

```markdown
# My Learning Journey

## Introduction
Hello! I am a student learning Python
Programming and Full Stack Development.

## About This Repository
This repository contains my learning
activities and practical work.

## Topics I Am Learning
- Python Programming
- Git and GitHub
- HTML, CSS and JavaScript
- Flask and Django

## My Learning Journey
I am using this repository to document
my progress, practice programming, and
maintain my practical work.

## Future Goals
I want to improve my programming skills
and develop full-stack applications.
```

### 7. GitHub Repository

A GitHub repository stores project files and their version history online.

To complete this practical:
1. Sign in to GitHub.
2. Create a new repository.
3. Provide a repository name.
4. Create the repository.
5. Copy its HTTPS repository URL.
6. Connect the local Git repository to GitHub.
7. Push the local commits to GitHub.

## **Algorithm**

1. Start the practical.
2. Check whether Git is installed using `git --version`.
3. Configure the Git username and email if they are not already configured.
4. Create a new project folder.
5. Open the terminal inside the project folder.
6. Initialize a Git repository using `git init`.
7. Create a `README.md` file.
8. Add a description of the student's learning journey to the README file.
9. Check the repository status using `git status`.
10. Add the README file to the staging area using `git add README.md`.
11. Commit the changes using `git commit -m "Add learning journey README"`.
12. Create a new repository on GitHub.
13. Copy the HTTPS URL of the GitHub repository.
14. Connect the local repository to GitHub using `git remote add origin`.
15. Set the branch name to `main` using `git branch -M main`.
16. Push the local repository to GitHub using `git push -u origin main`.
17. Open the GitHub repository in a browser and verify that the README file is available.
18. Stop the practical.

## **Code**

This practical does not require a Python program. It uses Git commands to create and manage a repository.

### Step 1: Check Git Installation

Open the terminal and execute:

```bash
git --version
```

Example output:

```text
git version 2.x.x
```

The version number may differ depending on the installed Git version.

### Step 2: Configure Git

Configure the username and email address that should appear in commit information.

```bash
git config --global user.name "Your Name"

git config --global user.email "your-email@example.com"
```

Verify the configuration:

```bash
git config --global --list
```

Replace the example name and email with your own details.

### Step 3: Create a Project Folder

Create a folder for the practical and navigate into it.

```bash
mkdir My-Learning-Journey

cd My-Learning-Journey
```

### Step 4: Initialize Git Repository

Execute:

```bash
git init
```

Example output:

```text
Initialized empty Git repository
```

This command initializes Git tracking in the current folder.

### Step 5: Create README File

Create a file named `README.md` in the project folder.

You can create it using PyCharm, VS Code, or any text editor.

Add the following content and customize it with your own information:

```markdown
# My Learning Journey

## Introduction
Hello! My name is [Your Name].
I am an engineering student learning
Python Programming and Full Stack Development.

## About This Repository
This repository documents my learning journey,
practical work, and progress throughout the course.

## Topics I Am Learning
- Python Programming
- Git and GitHub
- HTML, CSS and JavaScript
- Flask Framework
- Django Framework
- Database Management

## My Learning Journey
I am learning programming concepts step by step.
I will use this repository to store my practical
work and track my progress.

## Skills I Want to Develop
- Problem-solving
- Programming
- Web development
- Version control

## Future Goals
My goal is to develop practical applications
and improve my full-stack development skills.
```

### Step 6: Check Repository Status

Execute:

```bash
git status
```

The output should show `README.md` as an untracked file.

### Step 7: Add Files to the Staging Area

Execute:

```bash
git add README.md
```

Alternatively, to add all changes in the current project folder:

```bash
git add .
```

Check the status again:

```bash
git status
```

The README file should now appear under changes to be committed.

### Step 8: Commit Changes

Execute:

```bash
git commit -m "Add learning journey README"
```

A commit saves the staged changes in the local Git repository.

To view the commit history:

```bash
git log --oneline
```

### Step 9: Create a Repository on GitHub

1. Open https://github.com/.
2. Sign in to your GitHub account.
3. Click the **New repository** option.
4. Enter the repository name, for example `My-Learning-Journey`.
5. Select Public or Private.
6. Create the repository.

For this practical, create an empty GitHub repository without initializing it with a README, so that it can be connected to the existing local repository.

### Step 10: Connect Local Repository to GitHub

Copy the HTTPS URL of the newly created GitHub repository.

Example URL:

```text
https://github.com/username/My-Learning-Journey.git
```

Execute the following command in the terminal:

```bash
git remote add origin https://github.com/username/My-Learning-Journey.git
```

Replace the example URL with your actual GitHub repository URL.

### Step 11: Rename the Branch to Main

Execute:

```bash
git branch -M main
```

This sets the current branch name to `main`.

### Step 12: Push Changes to GitHub

Execute:

```bash
git push -u origin main
```

This command uploads the local commits to the GitHub repository.

GitHub may ask you to authenticate through a browser or another configured authentication method.

### Step 13: Verify the Repository

1. Open your GitHub repository in a browser.
2. Refresh the repository page.
3. Verify that `README.md` is visible.
4. Open the README file and check its content.
5. Verify that the commit appears in the repository history.

### Expected Result

The GitHub repository should contain the following:

```text
My-Learning-Journey/
│
└── README.md
```

The README should display the student's learning journey, and the commit history should show the uploaded changes.

**Practical completed successfully when the local Git repository is created, the README is committed, and the changes are visible in the GitHub repository.**