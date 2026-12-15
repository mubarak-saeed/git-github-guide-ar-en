# فهرس مسار Git

هذا الفهرس يعرض خطة مواضيع Git المعتمدة مرتبة تعليميًا من الصفر إلى الاحتراف. الشرح بالعربية، وكل المصطلحات التقنية بالإنجليزية مثل Repository وBranch وCommit وPull Request وMerge وStaging Area؛ وإن كُتب مصطلح بالعربية فيوضع المقابل الإنجليزي بين قوسين بجانبه. ستُضاف الدروس تباعًا، وسيتحول كل موضوع إلى رابط عند اكتمال درسه.

[الصفحة الرئيسية](../../../README.ar.md) · [فهرس GitHub](../github/README.md) · [English index](../../en/git/README.md)

## أولًا: الأساسيات (Basics)

1. [Installation and Configuration — `git config`](01-installation-and-configuration.md)
2. [Creating a Repository — `git init`](02-creating-a-repository.md)
3. [Cloning a Repository — `git clone`](03-cloning-a-repository.md)
4. [Checking File Status — `git status`](04-checking-file-status.md)
5. [Staging Files in the Staging Area — `git add`](05-staging-files.md)
6. [Creating a Commit — `git commit`](06-saving-changes.md)
7. [Commit Messages and Conventional Commits](07-commit-messages.md)
8. [Viewing Differences (Diff) — `git diff`](08-viewing-differences.md)
9. [Viewing History — `git log`](09-viewing-history.md)
10. [Viewing a Commit or File — `git show`](10-viewing-a-commit-or-file.md)
11. [Ignoring Files — `.gitignore`](11-ignoring-files.md)
12. [Removing and Moving Files — `git rm` و`git mv`](12-removing-and-moving-files.md)

## ثانيًا: Branches and Merge

13. [Creating and Switching Branches — `git branch` و`git switch`](13-creating-and-switching-branches.md)
14. [Merging Branches — `git merge`](14-merging-branches.md)
15. [Resolving Merge Conflicts](15-resolving-merge-conflicts.md)
16. [Reordering History with Rebase — `git rebase`](16-rebasing-history.md)
17. [Interactive Rebase](17-interactive-rebase.md)
18. [Cherry-picking a Commit — `git cherry-pick`](18-cherry-picking-a-commit.md)
19. [Working on Multiple Branches with Worktree — `git worktree`](19-working-with-multiple-worktrees.md)
20. [Stashing Work Temporarily — `git stash`](20-stashing-work-in-progress.md)
21. [Restoring a Stash — `git stash pop/apply`](21-restoring-stashed-work.md)

## ثالثًا: التراجع والإصلاح (Undo and Recovery)

22. [Unstaging a File — `git restore --staged`](22-unstaging-a-file.md)
23. [Discarding File Changes — `git restore`](23-discarding-file-changes.md)
24. [Amending the Latest Commit — `git commit --amend`](24-amending-the-last-commit.md)
25. [Undoing a Commit While Keeping Changes — `git reset --soft`](25-soft-reset.md)
26. [Undoing a Commit and Staging — `git reset --mixed`](26-mixed-reset.md)
27. [Undoing a Commit and Changes — `git reset --hard`](27-hard-reset.md)
28. [Reverting a Published Commit — `git revert`](28-reverting-a-published-commit.md)
29. [Recovering Lost Commits — `git reflog`](29-recovering-lost-commits.md)
30. [Cleaning Untracked Files — `git clean`](30-cleaning-untracked-files.md)
31. [Finding the Commit That Caused a Bug — `git bisect`](31-finding-the-commit-that-introduced-a-bug.md)
32. [Finding Who Last Changed Each Line — `git blame`](32-seeing-who-last-changed-each-line.md)

## رابعًا: Remote Repositories

33. [Connecting a Remote Repository — `git remote`](33-connecting-a-remote.md)
34. [Fetching Updates Without Merging — `git fetch`](34-fetching-without-merging.md)
35. [Fetching and Merging Updates — `git pull`](35-pulling-updates.md)
36. [Pushing Changes — `git push`](36-pushing-changes.md)
37. [Pushing a New Branch — `git push -u origin branch`](37-pushing-a-new-branch.md)
38. [Deleting a Remote Branch](38-deleting-a-remote-branch.md)
39. [Tracking Remote Branches — Upstream Branches](39-upstream-branches.md)
40. [Syncing a Fork](40-syncing-a-fork.md)
41. [Safe Force Push — `git push --force-with-lease`](41-safe-force-push.md)

