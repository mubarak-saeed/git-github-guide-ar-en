# الدرس 53: Change Statistics — `git diff --stat`

[English version](../../en/git/53-change-statistics.md)

## ما هو؟

أمر `git diff --stat` يلخّص تغييرًا بدل إظهار كل سطر: صف واحد لكل ملف مع شريط صغير من علامات `+` و`-`، ثم مجموع الملفات المتغيرة والإضافات (Insertions) والحذوف (Deletions). نفس خيار `--stat` يعمل مع `git log` و`git show`، فتستطيع تلخيص Commit واحد أو نطاق كامل.

صيغ مرتبطة تعطي نفس المعلومات بأشكال أخرى: `--shortstat` يطبع سطر المجموع فقط، و`--numstat` يطبع عدّ أسطر مضافة/محذوفة دقيقًا بصيغة قابلة لقراءة الآلة.

```mermaid
flowchart LR
    A["git diff<br/>كل سطر متغيّر"] --> B["git diff --stat<br/>صف لكل ملف + مجموع"]
    B --> C["git diff --shortstat<br/>المجموع فقط"]
    B --> D["git diff --numstat<br/>عدّ دقيق لكل ملف"]
```

## لماذا تحتاجه؟

- لترى حجم تغيير وشكله قبل قراءة Diff الكامل.
- لمراجعة Commit أو Branch بسرعة: أي ملفات، وكم تغيّر (Churn).
- لرصد تغييرات كبيرة غير متوقعة، مثل ملف مُولّد يدخل Commit.

## مثال عملي خطوة خطوة (Practical Example)

افترض أنك عدّلت `src/app.txt` (سطر واحد مضاف، لم يعمل له Stage بعد) وعملت Stage لملف Binary جديد `data.bin`.

1. لخّص تغييراتك Unstaged:

   ```bash
   git diff --stat
   ```

   ```text
    src/app.txt | 1 +
    1 file changed, 1 insertion(+)
   ```

   الشريط بعد `|` مقيّس لحجم التغيير: `+` للأسطر المضافة، و`-` للأسطر المحذوفة، مع العدد الكلي قبله.

2. لخّص التغييرات Staged بدلًا من ذلك:

   ```bash
   git diff --cached --stat
   ```

   ```text
    data.bin | Bin 0 -> 9 bytes
    1 file changed, 0 insertions(+), 0 deletions(-)
   ```

   ملفات Binary تعرض `Bin` مع الحجم قبل وبعد، لأن الأسطر لا يمكن عدّها.

3. لخّص التغييرات Staged وUnstaged معًا، مقابل آخر Commit:

   ```bash
   git diff HEAD --stat
   ```

   ```text
    data.bin    | Bin 0 -> 9 bytes
    src/app.txt |   1 +
    2 files changed, 1 insertion(+)
   ```

4. اطبع سطر المجموع فقط بـ`--shortstat`، أو عدًّا دقيقًا بـ`--numstat`:

   ```bash
   git diff --shortstat
   git diff --numstat
   git diff --cached --numstat
   ```

   ```text
    1 file changed, 1 insertion(+)
   1	0	src/app.txt
   -	-	data.bin
   ```

   ‏`--numstat` يطبع `added` و`deleted` واسم الملف، مفصولة بـTabs. ملفات Binary تعرض `-` `-` بدل الأرقام.

5. بعد عمل Commit، لخّص ذلك Commit:

   ```bash
   git show --stat --oneline HEAD
   git log --stat -n 1 --oneline
   ```

   ```text
   946f591 feat: add main extra and binary
    data.bin    | Bin 0 -> 9 bytes
    src/app.txt |   1 +
    2 files changed, 1 insertion(+)
   ```

6. لخّص نطاقًا، مثلًا آخر Commitين أو Branch كاملًا (الدروس السابقة):

   ```bash
   git diff --stat HEAD~2 HEAD
   git diff --stat main...feature
   ```

7. أضف `--summary` لرؤية إنشاءات الملفات وحذوفها وتغييرات Mode أيضًا:

   ```bash
   git diff --summary HEAD~1 HEAD
   ```

   ```text
    create mode 100644 data.bin
   ```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git diff --stat` | ملخص التغييرات Unstaged |
| `git diff --cached --stat` | ملخص التغييرات Staged |
| `git diff HEAD --stat` | التغييرات Staged وUnstaged معًا |
| `git diff --shortstat` | سطر المجموع فقط |
| `git diff --numstat` | عدّ مضاف/محذوف دقيق لكل ملف |
| `git show --stat HEAD` | ملخص Commit واحد |
| `git log --stat -n 3` | ملخصات آخر 3 Commits |
| `git diff --stat main...feature` | ملخص تغييرات Branch |
| `git diff --summary HEAD~1 HEAD` | إنشاءات/حذوف ملفات وتغييرات Mode |
| `git diff --stat=40 HEAD~1 HEAD` | تحديد عرض الملخص بـ40 عمودًا |

## أخطاء شائعة (Common Mistakes)

- **قراءة الشريط كعدّ دقيق:** شريط `+`/`-` مقيّس ليناسب Terminal؛ الرقم قبله هو عدّ الأسطر. استخدم `--numstat` لأرقام دقيقة لكل ملف.
- **نسيان أي Diff تلخّص:** ‏`git diff --stat` وحده يعرض التغييرات Unstaged فقط. التغييرات Staged تحتاج `--cached`، وكلاهما معًا يحتاج `HEAD`.
- **توقّع عدّ أسطر لملفات Binary:** تعرض `Bin 0 -> 9 bytes` في `--stat` و`-` `-` في `--numstat`.
- **الظن أن Stat كبيرًا يعني تغييرًا منطقيًا كبيرًا:** إعادة تنسيق أو تغييرات Line Endings قد تلمس كل سطر في ملف. تحقق من Diff الكامل عندما يبدو Stat مفاجئًا.
- **الخلط بين `--stat` و`--name-status`:** ‏`--stat` يعرض الأحجام؛ و`--name-status` يعرض أسماء الملفات فقط مع أحرف A/M/D.

## تمرين (Exercise)

1. عدّل ملفًا دون عمل Stage له وشغّل `git diff --stat`، ثم اعمل Stage له وقارن بـ`git diff --cached --stat`.
2. شغّل `--shortstat` و`--numstat` على نفس التغيير وقارن الصيغ الثلاث.
3. لخّص آخر Commit عندك بـ`git show --stat HEAD`.
4. لخّص Branch بـ`git diff --stat main...feature` قبل دمجه.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-diff](https://git-scm.com/docs/git-diff)
- [Git documentation: git-log](https://git-scm.com/docs/git-log)
- [Git documentation: git-show](https://git-scm.com/docs/git-show)

---

[السابق: عرض Branch Graph](52-viewing-the-branch-graph.md) · [فهرس مسار Git](README.md) · [التالي: فحص سلامة Repository — `git fsck`](54-checking-repository-integrity.md)
