# الدرس 54: Checking Repository Integrity — `git fsck`

[English version](../../en/git/54-checking-repository-integrity.md)

## ما هو؟

أمر `git fsck` ‏(File System Check) يتحقق من قاعدة بيانات الكائنات الداخلية (Object Database) لـRepository: يفحص أن كل كائن (Object) — Commit وTree وBlob وTag — سليم، ومحسوب Hash الخاص به بشكل صحيح، ومتصل بالكائنات التي يشير إليها. ويبلّغ أيضًا عن كائنات موجودة لكن لا يمكن الوصول إليها من أي Branch أو Tag.

هو أمر تشخيصي للقراءة فقط: يبلّغ عن المشكلات، ولا يصلح أو يحذف أي شيء.

```mermaid
flowchart LR
    A["git fsck"] --> B["سليم:<br/>لا مخرجات، Exit Code ‏0"]
    A --> C["dangling blob/commit<br/>موجود لكن لا يمكن الوصول إليه<br/>(عادة غير ضار)"]
    A --> D["error: corrupt / missing<br/>ضرر حقيقي للتحقيق"]
```

## لماذا تحتاجه؟

- للتأكد أن Repository سليم بعد عطل (Crash) أو مشكلة قرص أو نسخة مشبوهة.
- لإيجاد Commits "ضائعة" — مثلًا بعد Hard Reset — ما زالت موجودة كـDangling Objects.
- لفحص Repository قبل أرشفته أو عمل نسخة احتياطية منه أو تسليمه.

## مثال عملي خطوة خطوة (Practical Example)

1. افحص Repository سليمًا:

   ```bash
   git fsck
   echo $?
   ```

   ```text
   0
   ```

   لا مخرجات وExit Code ‏0 يعني أن كل كائن سليم ويمكن الوصول إليه. الصمت هو النتيجة الجيدة هنا.

2. أنشئ كائنًا لا يمكن الوصول إليه عمدًا لرؤية تقرير Dangling. كتابة محتوى مباشرة في Object Database دون الإشارة إليه تفعل ذلك بالضبط:

   ```bash
   echo 'orphan content' | git hash-object -w --stdin
   git fsck
   ```

   ```text
   a571dc0230e0b4bf40987c4f990fcd42781f699b
   dangling blob a571dc0230e0b4bf40987c4f990fcd42781f699b
   ```

   الكائن *Dangling* سليم لكن لا يمكن الوصول إليه من أي Branch أو Tag أو Index. ‏Dangling Objects بقايا عادية من العمل اليومي — Commits المعدّلة وResets وStashes المحذوفة كلها تنشئها — وليست فسادًا (Corruption).

3. أخفِ تقارير Dangling عندما تهتم بالأخطاء الحقيقية فقط:

   ```bash
   git fsck --no-dangling
   ```

   مع بقاء Dangling Blob أعلاه موجودًا، هذا لا يطبع شيئًا ويخرج برمز 0.

4. اعرض كل كائن لا يمكن الوصول إليه، لا Dangling فقط:

   ```bash
   git fsck --unreachable
   ```

   ```text
   unreachable blob a571dc0230e0b4bf40987c4f990fcd42781f699b
   ```

   كل Dangling Object لا يمكن الوصول إليه، لكن الكائنات التي لا يمكن الوصول إليها قد يمكن الوصول إليها *من* كائن آخر لا يمكن الوصول إليه، فهذه القائمة قد تكون أطول.

5. Commit حُذف بـHard Reset حالة Dangling شائعة. يبقى يمكن الوصول إليه عبر Reflog أولًا، فلا يبلّغ عنه `git fsck` حتى تنتهي صلاحية إدخال Reflog:

   ```bash
   git reset --hard HEAD~1
   git fsck
   ```

   بعد انتهاء صلاحية Reflog، يظهر Commit الضائع:

   ```text
   dangling commit 455d3d278930c82f2ef1305d1aaab3bde0e6ff7c
   ```

   تستطيع فحص Commit كهذا بـ`git show <hash>` وإنقاذه بإنشاء Branch عليه، كما في درس Reflog.

