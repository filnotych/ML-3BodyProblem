# ML - 3 Body Problem project data 
***

The data for this project can be found in this Drive folder : 

[Drive](https://drive.google.com/drive/folders/1CXuuwKsHnQWA9cYOaXarJpMj-fcfZxSj?usp=sharing)

This project aims to build a classifier for determining the outcome of a 3 body black hole scattering event. In the dataset you will find the initial conditions and the outcome of 2e5 simulations. If the project goes well there will be more datasets to analyze of similar simulations

## Project organisation

### Branch structure

Branches are organised according to tasks rather than individual
contributors.

| Branch | Purpose |
| --- | --- |
| `main` | Stable and integrated version of the project |
| `feature/preprocessing` | Data exploration, preprocessing, normalisation and dataset preparation |
| `feature/model` | Neural network architecture, training, testing and Jupyter notebook development |
| `feature/evaluation` | Performance evaluation, model comparison and physical interpretation |

Multiple contributors can work on the same branch provided that they editing the same files simultaneously.

### Git Command Reference

| Command | Description |
| --- | --- |
| `git status` | Check the current branch and working tree |
| `git branch` | List local branches |
| `git branch -a` | List local and remote-tracking branches |
| `git branch -vv` | Show branches and their upstream branches |
| `git switch branch-name` | Switch to an existing branch |
| `git switch -c branch-name` | Create and switch to a new branch |
| `git fetch origin` | Retrieve remote repository information |
| `git pull --ff-only` | Update the current branch without creating a merge commit |
| `git merge origin/main` | Incorporate remote main into the current branch |
| `git diff` | Inspect unstaged tracked changes |
| `git diff --staged` | Inspect staged changes |
| `git add filename` | Stage a specific file |
| `git restore --staged filename` | Unstage a file without deleting changes |
| `git commit -m "message"` | Record staged changes locally |
| `git push` | Upload local commits |
| `git stash push -u` | Temporarily store modified and untracked files |
| `git stash list` | List stored stashes |
| `git stash apply` | Restore a stash without deleting it |
| `git stash pop` | Restore and remove a stash if successful |
| `git log --oneline -10` | Display the latest ten commits |
| `git log --all --oneline --graph --decorate` | Visualise the complete branch history |
| `git remote -v` | Display the remote repository URLs |
| `git merge --abort` | Cancel an ongoing merge |

### Repository Setup

Clone the shared repository:

```bash
git clone https://github.com/filnotych/ML-3BodyProblem.git
cd ML-3BodyProblem
```

Configure your Git identity for this repository:

```bash
git config --local user.name "Your Name"
git config --local user.email "your-email@example.com"
```

Verify the repository configuration:

```bash
git remote -v
git status
git branch -a
```

All contributors must clone the existing repository rather
than initialise independent Git repositories using `git init`.

### Development Workflow

All development should take place on the relevant feature branch.
The `main` branch should contain a stable and integrated version
of the project.

#### 1. Check the current repository status

Before starting work, check the current branch and any
uncommitted changes:

```bash
git status
git branch
```

#### 2. Switch to the relevant feature branch

```bash
git switch feature/model
```

Replace `feature/model` with the branch corresponding to
your task.

Available development branches:

- `feature/preprocessing`
- `feature/model`
- `feature/evaluation`

If the branch does not yet exist locally, run:

```bash
git fetch origin
git switch --track origin/feature/model
```

#### 3. Synchronise with GitHub

Retrieve the latest changes from the remote feature branch:

```bash
git pull --ff-only
```

To incorporate changes that have already been merged into
`main`, run:

```bash
git fetch origin
git merge origin/main
```

Perform these operations with a clean working tree.

#### 4. Implement and test changes

Work on the files corresponding to your assigned task.
Test the implementation locally before committing changes.

Inspect the modified files:

```bash
git status
git diff
```

Contributors working on the same branch should coordinate
file ownership and avoid editing the same files simultaneously,
particularly Jupyter notebooks.

#### 5. Stage and commit changes

Stage the specific files that you have modified:

```bash
git add path/to/file.py
```

Multiple files can be staged together:

```bash
git add model.py training.py
```

Inspect the staged changes:

```bash
git diff --staged
```

Create a commit with a descriptive message:

```bash
git commit -m "Implement neural network training loop"
```

Commits should represent small, meaningful contributions.

#### 6. Synchronise and push changes

Before pushing, check whether another contributor has updated
the remote branch:

```bash
git fetch origin
git status
```

Incorporate any remote changes:

```bash
git merge @{u}
```

The `@{u}` notation refers to the upstream branch associated
with the current local branch.

Resolve any merge conflicts and test the code before pushing.

```bash
git push
```

Do not force-push to shared branches.

#### 7. Create a Pull Request

When a contribution is complete:

1. Push the latest changes to the feature branch.
2. Open the repository on GitHub.
3. Navigate to Pull requests.
4. Create a new pull request.
5. Select `main` as the base branch.
6. Select the relevant feature branch as the compare branch.
7. Describe the implementation and testing performed.
8. Request a review from another contributor.
9. Merge after approval and testing.

If the contribution corresponds to a GitHub Issue, include
the following in the pull request description:

```text
Closes #ISSUE_NUMBER
```

Replace `ISSUE_NUMBER` with the actual issue number.

Do not delete a shared feature branch while another
contributor is still actively working on it.

#### 8. Synchronise after merging a Pull Request

Update the local main branch:

```bash
git switch main
git pull --ff-only origin main
```

Return to your development branch:

```bash
git switch feature/model
git pull --ff-only
git merge main
git push
```

This allows contributors to continue developing their own
components using the latest integrated version of the project.

### Creating New Branches

Branches should be named according to their purpose rather
than the name of the contributor.

To create a new feature branch from the latest version of main:

```bash
git switch main
git pull --ff-only origin main
git switch -c feature/new-task
git push -u origin feature/new-task
```

Examples of additional branches:

- `feature/hyperparameter-tuning`
- `feature/feature-engineering`
- `feature/class-imbalance`
- `feature/baseline-classifier`
- `fix/data-loading`
- `docs/report`

To retrieve a branch created by another contributor:

```bash
git fetch origin
git switch --track origin/feature/new-task
```

Only one contributor needs to create and publish a new branch.
Other contributors can retrieve the existing remote branch.

### Managing Uncommitted Changes

If unfinished work needs to be temporarily saved before
switching branches, use Git stash.

Check the current changes:

```bash
git status
```

Temporarily store modified and untracked files:

```bash
git stash push -u -m "Description of unfinished work"
```

Switch to another branch:

```bash
git switch main
```

After completing the other task, return to the original branch:

```bash
git switch feature/model
git pull --ff-only
```

View available stashes:

```bash
git stash list
```

Inspect a stash:

```bash
git stash show --stat "stash@{0}"
```

Restore the unfinished work:

```bash
git stash apply "stash@{0}"
```

After verifying that the changes have been restored correctly,
remove the corresponding stash:

```bash
git stash drop "stash@{0}"
```

Stashes are stored locally and are not uploaded to GitHub.
Use commits for long-term preservation of development progress.

### Resolving Merge Conflicts

Merge conflicts can occur when multiple contributors modify
the same parts of a file.

If a merge results in conflicts, inspect the repository:

```bash
git status
git diff
```

Open the conflicting files in VS Code and manually resolve
the differences.

After resolving the conflicts, stage the corrected files:

```bash
git add path/to/resolved_file.py
```

Complete the merge:

```bash
git commit
```

Test the implementation before pushing:

```bash
git push
```

If a merge cannot be resolved safely, cancel the ongoing merge:

```bash
git merge --abort
```

Do not overwrite another contributor's changes without
discussing the implementation with them.

Avoid force-pushing to main or shared feature branches.

### Project Management

The current development tasks and milestones are tracked in
`To_Do_List.txt`.

GitHub Issues and Pull Requests may be used to assign tasks,
discuss implementations and review completed contributions.

## Datasets and physical parameters

The information in the dataset are divided as follows:
- **Columns 0-14** initial conditions of the simulation .
- **Columns 15-18** : Labels that indicate how the simulation ended


### Initial conditions

0) Simulation label

