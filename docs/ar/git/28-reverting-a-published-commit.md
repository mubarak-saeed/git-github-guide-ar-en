# الدرس 28: Reverting a Published Commit — `git revert`

[English version](../../en/git/28-reverting-a-published-commit.md)

## ما هو؟

أمر `git revert <commit>` يلغي تغييرات Commit بإنشاء **Commit جديد** يفعل العكس تمامًا. يبقى الـCommit الأصلي في الـHistory؛ ويلغي Revert Commit أثره.

ولأن الـHistory يُ*ضاف إليه* فقط — ولا يُعاد كتابته أبدًا — فإن Revert هو الطريقة الآمنة لإلغاء Commit **نُشر** أصلًا (دُفع وقد يكون آخرون سحبوه).

```mermaid
flowchart LR
    A["C1 → C2 (broken, published)"] -->|"git revert C2"| B["C1 → C2 → C3<br/>C3 = Revert C2، أُلغي الأثر"]
```

## لماذا تحتاجه؟

- Commit مدفوع كسر شيئًا في الإنتاج (Production) ويجب إلغاؤه فورًا، دون إعادة كتابة History مشترك.
- ميزة مدمجة تبيّن أنها خاطئة وتحتاج الخروج بنظافة، تاركة سجلًا واضحًا لما حدث ولماذا.
- تحتاج إلغاء Commit أقدم، لا الأخير فقط — يستطيع Reset نقل طرف الـBranch إلى الخلف فقط، لكن Revert يستطيع استهداف أي Commit في الـHistory.

## مثال عملي خطوة خطوة (Practical Example)

1. أدخل آخر Commit تغييرًا مكسورًا وهو منشور أصلًا. اعمل له Revert:

   ```bash
   git revert HEAD
   ```

   يفتح Git محرّرك برسالة جاهزة مثل `Revert "feat: broken change"`. احفظ وأغلق لإنشاء Revert Commit. ولقبول الرسالة الجاهزة دون المحرّر:

   ```bash
   git revert --no-edit HEAD
   ```

2. تحقق من النتيجة:

   ```bash
   git log --oneline
   ```

   ```text
   <hash> Revert "feat: broken change"
   <hash> feat: broken change
   ```

   الـCommitان في الـHistory، ولم تعد الملفات تحتوي التغيير المكسور.

3. لعمل Revert لـCommit **أقدم**، سمِّه بالـHash الخاص به من `git log --oneline`:

   ```bash
   git revert <commit-hash>
   ```

4. إن أردت مراجعة الإلغاء أو تعديله قبل عمل Commit له، استخدم `--no-commit`: يطبّق Git التغييرات العكسية على Staging Area وWorking Directory، وتعمل لها Commit بنفسك عندما تكون جاهزًا:

   ```bash
   git revert --no-commit HEAD
   git status
   git commit -m "revert: remove broken change"
   ```

   إن غيّرت رأيك في المنتصف، يلغي `git revert --abort` العملية ويستعيد الحالة السابقة.

> **ملاحظة:** إن غيّرت Commits لاحقة الأسطر نفسها، فقد ينتج عن Revert **تعارض دمج (Merge Conflict)**. حلّه كأي تعارض (الدرس 15)، ثم تابع بـ`git revert --continue`. عمل Revert لـ*Merge* Commit حالة خاصة تتطلب خيار `-m` لتحديد أي أب يُبقى؛ تجنّبه ما لم تفهم العواقب، لأن إعادة دمج الـBranch نفسه لاحقًا تصبح صعبة.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git revert HEAD` | إلغاء آخر Commit بـRevert Commit جديد |
| `git revert --no-edit HEAD` | Revert مع قبول الرسالة الجاهزة |
| `git revert <commit-hash>` | عمل Revert لـCommit أقدم محدد |
| `git revert --no-commit HEAD` | وضع التغييرات العكسية في Staging Area دون Commit بعد |
| `git revert --abort` | إلغاء Revert جارٍ |
| `git revert --continue` | المتابعة بعد حل تعارض |
| `git log --oneline` | التحقق أن Revert Commit يجلس فوق الـHistory |

## أخطاء شائعة (Common Mistakes)

- **استخدام Reset على Commits منشورة بدل Revert:** يعيد Reset كتابة الـHistory ويكسر كل من سحب. بمجرد مشاركة Commit، يكون Revert الأداة الصحيحة.
- **الظن أن Revert يحذف الـCommit الأصلي:** لا يفعل. يبقى الأصلي والـRevert مرئيين في `git log` — تلك الشفافية هي الهدف.
- **توقّع أن Revert خالٍ من التعارضات:** إن تغيّرت الأسطر نفسها منذ ذلك الحين، قد يحتاج Git مساعدتك. حلّ التعارض، وضع الملفات في Staging Area، وشغّل `git revert --continue`.
- **عمل Revert لـRevert بلا حذر:** عمل Revert لـRevert يعيد تطبيق التغيير الأصلي. يكون ذلك أحيانًا ما تريده بالضبط (إعادة ميزة)، لكن تأكد أنه مقصود.

## تمرين (Exercise)

1. في مشروع تجريبي، اعمل Commit يضيف سطرًا إلى ملف، وتظاهر أنه منشور.
2. ألغِه بـ`git revert --no-edit HEAD` وافحص `git log --oneline`. كم Commit يوجد الآن، وماذا يحتوي الملف؟
3. اعمل Commitَين آخرين، ثم اعمل Revert للأقدم منهما بالـHash الخاص به.
4. جرّب `git revert --no-commit HEAD`، وافحص `git status`، ثم ألغِ بـ`git revert --abort` (أو اعمل Reset للتغييرات في Staging Area) وتأكد أن الـRepository عاد طبيعيًا.
5. اشرح بكلماتك: متى تستخدم `git reset`، ومتى `git revert`؟

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-revert](https://git-scm.com/docs/git-revert)
- [Pro Git: Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things)

---

[السابق: Hard Reset — `git reset --hard`](27-hard-reset.md) · [فهرس مسار Git](README.md) · [التالي: استرداد الـCommits الضائعة — `git reflog`](29-recovering-lost-commits.md)
