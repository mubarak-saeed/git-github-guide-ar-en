# الدرس 35: Pulling Updates — `git pull`

[English version](../../en/git/35-pulling-updates.md)

## ما هو؟

أمر `git pull` يجعل Branch الحالي عندك محدّثًا مع نظيره على Remote في خطوة واحدة. وهو بالضبط عمليتان مجتمعتان:

1. `git fetch` — تنزيل Commits الجديدة (الدرس السابق).
2. دمجها (Integrate) في Branch الحالي عندك — بـMerge، أو بـRebase إذا طلبت ذلك.

إذا لم يكن عند Branch عندك Commits محلية جديدة، فالدمج يكون **Fast-forward**: يحرّك Git مؤشر Branch عندك إلى الأمام ببساطة إلى Commit المنزَّل، دون Merge Commit ودون Conflicts.

```mermaid
flowchart LR
    A["Remote main"] -->|"1. git fetch"| B["origin/main"]
    B -->|"2. Merge أو Rebase<br/>في Branch عندك"| C["main عندك<br/>محدّث"]
```

## لماذا تحتاجه؟

- لبدء يومك بأحدث عمل لزملائك قبل أن تبني فوقه.
- لدمج تغييرات Remote بعد Push مرفوض (Rejected) (الدرس 36) — اعمل Pull أولًا، ثم Push من جديد.
- لتحديث Branch قبل فتح Pull Request أو تحديثه، حتى يُدمج بنظافة.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: اعمل Pull ومجلد عملك نظيف

اعمل Commit لعملك أو Stash له أولًا، ثم:

```bash
git pull
```

عندما تكون متأخرًا فقط، تكون النتيجة Fast-forward:

```text
Updating 471c9e8..0dd6668
Fast-forward
 app.txt | 1 +
 1 file changed, 1 insertion(+)
```

ملفاتك تحتوي الآن العمل الجديد، و`git status -sb` لا يعرض أي عدّ Ahead/Behind.

### الخطوة 2: عندما يكون عند الطرفين Commits جديدة

إذا عملت Commit محليًا **ودفع** زميل أيضًا، فقد **تباعد** (Diverged) الـBranchين. وGit الحديث يرفض تخمين كيفية جمعهما:

```text
fatal: Need to specify how to reconcile divergent branches.
```

اختر إحدى الاستراتيجيتين صراحة:

```bash
git pull --no-rebase   # merge: keeps both histories, adds a merge commit
git pull --rebase      # rebase: replays your commits on top of the remote ones
```

Merge هو الافتراضي الأكثر أمانًا للـBranches المشتركة؛ وRebase يبقي History في خط مستقيم وهو شائع لFeature Branch الخاص بك. وفي الحالتين، إذا تغيّرت نفس الأسطر في الطرفين تحل Conflict كما في درس Merge Conflicts بالضبط، ثم تتابع.

### الخطوة 3: حدّد الافتراضي عندك مرة واحدة

حتى يتوقف `git pull` وحده عن السؤال، احفظ اختيارك:

```bash
git config --global pull.rebase false   # always merge
# or
git config --global pull.rebase true    # always rebase
```

وخيار ثالث، `git config --global pull.ff only`، يسمح بـFast-forwards فقط ويتوقف بخطأ عندما يتباعد الـBranchين — مفيد إذا فضّلت أن تقرر حالة بحالة.

### سحب Branch محدد (Pulling a Specific Branch)

```bash
git pull origin main
```

هذا يجلب `main` من `origin` ويدمجه في Branch الذي تقف عليه حاليًا. أما `git pull` وحده فيستخدم Upstream Branch المُعدّ لBranch الحالي عندك (الدرس 39).

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git pull` | Fetch ودمج Upstream Branch في Branch الحالي |
| `git pull origin main` | Fetch لـ`main` من `origin` ودمجه في Branch الحالي |
| `git pull --no-rebase` | الدمج بـMerge Commit عندما يتباعد الـBranchين |
| `git pull --rebase` | إعادة تشغيل Local Commits فوق Remote Commits |
| `git pull --ff-only` | التحديث فقط إذا كان Fast-forward؛ وإلا التوقف |
| `git config --global pull.rebase false` | جعل Merge استراتيجية Pull الافتراضية |
| `git config --global pull.rebase true` | جعل Rebase استراتيجية Pull الافتراضية |

## أخطاء شائعة (Common Mistakes)

- **عمل Pull مع تغييرات غير ملتزمة (Uncommitted Changes):** قد يرفض Git، أو قد تصطدم التغييرات القادمة بتعديلاتك. اعمل Commit أو Stash أولًا، ثم Pull.
- **عمل Pull وأنت على Branch خاطئ:** Pull يدمج في Branch الذي تقف عليه. تحقق بـ`git branch` أو `git status` قبل Pull، خصوصًا `git pull origin main` وأنت واقف على Feature Branch.
- **المفاجأة برسالة تباعد الـBranchين:** هذا Git يحميك من Merge أو Rebase بالصدفة. اختر `--no-rebase` أو `--rebase`، أو حدّد `pull.rebase` مرة واحدة.
- **عمل Pull بدل Fetch عندما أردت النظر فقط:** إذا كنت في وسط مهمة وتريد فقط رؤية ما هو قادم، استخدم `git fetch` (الدرس السابق) واعمل Pull عندما تكون جاهزًا.
- **توقّع أن Pull يدفع عملك:** Pull يستقبل فقط. Local Commits عندك ما زالت تحتاج `git push` لتصل إلى Remote.

## تمرين (Exercise)

1. باستخدام نسختي Clone من تمرين الدرس السابق، ادفع Commit جديدًا من أول Clone.
2. في ثاني Clone، شغّل `git pull` وتأكد من رسالة Fast-forward والملف المحدّث.
3. الآن اعمل Commit لملفات مختلفة في نسختي Clone، وادفع من الأول، وشغّل `git pull` في الثاني. اقرأ رسالة تباعد الـBranchين، ثم أكمل بـ`git pull --no-rebase`.
4. كرر التباعد وحلّه بـ`git pull --rebase` بدلًا من ذلك. قارن `git log --oneline --graph` بعد كل طريقة.
5. حدّد الافتراضي المفضل عندك بـ`git config --global pull.rebase`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-pull](https://git-scm.com/docs/git-pull)
- [Pro Git: Working with Remotes](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes)

---

[السابق: جلب التحديثات دون Merge — `git fetch`](34-fetching-without-merging.md) · [فهرس مسار Git](README.md) · [التالي: دفع التغييرات — `git push`](36-pushing-changes.md)
