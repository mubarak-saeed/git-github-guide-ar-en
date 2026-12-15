# الدرس 34: Fetching Without Merging — `git fetch`

[English version](../../en/git/34-fetching-without-merging.md)

## ما هو؟

أمر `git fetch` ينزّل أحدث Commits وBranches من Remote إلى Repository المحلي عندك — **دون أن يمس ملفات العمل (Working Files) أو Branch الحالي**.

ما يحدّثه هو مجموعة Remote-tracking Branches عندك، مثل `origin/main`: سجلك المحلي لمكان Branch المسمى `main` على Remote عند آخر Fetch. وبعد Fetch يمكنك فحص ما هو قادم بالضبط قبل أن تقرر عمل Merge له.

```mermaid
flowchart LR
    A["Remote<br/>main: Commits جديدة"] -->|git fetch| B["origin/main<br/>محدّث محليًا"]
    B -.->|"main وملفاتك<br/>دون تغيير"| C["Local main"]
    B -->|"Merge أو Pull<br/>عندما تكون جاهزًا"| C
```

## لماذا تحتاجه؟

- لترى ما دفعه زملاؤك قبل أن يصل إلى مجلد عملك (Working Directory) — الخطوة الأولى الآمنة في كل مزامنة (Sync).
- لتعرف كم Branch عندك متأخر (Behind) أو متقدم (Ahead): فـ`git status` يعرف Remote كما كان عند آخر Fetch فقط.
- لمراجعة التغييرات القادمة بـ`git log` و`git diff` قبل Merge، حتى تُكتشف المفاجآت مبكرًا.
- لاكتشاف Branches جديدة دفعها آخرون، و— مع `--prune` — لتنظيف سجلات Branches حذفوها.

## مثال عملي خطوة خطوة (Practical Example)

افترض أن زميلًا دفع Commit جديدًا إلى `main` على GitHub بينما كنت تعمل.

### الخطوة 1: تحقق من حالتك قبل Fetch

```bash
git status -sb
```

```text
## main...origin/main
```

يبدو هذا محدّثًا، لكنه يعكس آخر Fetch عندك فقط. فـGit لا يتصل بالـRemote من أجل `git status`.

### الخطوة 2: اعمل Fetch

```bash
git fetch
```

```text
From https://github.com/username/repository
   471c9e8..0dd6668  main       -> origin/main
```

يُقرأ السطر هكذا: Branch المسمى `main` على Remote تحرك من Commit `471c9e8` إلى `0dd6668`، وسجل `origin/main` عندك يشير الآن إلى Commit الجديد. أما `main` عندك وملفاتك فلم يتغيروا إطلاقًا.

### الخطوة 3: اعرف أين تقف

```bash
git status -sb
```

```text
## main...origin/main [behind 1]
```

الآن يستطيع Git أن يقول لك الحقيقة: `main` عندك متأخر Commit واحدًا عن `origin/main`.

### الخطوة 4: افحص العمل القادم

```bash
git log --oneline HEAD..origin/main
git diff HEAD..origin/main
```

الأمر الأول يعرض Commits التي ليست عندك بعد؛ والثاني يعرض تغييراتها مجتمعة. لا يُدمج شيء حتى تقول أنت ذلك — بـ`git merge origin/main`، أو بعمل Pull (الدرس التالي).

### خيارات مفيدة (Useful Options)

اجلب من Remote محدد، أو Branch واحد فقط:

```bash
git fetch origin
git fetch origin main
```

اجلب من كل Remote دفعة واحدة (مفيد مع `origin` + `upstream`):

```bash
git fetch --all
```

احذف Remote-tracking Branches التي حُذف Branch الخاص بها على Remote:

```bash
git fetch --prune
```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git fetch` | تنزيل Commits جديدة من Default Remote، دون Merge لأي شيء |
| `git fetch origin` | Fetch من Remote المسمى `origin` |
| `git fetch origin main` | Fetch لBranch المسمى `main` فقط من `origin` |
| `git fetch --all` | Fetch من كل الـRemotes المُعدّة |
| `git fetch --prune` | حذف سجلات Remote Branches التي لم تعد موجودة أيضًا |
| `git status -sb` | عرض عدّي Ahead/Behind مقابل Upstream Branch |
| `git log --oneline HEAD..origin/main` | عرض Commits القادمة التي ليست عندك بعد |
| `git diff HEAD..origin/main` | عرض التغييرات القادمة قبل Merge |

## أخطاء شائعة (Common Mistakes)

- **الظن أن Fetch يحدّث ملفاتك:** لا يفعل. إذا قال `git status` ‏`behind 1` وبدت ملفاتك قديمة، فهذا متوقع — اعمل Merge أو Pull لتطبيق التغييرات.
- **الثقة بـ`git status` دون Fetch:** ‏"up to date" تعني فقط "محدّث مع ما نزّلته آخر مرة". اعمل Fetch أولًا عندما تكون الإجابة مهمة.
- **الخلط بين `origin/main` و`main`:** ‏`origin/main` سجل للقراءة فقط لا يحرّكه إلا Fetch؛ أنت تعمل Commit على `main`، ولا تعمل أبدًا مباشرة على `origin/main`.
- **قائمة Branches قديمة:** Branches المحذوفة على Remote تبقى ظاهرة في `git branch -r` حتى تشغّل `git fetch --prune` (الدرس 38).
- **عمل Fetch ثم نسيان الدمج (Integrate):** Fetch وحده لا يدخل العمل إلى Branch عندك أبدًا. تكتمل المزامنة فقط بعد Merge أو Rebase أو Pull.

## تمرين (Exercise)

1. اعمل Clone لـRepository تجريبي مرتين، في مجلدين، لمحاكاة زميلين.
2. في أول Clone، اعمل Commit لتغيير وادفعه (Push).
3. في ثاني Clone، شغّل `git status -sb` ولاحظ أنه ما زال يدّعي أنه محدّث. ثم شغّل `git fetch` وتحقق من `git status -sb` من جديد.
4. في ثاني Clone، اعرض Commit القادم بـ`git log --oneline HEAD..origin/main` واعرضه بـ`git diff HEAD..origin/main`. وتأكد أن ملفاتك لم تتغير.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-fetch](https://git-scm.com/docs/git-fetch)
- [Pro Git: Working with Remotes](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes)

---

[السابق: ربط Remote — `git remote`](33-connecting-a-remote.md) · [فهرس مسار Git](README.md) · [التالي: سحب التحديثات — `git pull`](35-pulling-updates.md)