1) **m1** : Mass of the primary black hole of the original binary (the more massive one) in solar masses units
2) **m2** : Mass of the secondary black hole of the original binary (the least  massive one) in solar masses units

3) **m3** : Mass of the incoming single black hole black hole  in solar masses units


4) **a_pc** : Semi-major axis of the binary at the start of the simulation, in parsecs

5) **e** : Binary Eccentricity at the start of the simulation

6) **b_pc** : Impact parameter of the **m3** black hole in parsec (minimum distance of the straight line trajectory of **m3** to the center of mass of the binary)
   
7) **b_max_pc** : Auxiliary parameter that describes the maximum impact parameter for this binary in parsecs. This value is used during the simulation to sample **b** in a distribution \[0,**b_max**\]. This is a redundant parameter so you can decide whether to include it or not in the input data.


8) **phi** : Spherical angular coordinate for the initial position of **m3**   in radiandts, look at the image below.

9) **theta** :  Spherical angular coordinate for the initial position of **m3** in radiandts, look at the image below.

10) **psi**  : Spherical angular coordinate for the initial position of **m3** in radiandts, look at the image below.

 ![encounter parameters](image.png)

11) **f** Phase of the binary at the start of the simulation in radiants

12) **v** Relative velocity of the single black hole w.r.t the binary in km/s 

13) **Ecc_anomaly** Auxiliary parameter used to sample the phase of the binary. The same reasoning given for **b_max** applies.

14) **t_coal** time the binary would take to coalesce due to the emission of gravitational waves without any external interactions in years. This is also technically a redundant parameter

### Outcome label
15) **OUTCOME** is the label of the outcome of the interaction after simulating the systems for (a maximum of) 1e5 years. Predicting this label will be the main focus for this project. The labels mean:

    0 = fly-by : The binary remains intact after the encounter
    
    1=  Exchange 2-3 : **m3** has kicked **m2** out of the system and now forms a binary with **m1** 

    2=  Exchange 1-3 : **m3** has kicked **m1** out of the system and now forms a binary with **m2** 

    3=  Ionization : No binary exists at the end of the simulation, **m3** has destroyed the binary. 

    
### Extra Outcome labels
Not the main focus of the project but could be added as training objectives if you complete the main project quickly

16) **MERGE** Does this binary merge?

    0 =  No

    1 =  Yes, within the 1e5 years of the simulation

    2 = Yes, within an Hubble time (13.8e9 years)

17) **2gBBH** Does the simulation lead to a 2nd generation black hole (two components merge within the simulation time and the 3rd object remains to form a new binary with the merger remanent )? 

    0 = No

    1 = Yes

18) **TRIPLE** Is the simulation still going on after 1e5 years? (meaning that the 3 bodies are still gravitationally bounded together in a 3 body interaction)

    0= No

    1=  Yes


Useful insights for what these parameters mean can be found at [ 
10.1086/160956](https://ui.adsabs.harvard.edu/abs/1983ApJ...268..319H/abstract) and [2105.12757](https://arxiv.org/abs/2105.12757)