## خامسًا: Tags and Releases

42. [Creating a Lightweight Tag](42-lightweight-tags.md)
43. [Creating an Annotated Tag](43-annotated-tags.md)
44. [Pushing Tags](44-pushing-tags.md)
45. [Deleting a Tag Locally and Remotely](45-deleting-tags-locally-and-remotely.md)
46. [Semantic Versioning](46-semantic-versioning.md)
47. [Describing a Commit Relative to a Tag — `git describe`](47-describing-a-commit-relative-to-a-tag.md)

## سادسًا: البحث والفحص (Search and Inspection)

48. [Searching Code — `git grep`](48-searching-code.md)
49. [Searching History — `git log -S` و`git log -G`](49-searching-history.md)
50. [History of a Specific File](50-history-of-a-specific-file.md)
51. [Comparing Branches or Commits](51-comparing-branches-or-commits.md)
52. [Viewing the Branch Graph](52-viewing-the-branch-graph.md)
53. [Change Statistics — `git diff --stat`](53-change-statistics.md)
54. [Checking Repository Integrity — `git fsck`](54-checking-repository-integrity.md)

## سابعًا: إعدادات المشروع (Project Configuration)

55. [File Attributes — `.gitattributes`](55-file-attributes.md)
56. [Line Endings: LF and CRLF](56-line-endings.md)
57. [Git Hooks](57-git-hooks.md)
58. [Commit Message Template](58-commit-message-templates.md)
59. [Git Aliases](59-git-aliases.md)
60. [Directory-specific Configuration — Conditional Includes](60-directory-specific-configuration.md)
61. [Signing Commits and Tags](61-signing-commits-and-tags.md)
62. [SSH Keys](62-ssh-keys.md)
63. [Credential Helpers](63-credential-helpers.md)

## ثامنًا: Large Files and Composite Projects

64. [Git LFS](64-git-lfs.md)
65. [Submodules](65-submodules.md)
66. [Subtree](66-subtree.md)
67. [Sparse Checkout](67-sparse-checkout.md)
68. [Partial Clone](68-partial-clone.md)
69. [Shallow Clone](69-shallow-clone.md)
70. [Bare Repository](70-bare-repositories.md)

## تاسعًا: Advanced History

71. [Rewriting History](71-rewriting-history.md)
72. [Changing the Author or Commit Date](72-changing-a-commit-author-or-date.md)
73. [Squashing Multiple Commits — Squash](73-squashing-commits.md)
74. [Splitting a Large Commit](74-splitting-a-large-commit.md)
75. [Removing a Sensitive File from All History — `git filter-repo`](75-removing-a-sensitive-file-from-all-history.md)
76. [Temporarily Replacing a Commit — `git replace`](76-replacing-a-commit-temporarily.md)
77. [Commit Notes — `git notes`](77-commit-notes.md)
78. [Bundling and Transferring a Repository — `git bundle`](78-bundling-and-transferring-a-repository.md)
79. [Archiving a Project Snapshot — `git archive`](79-archiving-a-project-snapshot.md)
80. [Repository Maintenance and Cleanup — `git gc` و`git prune`](80-repository-maintenance.md)

## عاشرًا: سير العمل الاحترافي (Professional Workflows)

81. [Git Flow](81-git-flow.md)
82. [GitHub Flow](82-github-flow.md)
83. [Trunk-Based Development](83-trunk-based-development.md)
84. [Feature Branches](84-feature-branches.md)
85. [Release Branches](85-release-branches.md)
86. [Hotfix Branches](86-hotfix-branches.md)
87. [Atomic Commits](87-atomic-commits.md)
88. [Conventional Commits](88-conventional-commits.md)
89. [Reviewing Staged Changes Before a Commit](89-reviewing-changes-before-committing.md)
90. [Never Pushing Secrets](90-never-committing-secrets.md)

---

[الصفحة الرئيسية](../../../README.ar.md) · [التالي في الخطة: فهرس GitHub](../github/README.md)
