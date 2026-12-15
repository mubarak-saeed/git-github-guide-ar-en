# الدرس 15: Resolving Merge Conflicts

[English version](../../en/git/15-resolving-merge-conflicts.md)

## ما هو؟

يحدث تعارض الدمج (Merge Conflict) عندما لا يستطيع Git دمج Branchَين تلقائيًا — عادة لأن الـBranchَين غيّرا الأسطر نفسها في الملف نفسه بطرق مختلفة. يتوقف Git عن الدمج، ويعلّم مواضع التعارض داخل الملف، وينتظر منك تحديد المحتوى النهائي. التعارض ليس خطأ في الـRepository الخاص بك؛ بل هو Git يطلب من إنسان اتخاذ قرار لا يستطيع اتخاذه بأمان.

```mermaid
flowchart LR
    A["الـBranchان يعدّلان<br/>الأسطر نفسها"] --> B["git merge يتوقف<br/>مع CONFLICT"]
    B --> C["تعدّل الملف<br/>إلى المحتوى النهائي"]
    C --> D["git add للملف"]
    D --> E["git commit<br/>يكمل الدمج"]
```

## لماذا تحتاجه؟

- التعارضات جزء طبيعي من عمل الفريق؛ كل مطوّر يحلّها.
- معرفة الخطوات تزيل الخوف من الدمج وتمنع فقدان العمل.
- مهارة الحل نفسها تنطبق على Rebase وCherry-pick واستعادة عمل Stash في دروس لاحقة.

## مثال عملي خطوة خطوة (Practical Example)

افترض أن `app.txt` يحتوي `title: Hello` على `main`، وأن الـBranchَين غيّرا ذلك السطر.

1. ابدأ الدمج:

   ```bash
   git switch main
   git merge feature
   ```

   يتوقف Git ويبلّغ:

   ```text
   Auto-merging app.txt
   CONFLICT (content): Merge conflict in app.txt
   Automatic merge failed; fix conflicts and then commit the result.
   ```

2. اسأل Git أي الملفات متعارضة:

   ```bash
   git status
   ```

   ```text
   On branch main
   You have unmerged paths.
     (fix conflicts and run "git commit")
     (use "git merge --abort" to abort the merge)

   Unmerged paths:
     (use "git add <file>..." to mark resolution)
           both modified:   app.txt
   ```

   ولعرض أسماء الملفات المتعارضة فقط: `git diff --name-only --diff-filter=U`.

3. افتح `app.txt`. علّم Git التعارض:

   ```text
   <<<<<<< HEAD
   title: Hello from main
   =======
   title: Hello from feature
   >>>>>>> feature
   ```

   ما بين `<<<<<<< HEAD` و`=======` هو نسخة الـBranch الحالي («ours»). وما بين `=======` و`>>>>>>> feature` هو نسخة الـBranch القادم («theirs»).

4. عدّل الملف إلى المحتوى النهائي الذي تريده، مع إزالة أسطر العلامات الثلاثة كلها. يمكنك إبقاء جانب أو الجانب الآخر أو مزيج منهما:

   ```text
   title: Hello from main and feature
   ```

5. علّم التعارض بأنه حُلّ بوضع الملف في Staging Area، ثم اعمل Commit لإكمال الدمج:

   ```bash
   git add app.txt
   git commit
   ```

   يفتح Git المحرّر برسالة الدمج الجاهزة؛ احفظ وأغلق للإنهاء. تحقق بـ`git status` (نظيف) و`git log --oneline --graph`.

6. إن فضّلت إلغاء الدمج كله والعودة إلى حالة ما قبله:

   ```bash
   git merge --abort
   ```

### Taking One Side Completely

عندما تكون متأكدًا أن جانبًا واحدًا صحيح بالكامل لملف ما، خذه دون تعديل يدوي:

```bash
git checkout --ours app.txt    # keep the current branch's version
git checkout --theirs app.txt  # keep the incoming branch's version
git add app.txt
```

