# الدرس 33: Connecting a Remote — `git remote`

[English version](../../en/git/33-connecting-a-remote.md)

## ما هو؟

الـRemote هو رابط مسمّى من Repository المحلي عندك إلى نسخة أخرى من نفس Repository، غالبًا على GitHub. الاسم لقب قصير — غالبًا `origin` — حتى لا تكتب URL كاملًا كل مرة تعمل فيها Fetch أو Push.

أمر `git remote` يدير هذه الروابط: عرضها، وإضافة رابط جديد، وإعادة تسميته، وتغيير URL، وحذفه.

عندما تعمل Clone لـRepository (الدرس 3)، ينشئ Git الـRemote المسمى `origin` تلقائيًا. وتضيف Remote بنفسك عندما بدأت محليًا بـ`git init` ثم أنشأت لاحقًا Repository فارغًا على GitHub، أو عندما تحتاج رابطًا ثانيًا — مثلًا إلى المشروع الأصلي الذي عملت له Fork (الدرس 40).

```mermaid
flowchart LR
    A["Repository محلي"] -->|"origin<br/>https://github.com/username/repository.git"| B["Remote Repository<br/>على GitHub"]
    A -.->|"upstream (Remote ثانٍ اختياري)"| C["المشروع الأصلي"]
```

## لماذا تحتاجه؟

- لنشر مشروع بدأته على جهازك: أنشئ Repository فارغًا على GitHub، واربطه باسم `origin`، ثم اعمل Push (الدرس 36).
- للتحقق من أين سيجلب Repository عندك وإلى أين سيدفع قبل المزامنة (Sync) — فـURL خاطئ يعني Push إلى مكان خاطئ.
- لإصلاح الرابط بعد إعادة تسمية Repository أو نقله على GitHub، بدل عمل Clone من جديد.
- لربط Remote ثانٍ، مثل `upstream` لـFork، دون المساس بـ`origin`.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: اعرض الـRemotes الحالية

```bash
git remote -v
```

في مشروع جديد بـ`git init` لا يطبع هذا شيئًا — لا يوجد Remote بعد. وفي مشروع عملت له Clone سترى سطرين:

```text
origin  https://github.com/username/repository.git (fetch)
origin  https://github.com/username/repository.git (push)
```

سطر هو URL الذي يجلب منه Git، والآخر هو URL الذي يدفع إليه. وهما عادة نفس URL.

### الخطوة 2: أضف Remote

أنشئ Repository فارغًا على GitHub أولًا (دون README، حتى يكون أول Push نظيفًا)، وانسخ URL الخاص به، ثم اربطه:

```bash
git remote add origin https://github.com/username/repository.git
```

إضافة Remote تحفظ الرابط في إعداداتك المحلية (Configuration) فقط. لا يُرفع شيء ولا يُنزَّل شيء بعد.

### الخطوة 3: تحقق من الرابط

```bash
git remote -v
git remote show origin
```

أمر `git remote show origin` يطبع تفاصيل أكثر: URLَي Fetch وPush، وDefault Branch للـRemote (`HEAD branch`)، وأي Remote Branches تتم متابعتها (Tracking)، وأي Local Branch يسحب من أي Remote Branch ويدفع إليه. وانتبه: هذا الأمر يتصل بالـRemote، فيحتاج اتصالًا بالشبكة (Network) عندما يكون URL على GitHub.

### الخطوة 4: غيّر URL عندما ينتقل Repository

إذا أُعيدت تسمية Repository أو نُقل على GitHub، حدّث URL المحفوظ بدل عمل Clone من جديد:

```bash
git remote set-url origin https://github.com/username/new-name.git
git remote get-url origin
```

### الخطوة 5: أعد تسمية Remote أو احذفه

```bash
git remote rename origin upstream
git remote remove upstream
```

إعادة التسمية تحدّث أيضًا إعدادات Tracking للـBranches التي كانت تشير إلى الاسم القديم. وحذف Remote يحذف الرابط وRemote-tracking Branches الخاصة به فقط (مثل `origin/main`) — أما Local Branches وCommits عندك فلا تُمس.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git remote` | عرض أسماء الـRemotes فقط |
| `git remote -v` | عرض الـRemotes مع URLَي Fetch وPush |
| `git remote add origin <url>` | ربط Remote جديد باسم `origin` |
| `git remote show origin` | عرض تفاصيل Remote واحد، بما فيها Branches المتابَعة (Tracked) |
| `git remote set-url origin <new-url>` | تغيير URL لـRemote موجود |
| `git remote get-url origin` | طباعة URL المحفوظ لـRemote |
| `git remote rename origin upstream` | إعادة تسمية Remote وتحديث Branch Tracking |
| `git remote remove origin` | حذف الرابط (العمل المحلي لا يُحذف) |

## أخطاء شائعة (Common Mistakes)

- **إضافة Remote موجود أصلًا:** يفشل `git remote add origin ...` برسالة `error: remote origin already exists.` تحقق بـ`git remote -v` أولًا؛ ولتغيير العنوان استخدم `git remote set-url` بدلًا من ذلك.
- **توقّع أن `git remote add` يرفع أو ينزّل:** هو يحفظ الرابط فقط. ما زلت تحتاج `git push` للنشر و`git fetch` أو `git pull` للاستقبال.
- **لصق URL المتصفح لصفحة ملف أو Branch:** استخدم Repository URL من زر **Code** الأخضر على GitHub، وينتهي بـ`.git`.
- **الخلط بين اسم Remote وBranch:** ‏`origin` هو الرابط؛ أما `origin/main` فهو Remote-tracking Branch — سجلك المحلي لمكان `main` على ذلك Remote عند آخر Fetch.
- **حذف Remote خوفًا من فقدان العمل:** أمر `git remote remove` لا يحذف Local Commits أبدًا. هو ينسى العنوان فقط.

## تمرين (Exercise)

1. في مشروع تجريبي أنشأته بـ`git init`، شغّل `git remote -v` وتأكد أنه لا يطبع شيئًا.
2. أنشئ Repository فارغًا على GitHub (أو استخدم مجلدًا محليًا ثانيًا كـURL، مثلًا `git remote add origin ../backup.git`)، وأضفه باسم `origin`، وتحقق بـ`git remote -v` و`git remote show origin`.
3. أضف Remote ثانيًا باسم `backup` بنفس URL، واعرض الـRemotes، ثم احذف `backup`.
4. أعد تسمية `origin` إلى `upstream`، وتحقق بـ`git remote -v`، ثم أعد تسميته إلى `origin`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-remote](https://git-scm.com/docs/git-remote)
- [Pro Git: Working with Remotes](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes)

---

[السابق: رؤية من غيّر كل سطر أخيرًا — `git blame`](32-seeing-who-last-changed-each-line.md) · [فهرس مسار Git](README.md) · [التالي: جلب التحديثات دون Merge — `git fetch`](34-fetching-without-merging.md)