6. اكتب Dangling Objects في `.git/lost-found/` للفحص:

   ```bash
   git fsck --lost-found
   ls .git/lost-found/commit/ .git/lost-found/other/
   ```

   ```text
   .git/lost-found/commit/:
   455d3d278930c82f2ef1305d1aaab3bde0e6ff7c

   .git/lost-found/other/:
   a571dc0230e0b4bf40987c4f990fcd42781f699b
   ```

7. لفحص أشد للكائنات المضغوطة (Packed Objects) أيضًا:

   ```bash
   git fsck --full
   ```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git fsck` | التحقق من Object Database؛ الصمت يعني سليم |
| `git fsck --full` | فحص الكائنات داخل Pack Files أيضًا |
| `git fsck --no-dangling` | إخفاء تقارير Dangling، وإظهار المشكلات الحقيقية فقط |
| `git fsck --unreachable` | عرض كل الكائنات التي لا يمكن الوصول إليها |
| `git fsck --lost-found` | كتابة Dangling Objects إلى `.git/lost-found/` |
| `git fsck --connectivity-only` | فحص الاتصال (Connectivity) فقط، وتخطي فحوص المحتوى |
| `git show <hash>` | فحص Dangling Commit وجده `fsck` |
| `git count-objects -v` | عدّ الكائنات وPacks في Repository |

## أخطاء شائعة (Common Mistakes)

- **معاملة "dangling" كفساد:** Dangling Blobs وCommits منتج جانبي عادي للتعديل (Amend) وReset وRebase. هي كائنات سليمة لا يشير إليها شيء، وGit يحذفها في النهاية أثناء Garbage Collection.
- **توقّع مخرجات من Repository سليم:** ‏`git fsck` لا يطبع شيئًا عندما يكون كل شيء جيدًا. تحقق من Exit Code بـ`echo $?` إذا أردت تأكيدًا صريحًا.
- **توقّع أن يصلح `fsck` الضرر:** هو يبلّغ فقط. الفساد الحقيقي (رسائل تحتوي `error:` أو `corrupt` أو `missing`) يعني عادة الاستعادة من Clone أو نسخة احتياطية.
- **البحث عن Commit عملت له Reset للتو بـ`fsck` أولًا:** بينما ما زال Reflog يشير إليه، يمكن الوصول إليه ولن يُبلَّغ عنه كـDangling. استخدم `git reflog` لاستعادة العمل الحديث؛ و`fsck` للخسائر الأقدم.
- **تشغيله في مجلد خاطئ:** مثل أوامر Git الأخرى، يحتاج أن يعمل داخل Repository، وإلا يفشل برسالة `not a git repository`.

## تمرين (Exercise)

1. شغّل `git fsck` في Repository عندك وتأكد من النتيجة (صمت وExit Code ‏0، أو قائمة Dangling Objects).
2. أنشئ Dangling Blob بـ`echo 'test' | git hash-object -w --stdin`، ثم جده بـ`git fsck`.
3. شغّل `git fsck --no-dangling` و`git fsck --unreachable` وقارن المخرجات.
4. إذا بُلِّغ عن Dangling Commit، افحصه بـ`git show <hash>` دون تغيير Branches عندك.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-fsck](https://git-scm.com/docs/git-fsck)
- [Git documentation: git-hash-object](https://git-scm.com/docs/git-hash-object)
- [Pro Git: Maintenance and Data Recovery](https://git-scm.com/book/en/v2/Git-Internals-Maintenance-and-Data-Recovery)

---

[السابق: إحصائيات التغييرات — `git diff --stat`](53-change-statistics.md) · [فهرس مسار Git](README.md) · [التالي في الخطة: فهرس مسار Git — الدرس 55 قادم](README.md)
