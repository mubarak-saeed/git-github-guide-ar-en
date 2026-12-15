# الدرس 31: Finding the Commit That Introduced a Bug — `git bisect`

[English version](../../en/git/31-finding-the-commit-that-introduced-a-bug.md)

## ما هو؟

أمر `git bisect` يعثر على **أي Commit أدخل خطأ (Bug)** باستخدام البحث الثنائي (Binary Search). تخبر Git بـCommit واحد عملت فيه الأمور (**good**) وآخر مكسورة فيه (**bad**). يُخرج Git الـCommit في المنتصف؛ تختبره وتجيب `good` أو `bad`؛ وينصّف Git النطاق في كل مرة حتى يبقى Commit واحد بالضبط: أول Bad.

مع 1,000 Commit بين Good وBad، يحتاج Bisect نحو 10 اختبارات فقط — لا 1,000.

```mermaid
flowchart LR
    A["good ✓ ............ bad ✗"] --> B["اختبر Commit المنتصف"]
    B -->|"good"| C["الخطأ في النصف الثاني"]
    B -->|"bad"| D["الخطأ في النصف الأول"]
    C --> B
    D --> B
    B --> E["وُجد أول Commit Bad"]
```

## لماذا تحتاجه؟

- ظهر خطأ «في وقت ما في الأسابيع القليلة الماضية» وقراءة كل Commit يدويًا ستأخذ ساعات.
- الـCommit الذي كسر الأمور غير واضح من رسالته — يعطيك Bisect الـCommit بالضبط لفحصه بـ`git show`.
- مع اختبار آلي، يمكن لـBisect العمل دون مراقبة بالكامل وتحديد الجاني بينما تفعل شيئًا آخر.

## مثال عملي خطوة خطوة (Practical Example)

1. تأكد أن Working Directory نظيفة (اعمل Commit أو Stash لعملك أولًا — سيُخرج Bisect Commits أخرى)، ثم ابدأ:

   ```bash
   git bisect start
   git bisect bad HEAD
   git bisect good <old-commit-hash>
   ```

   هنا `HEAD` (الـCommit الحالي) مكسور، و`<old-commit-hash>` Commit تعرف أنه عمل — مثلًا إصدار الأسبوع الماضي. يُخرج Git Commit في المنتصف ويخبرك كم خطوة تبقى.

2. اختبر الكود المُخرج — شغّل التطبيق، أو شغّل الاختبار الفاشل، أو أي شيء يكشف الخطأ — ثم أجب:

   ```bash
   git bisect good
   ```

   أو، إن كان الخطأ موجودًا:

   ```bash
   git bisect bad
   ```

   يُخرج Git Commit المنتصف التالي. كرّر حتى يعلن Git:

   ```text
   <hash> is the first bad commit
   ```

3. افحص الجاني وارجع إلى الـBranch الخاص بك:

   ```bash
   git show <hash>
   git bisect reset
   ```

   أمر `git bisect reset` أساسي: يعيد إخراج الـBranch الأصلي وينهي الجلسة.

4. **أتمته** عندما يكون لديك سكربت اختبار يخرج برمز `0` عندما تعمل الأمور وبغير صفر عندما تكون مكسورة:

   ```bash
   git bisect start
   git bisect bad HEAD
   git bisect good <old-commit-hash>
   git bisect run ./test.sh
   git bisect reset
   ```

   يشغّل Git السكربت عند كل خطوة ويبلّغ عن أول Commit Bad بنفسه.

5. إن تعذّر اختبار Commit معين (لا يُبنى، مثلًا)، تخطَّه:

   ```bash
   git bisect skip
   ```

> **ملاحظة:** يفترض Bisect أن الخطأ أُدخل مرة وبقي. إن تقلّب السلوك بين الـCommits، أو كان اختبارك غير موثوق، فقد تشير النتيجة إلى الـCommit الخطأ. اجعل الاختبار صغيرًا وحتميًا قدر الإمكان.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git bisect start` | بدء جلسة Bisect |
| `git bisect bad HEAD` | تعليم الـCommit الحالي بأنه مكسور |
| `git bisect good <commit-hash>` | تعليم Commit معروف بأنه يعمل |
| `git bisect good` / `git bisect bad` | الإجابة عن الـCommit الذي أخرجه Git للتو |
| `git bisect run ./test.sh` | الأتمتة: تشغيل سكربت اختبار عند كل خطوة |
| `git bisect skip` | تخطي Commit يتعذر اختباره |
| `git bisect log` | عرض الإجابات المعطاة حتى الآن في هذه الجلسة |
| `git bisect reset` | إنهاء الجلسة والعودة إلى الـBranch الخاص بك |
| `git show <commit-hash>` | فحص أول Commit Bad بعد العثور عليه |

## أخطاء شائعة (Common Mistakes)

- **البدء مع تغييرات غير محفوظة في Commit:** يُخرج Bisect Commits أخرى وقد يتعارض مع تعديلاتك أو يحملها. اعمل Commit أو Stash لكل شيء أولًا.
- **تعليم الطرفين الخطأ:** يجب أن يعمل Commit «good» حقًا وأن يكون «bad» مكسورًا حقًا. تحقق من كليهما قبل البدء، وإلا فنطاق البحث بلا معنى.
- **نسيان `git bisect reset`:** ستُترك على HEAD منفصل (Detached) في منتصف الـHistory، والـCommits الجديدة المعمولة هناك سهلة الضياع. اعمل Reset دائمًا عند الانتهاء — حتى إن هجرت البحث في المنتصف.
- **اختبار غير موثوق:** إن نجح الاختبار أحيانًا على كود مكسور (أو فشل على كود جيد)، يتقارب Bisect على الـCommit الخطأ. اختبر عرَضًا واضحًا واحدًا.
- **تعديل الكود أثناء الجلسة:** الإصلاحات المعمولة في منتصف Bisect تلوّث الاختبار. اعثر على الجاني أولًا، واعمل Reset، ثم أصلح على الـBranch الخاص بك.

## تمرين (Exercise)

1. في مشروع تجريبي، اعمل Commit لملف `app.txt` يحتوي كلمة `good`.
2. اعمل أربعة Commits غير ضارة (عدّل ملفًا آخر)، ثم اعمل Commit لتغيير يستبدل `good` بـ`bad` في `app.txt`، وCommit غير ضار آخر بعده.
3. شغّل `git bisect start`، وعلّم `HEAD` بأنه Bad والـCommit الأول بأنه Good.
4. عند كل خطوة، تحقق من `app.txt` وأجب `git bisect good` أو `git bisect bad` حتى يسمّي Git أول Commit Bad. هل هو الذي توقّعته؟
5. أنهِ بـ`git bisect reset`، ثم كرّر البحث آليًا بسكربت يشغّل `grep -q good app.txt` عبر `git bisect run`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-bisect](https://git-scm.com/docs/git-bisect)
- [Pro Git: Debugging with Git](https://git-scm.com/book/en/v2/Git-Tools-Debugging-with-Git)

---

[السابق: تنظيف الملفات الـUntracked — `git clean`](30-cleaning-untracked-files.md) · [فهرس مسار Git](README.md) · [التالي: رؤية من غيّر كل سطر أخيرًا — `git blame`](32-seeing-who-last-changed-each-line.md)
