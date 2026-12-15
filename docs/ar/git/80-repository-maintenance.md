# الدرس 80: Repository Maintenance — `git gc` and `git prune`

[English version](../../en/git/80-repository-maintenance.md)

## ما هو؟

أثناء عملك، يراكم Git كائنات سائبة (Loose Objects)، وCommits غير قابلة للوصول (Unreachable) (من Amend وRebase وReset)، وإشارات قديمة (Stale References). **جمع القمامة (Garbage Collection)** — `git gc` — ينظّف هذا: يحزم الكائنات بكفاءة (Pack)، ويقلّم (Prune) الكائنات غير القابلة للوصول القديمة بما يكفي، ويرتّب الـRefs. ‏`git prune` هو الجزء الذي يحذف الكائنات السائبة غير القابلة للوصول.

يشغّل Git أيضًا `git gc --auto` خفيفًا بنفسه بعد عمليات مثل `commit` و`merge` و`rebase` عندما تُتجاوز عتبات، فتبقى معظم الـRepositories سليمة دون تدخل يدوي.

```mermaid
flowchart LR
    A["كائنات سائبة +<br/>غير قابلة للوصول"] -->|"git gc"| B["كائنات محزومة<br/>+ قمامة مقلّمة"]
    C["git count-objects -v"] -.->|"فحص"| A
```

## لماذا تحتاجه؟

- لاسترداد مساحة قرص في Repository كبر.
- لتسريع العمليات في Repository بكائنات سائبة كثيرة.
- لإزالة كائنات غير قابلة للوصول نهائيًا — مثلًا، بعد تطهير بيانات حساسة من التاريخ (الدرس 75)، حتى لا تبقى الكائنات القديمة محليًا.
- للتحقق من سلامة الـRepository بـ`git fsck` (الدرس 54).

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: فحص الحالة الحالية

```bash
git count-objects -v
```

حقول أساسية: `count` (كائنات سائبة)، و`in-pack` (كائنات محزومة)، و`packs` (عدد ملفات Pack)، و`size-pack` (حجمها الإجمالي بـKiB).

### الخطوة 2: معاينة ما سيحذفه التقليم Prune، دون حذف أي شيء

```bash
git prune --dry-run --expire=now
```

يسرد هذا الكائنات غير القابلة للوصول. افتراضيًا، يزيل `git prune` و`git gc` فقط كائنات غير قابلة للوصول أقدم من أسبوعين — نافذة أمان تبقي استرداد الـReflog ممكنًا.

### الخطوة 3: تشغيل جمع القمامة Garbage Collection

```bash
git gc
```

بعدها، يعرض `git count-objects -v` عادة `count: 0` والكائنات منتقلة إلى Pack واحد.

### الخطوة 4: إزالة كائنات غير قابلة للوصول فورًا

لإزالة كائنات غير قابلة للوصول فورًا، متجاهلًا فترة السماح أسبوعين:

```bash
git gc --prune=now
```

ادمج هذا مع انتهاء الـReflog فقط عندما تتأكد أن شيئًا لا يحتاج استردادًا — مثلًا، بعد تطهير سرّ:

```bash
git reflog expire --expire=now --all
git gc --prune=now
```

### الخطوة 5: صيانة مجدولة مستمرة

لصيانة مجدولة مستمرة، يوفر Git ‏`git maintenance`:

```bash
git maintenance start    # register hourly/daily/weekly background tasks
git maintenance run      # run maintenance tasks once, now
git maintenance stop     # unregister the schedule
```

يهيئ `git maintenance start` جدولة نظام تشغيل (cron أو launchd أو Task Scheduler) لمهام مثل `gc` و`commit-graph` و`prefetch`. هو الأكثر فائدة لـRepositories كبيرة تعمل فيها يوميًا.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git count-objects -v` | عرض إحصاءات كائنات سائبة/محزومة |
| `git gc` | حزم الكائنات وتقليم Prune غير القابلة للوصول القديمة |
| `git gc --prune=now` | تقليم كائنات غير قابلة للوصول فورًا |
| `git prune --dry-run --expire=now` | معاينة ما سيحذفه التقليم |
| `git reflog expire --expire=now --all` | إسقاط حماية الـReflog للمواضع القديمة |
| `git fsck` | التحقق من سلامة الـRepository |
| `git maintenance start` / `run` / `stop` | إدارة صيانة خلفية مجدولة |

## أخطاء شائعة (Common Mistakes)

- **تشغيل `git gc --prune=now` باستخفاف:** يدمر شبكة أمانك. Commits كنت تستطيع استردادها عبر الـReflog (الدرس 29) تصبح غير قابلة للاسترداد بمجرد تقليمها. احتفظ بفترة السماح الافتراضية ما لم يكن لديك سبب محدد.
- **توقّع أن يُصغّر `gc` ‏Repository بملف ضخم معمول له Commit:** إذا كان الملف قابلًا للوصول من التاريخ، يبقيه الحزم. إزالته تتطلب إعادة كتابة التاريخ (الدرس 75).
- **استخدام `--aggressive` روتينيًا:** ينفق `git gc --aggressive` ‏CPU أكثر بكثير لمكاسب ضئيلة عادة. هو تحسين نادر لمرة واحدة، لا عادة.
- **الظن أن الصيانة تصلح الفساد (Corruption):** لا يصلح `gc` ‏Repository تالفًا. استخدم `git fsck` للتشخيص، واستعد من Clone أو نسخة احتياطية إذا فُقدت كائنات حقًا.
- **التقليم Prune لإخفاء سرّ محليًا فقط:** تقليم الـClone الخاص بك لا يفعل شيئًا للـRemote أو Clones أخرى. بدّل السر Rotate وأعد كتابة التاريخ المشترك بشكل سليم (الدرس 75).

## تمرين (Exercise)

1. في Repository تجريبي، شغّل `git count-objects -v` ولاحظ الأرقام.
2. أنشئ Commit، ثم تخلَّ عنه بـ`git reset --hard HEAD~1`. اعثر على الكائن غير القابل للوصول بـ`git fsck --unreachable` وعاينه بـ`git prune --dry-run --expire=now`.
3. استرد الـCommit من الـReflog بدل تقليمه — ثم كرر التخلي وهذه المرة شغّل `git reflog expire --expire=now --all` و`git gc --prune=now`. تأكد أنه اختفى.
4. شغّل `git count-objects -v` مجددًا وقارن مع الخطوة 1.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-gc](https://git-scm.com/docs/git-gc)
- [Git documentation: git-prune](https://git-scm.com/docs/git-prune)
- [Git documentation: git-maintenance](https://git-scm.com/docs/git-maintenance)
- [Pro Git: Maintenance and Data Recovery](https://git-scm.com/book/en/v2/Git-Internals-Maintenance-and-Data-Recovery)

---

[السابق: Archiving a Project Snapshot — `git archive`](79-archiving-a-project-snapshot.md) · [فهرس مسار Git](README.md) · [التالي في الخطة: فهرس مسار Git — الدرس 81 قادم](README.md)
