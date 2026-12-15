# الدرس 19: Working with Multiple Worktrees — `git worktree`

[English version](../../en/git/19-working-with-multiple-worktrees.md)

## ما هو؟

عادة يكون للـRepository مجلد عمل واحد، والتنقل بين الـBranches يغيّر الملفات في ذلك المجلد. أما `git worktree` فيتيح لـRepository واحد أن يكون له مجلدات عمل عدة في الوقت نفسه، كل منها على Branch مختلف. تتشارك المجلدات كلها الـHistory نفسه وبيانات `.git` نفسها؛ وتختلف فقط الملفات المُخرجة (Checked Out) والـBranch الحالي.

```mermaid
flowchart LR
    R["Repository واحد<br/>(History مشترك)"] --> W1["myproject/<br/>branch: main"]
    R --> W2["myproject-hotfix/<br/>branch: hotfix"]
    R --> W3["myproject-review/<br/>branch: feature/login"]
```

## لماذا تحتاجه؟

- لإصلاح خطأ عاجل على `main` بينما يبقى عمل الميزة دون مساس في مجلده الخاص — دون Stash ودون تنقّل.
- لتشغيل Branchَين أو اختبارهما جنبًا إلى جنب، مثل مقارنة السلوك قبل تغيير وبعده.
- لمراجعة Branch زميل في مجلد منفصل دون إزعاج عملك.

## مثال عملي خطوة خطوة (Practical Example)

1. من داخل الـRepository الخاص بك، أضف Worktree لـBranch جديد باسم `hotfix` في مجلد مجاور:

   ```bash
   git worktree add ../myproject-hotfix -b hotfix
   ```

   ```text
   Preparing worktree (new branch 'hotfix')
   HEAD is now at 6456ace feat: base
   ```

   خيار `-b` ينشئ الـBranch. ولإخراج Branch موجود بدلًا من ذلك، سمِّه دون `-b`: `git worktree add ../myproject-review feature/login`.

2. اعرض كل الـWorktrees:

   ```bash
   git worktree list
   ```

   ```text
   /home/you/myproject         6456ace [main]
   /home/you/myproject-hotfix  6456ace [hotfix]
   ```

3. اعمل في المجلد الجديد كالمعتاد. الـCommits المعمولة هناك تخص `hotfix`؛ ومجلدك الأصلي على `main` لا يتأثر:

   ```bash
   cd ../myproject-hotfix
   echo "fix" > fix.txt
   git add fix.txt
   git commit -m "fix: urgent bug"
   ```

4. عندما تنتهي، أزل الـWorktree من الـRepository الرئيسي:

   ```bash
   cd ../myproject
   git worktree remove ../myproject-hotfix
   ```

   إزالة Worktree تحذف مجلده لكن **لا** تحذف الـBranch الخاص به؛ يبقى `hotfix` ويمكن دمجه أو حذفه كالمعتاد.

5. إن حذفت مجلد Worktree يدويًا بدل استخدام `git worktree remove`، يبقى Git يعرضه كـ`prunable`. نظّف السجل القديم بـ:

   ```bash
   git worktree prune
   ```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git worktree add ../folder -b hotfix` | مجلد جديد مع Branch جديد `hotfix` |
| `git worktree add ../folder feature/login` | مجلد جديد مُخرج إلى Branch موجود |
| `git worktree add --detach ../folder <commit>` | مجلد جديد عند Commit، دون Branch |
| `git worktree list` | عرض كل الـWorktrees مع الـBranches الخاصة بها |
| `git worktree remove ../folder` | إزالة Worktree ومجلده (يبقى الـBranch) |
| `git worktree prune` | تنظيف سجلات مجلدات Worktree المحذوفة يدويًا |
| `git worktree lock ../folder` / `git worktree unlock ../folder` | حماية Worktree من الإزالة/التنظيف، وتحريره |
| `git worktree move ../old ../new` | نقل مجلد Worktree إلى مسار جديد |

## أخطاء شائعة (Common Mistakes)

- **إخراج الـBranch نفسه مرتين:** لا يمكن إخراج Branch إلا في Worktree واحد في كل مرة. ومحاولة غير ذلك تفشل برسالة `fatal: 'main' is already used by worktree at '...'`. استخدم Branch مختلفًا، أو `--detach` إن كنت تحتاج النظر إلى Commit فقط.
- **حذف المجلد يدويًا:** يحتفظ الـRepository بسجل قديم ويبقى الـBranch «مستخدمًا» من الـWorktree المفقود. فضّل `git worktree remove`؛ وإن كنت حذفت المجلد أصلًا، شغّل `git worktree prune`.
- **إزالة Worktree فيه تغييرات غير محفوظة في Commit:** يرفض Git برسالة `fatal: '../folder' contains modified or untracked files, use --force to delete it`. اعمل Commit أو Stash للعمل أولًا؛ واستخدم `--force` فقط عندما تكون متأكدًا أن لا شيء لازم.
- **الظن أن كل Worktree نسخة Clone منفصلة:** تتشارك History واحدًا. الـCommit المعمول في Worktree يظهر فورًا في الأخرى (`git log --all`)، وحذف Branch يؤثر عليها كلها.
- **تداخل Worktree داخل المجلد الرئيسي:** ضع الـWorktrees بجانب الـRepository (مثل `../myproject-hotfix`)، لا داخله، حتى لا تظهر الملفات الإضافية كـUntracked في الـWorktree الرئيسي.
- **نسيان أين أنت:** لكل مجلد الـBranch الحالي الخاص به. شغّل `git branch --show-current` عندما تدخل Worktree، كما تفعل بعد التنقل بين الـBranches.

## تمرين (Exercise)

1. في مشروع تجريبي، أضف Worktree باسم `../practice-hotfix` مع Branch جديد `hotfix`.
2. اعمل Commit لإصلاح داخل مجلد hotfix، ثم ارجع إلى المجلد الرئيسي وتأكد أن ملفاته لم تتغير، بينما يُظهر `git log --oneline --all` الـCommit الخاص بـhotfix.
3. جرّب إضافة Worktree آخر لـ`main` واقرأ رفض Git.
4. أزل Worktree الـhotfix بـ`git worktree remove`، ثم تأكد بـ`git branch` أن Branch `hotfix` ما زال موجودًا.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-worktree](https://git-scm.com/docs/git-worktree)

---

[السابق: انتقاء Commit محدد — `git cherry-pick`](18-cherry-picking-a-commit.md) · [فهرس مسار Git](README.md) · [التالي: حفظ العمل مؤقتًا — `git stash`](20-stashing-work-in-progress.md)