ويمكنك أيضًا فحص كل جانب أثناء التعارض بـ`git show :2:app.txt` (ours) و`git show :3:app.txt` (theirs).

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git status` | عرض الملفات المتعارضة تحت «Unmerged paths» |
| `git diff --name-only --diff-filter=U` | عرض أسماء الملفات المتعارضة فقط |
| `git diff` | عرض أجزاء التعارض (Hunks) التي لم تُحل بعد |
| `git checkout --ours file.txt` | الحل بإبقاء نسخة الـBranch الحالي |
| `git checkout --theirs file.txt` | الحل بإبقاء نسخة الـBranch القادم |
| `git show :2:file.txt` / `git show :3:file.txt` | عرض نسخة ours / theirs أثناء التعارض |
| `git add file.txt` | تعليم ملف متعارض بأنه حُلّ |
| `git commit` | إكمال الدمج بعد حل كل شيء |
| `git merge --abort` | إلغاء الدمج واستعادة حالة ما قبل الدمج |
| `git mergetool` | فتح أداة مرئية لحل التعارضات، إن كانت مُعدّة |

## أخطاء شائعة (Common Mistakes)

- **ترك علامات التعارض في الملف:** إن بقيت `<<<<<<<` أو `=======` أو `>>>>>>>`، فالملف مكسور حتى لو قبل Git الـCommit. ابحث في الملف عن `<<<<<<<` قبل الـCommit.
- **نسيان `git add` بعد التعديل:** التعديل وحده لا يعلّم التعارض بأنه حُلّ. يبقى Git يعرض الملف كغير مدمج حتى تضعه في Staging Area.
- **عمل Commit قبل حل كل ملف:** شغّل `git status` وتأكد أنه لم تبقَ «Unmerged paths».
- **الخلط بين ours وtheirs:** أثناء الدمج، «ours» (`HEAD`) هو الـBranch الذي أنت عليه، و«theirs» هو الـBranch الذي يُدمج. وأثناء Rebase يبدو هذا معكوسًا، كما يشرح درس لاحق.
- **محاولة عمليات Git أخرى في منتصف الدمج:** الانتقال بين الـBranches أو بدء دمج آخر بينما الدمج غير منتهٍ يؤدي إلى أخطاء مربكة. إما أن تُنهي الدمج أو تشغّل `git merge --abort`.
- **تشغيل `git merge --abort` عندما لا يوجد دمج جارٍ:** يرد Git برسالة `fatal: There is no merge to abort (MERGE_HEAD missing)`. لا شيء تضرر؛ يعني ببساطة أنه لم يكن هناك شيء لإلغائه.
- **الحل بحذف عمل الشخص الآخر دون قراءته:** التعارض يعني أن الجانبين غيّرا شيئًا عمدًا. اقرأ النسختين، واسأل المؤلف إن كان القصد غير واضح.

## تمرين (Exercise)

1. في مشروع تجريبي، أنشئ `app.txt` بسطر واحد واعمل له Commit على `main`.
2. على Branch باسم `feature`، غيّر ذلك السطر واعمل Commit. وعلى `main`، غيّر السطر نفسه بشكل مختلف واعمل Commit.
3. ادمج `feature` في `main` ولاحظ التعارض في `git status` وداخل الملف.
4. حلّه بجمع النسختين، وضع الملف في Staging Area، واعمل Commit. تأكد أن `git status` نظيف.
5. كرّر الإعداد، لكن هذه المرة ألغِ بـ`git merge --abort` وتأكد أن الملف عاد إلى نسخة `main`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-merge](https://git-scm.com/docs/git-merge)
- [Pro Git: Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)

---

[السابق: دمج الـBranches — `git merge`](14-merging-branches.md) · [فهرس مسار Git](README.md) · [التالي: إعادة ترتيب الـHistory بـRebase — `git rebase`](16-rebasing-history.md)
