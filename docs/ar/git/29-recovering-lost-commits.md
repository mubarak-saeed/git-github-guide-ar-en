# الدرس 29: Recovering Lost Commits — `git reflog`

[English version](../../en/git/29-recovering-lost-commits.md)

## ما هو؟

الـ**Reflog** هو يوميات Git المحلية لكل مكان أشار إليه `HEAD` وأطراف الـBranches الخاصة بك: كل Commit وReset وCheckout وMerge وRebase مسجّل. ويعرض `git reflog` تلك اليوميات.

يعني هذا أن Commit «اختفى» — بعد Hard Reset، أو Rebase سيئ، أو حذف Branch — ما زال عادة موجودًا في الـRepository ويمكن إعادته، ما دمت تتصرّف قبل أن تزيله عملية جمع القمامة (Garbage Collection) في Git (افتراضيًا، تُحفظ مدخلات Reflog لمدة 90 يومًا).

```mermaid
flowchart LR
    A["Commit C2<br/>(ضاع بعد reset --hard)"] --> B["git reflog<br/>اعثر على Hash الـC2 / HEAD@{1}"]
    B --> C["git reset --hard HEAD@{1}<br/>أو git branch recovered <hash>"]
    C --> D["عاد C2"]
```

## لماذا تحتاجه؟

- شغّلت `git reset --hard` أبعد بـCommit واحد وتحتاج الـCommit الملغى عائدًا.
- ساء Rebase أو Amend وتريد الحالة التي قبله.
- حذفت Branch فيه Commits غير مدمجة في أي مكان آخر.

## مثال عملي خطوة خطوة (Practical Example)

1. افترض أنك عملت Commit لعمل مهم، ثم عملت له Reset بالخطأ:

   ```bash
   git add important.txt
   git commit -m "feat: important work"
   git reset --hard HEAD~1
   ```

   ضاع `important.txt` والـCommit مفقود من `git log`.

2. افتح اليوميات:

   ```bash
   git reflog
   ```

   ```text
   <hash> HEAD@{0}: reset: moving to HEAD~1
   <hash> HEAD@{1}: commit: feat: important work
   ```

   تعني `HEAD@{1}` «أين أشار HEAD قبل خطوة واحدة» — ذلك هو الـCommit الضائع. والـHash على اليسار يعرّفه أيضًا.

3. أعد الـBranch إليه:

   ```bash
   git reset --hard 'HEAD@{1}'
   ```

   تحمي علامات الاقتباس الأقواس من بعض الـShells. عاد `important.txt` والـCommit.

4. بديل أكثر أمانًا، عندما لا تكون متأكدًا: أنشئ Branch عند الـCommit الضائع بدل نقل الـBranch الحالي:

   ```bash
   git branch recovered <commit-hash>
   git log --oneline recovered
   ```

   افحص الـBranch المسترد، وادمج أو انتقِ منه فقط عندما تكون متأكدًا.

5. لعرض يوميات Branch محدد بدل `HEAD`:

   ```bash
   git reflog show main
   ```

> **ملاحظة:** الـReflog **محلي على جهازك**. لا يُدفع، ولا يُشارك، ولا يوجد في Clone جديد. ولا يستطيع أيضًا استرداد عمل لم يُعمل له Commit قط — التعديلات غير المحفوظة في Commit التي دمّرها `git restore` أو `git reset --hard` لا تترك مدخل Reflog.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git reflog` | عرض يوميات حركات HEAD |
| `git reflog show main` | عرض يوميات Branch محدد |
| `git show 'HEAD@{1}'` | فحص الـCommit الذي أشار إليه HEAD قبل خطوة واحدة |
| `git reset --hard 'HEAD@{1}'` | نقل الـBranch الحالي عائدًا إلى ذلك الـCommit |
| `git branch recovered <commit-hash>` | إنشاء Branch عند Commit ضائع، دون نقل الـBranch الخاص بك |
| `git cherry-pick <commit-hash>` | نسخ Commit ضائع واحد إلى الـBranch الخاص بك |

## أخطاء شائعة (Common Mistakes)

- **الانتظار طويلًا جدًا:** الـCommits غير القابلة للوصول تُجمع قماماتها في النهاية (تنتهي مدخلات Reflog بعد 90 يومًا افتراضيًا، وأبكر لغير القابلة للوصول في بعض الحالات). استرد بمجرد ملاحظة الضياع.
- **توقّع أن Reflog ينقذ عملًا غير محفوظ في Commit:** يسجّل الـCommits وحركات HEAD فقط. التعديلات التي لم تدخل في Commit قط لا يمكن استردادها بهذه الطريقة.
- **عمل Reset أعمى إلى مدخل Reflog:** افحص أولًا بـ`git show 'HEAD@{n}'` أو أنشئ Branch باسم `recovered`. قد يدمّر `--hard` بلا حذر عملًا حاليًا غير محفوظ في Commit أثناء إنقاذ عمل قديم.
- **البحث عن Reflog على الـRemote:** يوجد في الـRepository المحلي فقط. لا يستطيع Reflog زميل مساعدتك، ولا يستطيع الخاص بك مساعدته.

## تمرين (Exercise)

1. في مشروع تجريبي، اعمل Commit لملف `important.txt`، ثم أزل الـCommit بـ`git reset --hard HEAD~1`.
2. شغّل `git reflog` واعثر على الـCommit الضائع. أي مدخل هو؟
3. افحصه بـ`git show 'HEAD@{1}'`، ثم استعده بـ`git reset --hard 'HEAD@{1}'` وتأكد أن الملف عاد.
4. كرّر الحادث، لكن هذه المرة استرد بإنشاء Branch: `git branch recovered <hash>`. قارن الطريقتين.
5. شغّل `git reflog show main` وحدّد مدخلات الـResets والـCommits الخاصة بك.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-reflog](https://git-scm.com/docs/git-reflog)
- [Pro Git: Maintenance and Data Recovery](https://git-scm.com/book/en/v2/Git-Internals-Maintenance-and-Data-Recovery)

---

[السابق: إلغاء Commit منشور — `git revert`](28-reverting-a-published-commit.md) · [فهرس مسار Git](README.md) · [التالي: تنظيف الملفات الـUntracked — `git clean`](30-cleaning-untracked-files.md)
