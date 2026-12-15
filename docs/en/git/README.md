# Git Path Index

This index shows the approved Git content plan in learning order, from beginner to professional. Lessons will be added gradually, and each topic will become a link when its lesson is complete.

[Home](../../../README.md) · [GitHub index](../github/README.md) · [الفهرس العربي](../../ar/git/README.md)

## 1. Basics

1. [Installation and configuration — `git config`](01-installation-and-configuration.md)
2. [Creating a repository — `git init`](02-creating-a-repository.md)
3. [Cloning a repository — `git clone`](03-cloning-a-repository.md)
4. [Checking file status — `git status`](04-checking-file-status.md)
5. [Staging files — `git add`](05-staging-files.md)
6. [Saving changes — `git commit`](06-saving-changes.md)
7. [Commit messages and Conventional Commits](07-commit-messages.md)
8. [Viewing differences — `git diff`](08-viewing-differences.md)
9. [Viewing history — `git log`](09-viewing-history.md)
10. [Viewing a commit or file — `git show`](10-viewing-a-commit-or-file.md)
11. [Ignoring files — `.gitignore`](11-ignoring-files.md)
12. [Removing and moving files — `git rm` and `git mv`](12-removing-and-moving-files.md)

## 2. Branches and merging

13. [Creating and switching branches — `git branch` and `git switch`](13-creating-and-switching-branches.md)
14. [Merging branches — `git merge`](14-merging-branches.md)
15. [Resolving merge conflicts](15-resolving-merge-conflicts.md)
16. [Rebasing history — `git rebase`](16-rebasing-history.md)
17. [Interactive rebase](17-interactive-rebase.md)
18. [Cherry-picking a commit — `git cherry-pick`](18-cherry-picking-a-commit.md)
19. [Working with multiple worktrees — `git worktree`](19-working-with-multiple-worktrees.md)
20. [Stashing work in progress — `git stash`](20-stashing-work-in-progress.md)
21. [Restoring stashed work — `git stash pop/apply`](21-restoring-stashed-work.md)

## 3. Undoing and fixing

22. [Unstaging a file — `git restore --staged`](22-unstaging-a-file.md)
23. [Discarding file changes — `git restore`](23-discarding-file-changes.md)
24. [Amending the last commit — `git commit --amend`](24-amending-the-last-commit.md)
25. [Soft reset — `git reset --soft`](25-soft-reset.md)
26. [Mixed reset — `git reset --mixed`](26-mixed-reset.md)
27. [Hard reset — `git reset --hard`](27-hard-reset.md)
28. [Reverting a published commit — `git revert`](28-reverting-a-published-commit.md)
29. [Recovering lost commits — `git reflog`](29-recovering-lost-commits.md)
30. [Cleaning untracked files — `git clean`](30-cleaning-untracked-files.md)
31. [Finding the commit that introduced a bug — `git bisect`](31-finding-the-commit-that-introduced-a-bug.md)
32. [Seeing who last changed each line — `git blame`](32-seeing-who-last-changed-each-line.md)

## 4. Remote repositories

33. [Connecting a remote — `git remote`](33-connecting-a-remote.md)
34. [Fetching without merging — `git fetch`](34-fetching-without-merging.md)
35. [Pulling updates — `git pull`](35-pulling-updates.md)
36. [Pushing changes — `git push`](36-pushing-changes.md)
37. [Pushing a new branch — `git push -u origin branch`](37-pushing-a-new-branch.md)
38. [Deleting a remote branch](38-deleting-a-remote-branch.md)
39. [Upstream branches](39-upstream-branches.md)
40. [Syncing a fork](40-syncing-a-fork.md)
41. [Safe force push — `git push --force-with-lease`](41-safe-force-push.md)

## 5. Tags and releases

42. [Lightweight tags](42-lightweight-tags.md)
43. [Annotated tags](43-annotated-tags.md)
44. [Pushing tags](44-pushing-tags.md)
45. [Deleting tags locally and remotely](45-deleting-tags-locally-and-remotely.md)
46. [Semantic Versioning](46-semantic-versioning.md)
47. [Describing a commit relative to a tag — `git describe`](47-describing-a-commit-relative-to-a-tag.md)

## 6. Searching and inspecting

48. [Searching code — `git grep`](48-searching-code.md)
49. [Searching history — `git log -S` and `git log -G`](49-searching-history.md)
50. [History of a specific file](50-history-of-a-specific-file.md)
51. [Comparing branches or commits](51-comparing-branches-or-commits.md)
52. [Viewing the branch graph](52-viewing-the-branch-graph.md)
53. [Change statistics — `git diff --stat`](53-change-statistics.md)
54. [Checking repository integrity — `git fsck`](54-checking-repository-integrity.md)

## 7. Project configuration

55. [File attributes — `.gitattributes`](55-file-attributes.md)
56. [Line endings: LF and CRLF](56-line-endings.md)
57. [Git hooks](57-git-hooks.md)
58. [Commit message templates](58-commit-message-templates.md)
59. [Git aliases](59-git-aliases.md)
60. [Directory-specific configuration — conditional includes](60-directory-specific-configuration.md)
61. [Signing commits and tags](61-signing-commits-and-tags.md)
62. [SSH keys](62-ssh-keys.md)
63. [Credential helpers](63-credential-helpers.md)

## 8. Large files and composite projects

64. [Git LFS](64-git-lfs.md)
65. [Submodules](65-submodules.md)
66. [Subtree](66-subtree.md)
67. [Sparse checkout](67-sparse-checkout.md)
68. [Partial clone](68-partial-clone.md)
69. [Shallow clone](69-shallow-clone.md)
70. [Bare repositories](70-bare-repositories.md)

## 9. Advanced history

71. [Rewriting history](71-rewriting-history.md)
72. [Changing a commit author or date](72-changing-a-commit-author-or-date.md)
73. [Squashing commits](73-squashing-commits.md)
74. [Splitting a large commit](74-splitting-a-large-commit.md)
75. [Removing a sensitive file from all history — `git filter-repo`](75-removing-a-sensitive-file-from-all-history.md)
76. [Replacing a commit temporarily — `git replace`](76-replacing-a-commit-temporarily.md)
77. [Commit notes — `git notes`](77-commit-notes.md)
78. [Bundling and transferring a repository — `git bundle`](78-bundling-and-transferring-a-repository.md)
79. [Archiving a project snapshot — `git archive`](79-archiving-a-project-snapshot.md)
80. [Repository maintenance — `git gc` and `git prune`](80-repository-maintenance.md)

## 10. Professional workflows

81. [Git Flow](81-git-flow.md)
82. [GitHub Flow](82-github-flow.md)
83. [Trunk-based development](83-trunk-based-development.md)
84. [Feature branches](84-feature-branches.md)
85. [Release branches](85-release-branches.md)
86. [Hotfix branches](86-hotfix-branches.md)
87. [Atomic commits](87-atomic-commits.md)
88. [Conventional Commits](88-conventional-commits.md)
89. [Reviewing changes before committing](89-reviewing-changes-before-committing.md)
90. [Never committing secrets](90-never-committing-secrets.md)

---

[Home](../../../README.md) · [Next in the plan: GitHub index](../github/README.md)
