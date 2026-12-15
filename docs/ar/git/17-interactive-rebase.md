# الدرس 17: Interactive Rebase

[English version](../../en/git/17-interactive-rebase.md)

## ما هو؟

الـInteractive Rebase (`git rebase -i`) يفتح قائمة بـCommits الأخيرة في محرّر ويتيح لك تحديد ما يحدث لكل منها: إبقاؤه، أو إعادة صياغة رسالته، أو ضمّه (Squash) إلى الـCommit السابق، أو إسقاطه، أو إعادة ترتيب الأسطر. ثم يعيد Git تشغيل الـCommits وفق قائمتك.

وهو الأداة الرئيسية لتنظيف عملك قبل مشاركته — بتحويل سلسلة Commits مثل «wip» و«fix typo» و«try again» إلى مجموعة صغيرة من Commits واضحة ومنطقية.

```mermaid
flowchart LR
    A["feat: add a"] --> B["fix: typo b"]
    B --> C["feat: add c"]
    A -.-> D["feat: add a<br/>(typo fix squashed in)"]
    D -.-> E["feat: add c"]
```

## لماذا تحتاجه؟

- لضمّ Commits إصلاح صغيرة إلى الـCommit الذي تنتمي إليه.
- لإصلاح رسالة Commit كانت غير واضحة أو خاطئة.
- لإسقاط Commit حدث بالخطأ، أو إعادة ترتيب الـCommits في تسلسل منطقي.
- لتقديم History نظيف وقابل للقراءة للمراجعين.

## مثال عملي خطوة خطوة (Practical Example)

افترض أن آخر ثلاثة Commits لديك هي:

```text
d737fe6 feat: add c
69f493f fix: typo b
45fa733 feat: add a
```

1. ابدأ Interactive Rebase على آخر ثلاثة Commits. تعني `HEAD~3` «الـCommit قبل الحالي بثلاث خطوات»، فالـCommits الثلاثة بعده هي التي يمكنك تعديلها:

   ```bash
   git rebase -i HEAD~3
   ```

2. يفتح Git محرّرك بقائمة مهام (Todo List)، الأقدم أولًا:

   ```text
   pick 45fa733 feat: add a
   pick 69f493f fix: typo b
   pick d737fe6 feat: add c
   ```

   الأسطر المعلّقة أسفل القائمة تشرح كل أمر. تذكّر: **إن حذفت سطرًا، سيضيع ذلك الـCommit** — استخدم `drop` صراحة عندما تقصد ذلك. وإن حذفت كل شيء، يُلغى الـRebase.

3. لضمّ إصلاح الخطأ المطبعي إلى الـCommit قبله، غيّر `pick` الخاصة به إلى `squash`:

   ```text
   pick 45fa733 feat: add a
   squash 69f493f fix: typo b
   pick d737fe6 feat: add c
   ```

   احفظ وأغلق المحرّر. يعيد Git تشغيل الـCommits ويفتح المحرّر مجددًا لتدمج الرسالتين في واحدة. ويصبح الـHistory:

   ```text
   65f0fc7 feat: add c
   a58cb46 feat: add a
   ```

4. إجراءات شائعة أخرى في قائمة المهام:

   - `reword` — إبقاء الـCommit مع تعديل رسالته.
   - `edit` — التوقف بعد تطبيق الـCommit لتعدّله (Amend)، ثم تشغيل `git rebase --continue`.
   - `fixup` — مثل `squash`، لكن مع تجاهل رسالة هذا الـCommit وإبقاء رسالة السابق فقط.
   - `drop` — إزالة الـCommit بالكامل.
   - إعادة ترتيب الأسطر تعيد ترتيب الـCommits.

5. سير عمل مفيد: عندما تلاحظ إصلاحًا ينتمي إلى Commit أقدم، اعمل له Commit برسالة `fixup!` تسمّي ذلك الـCommit، ثم دع Git يرتّب الضم تلقائيًا:

   ```bash
   git commit -m "fixup! feat: add c"
   git rebase -i --autosquash HEAD~2
   ```

6. إن ساء شيء — تعارض لا تفهمه، أو تعديل خاطئ — ألغِ وارجع إلى حالة ما قبل الـRebase:

   ```bash
   git rebase --abort
   ```

   تُحل التعارضات أثناء Interactive Rebase كما في درس تعارضات الدمج تمامًا: عدّل الملف، واعمل له `git add`، ثم `git rebase --continue`.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git rebase -i HEAD~3` | تعديل آخر 3 Commits تفاعليًا |
| `git rebase -i main` | تعديل الـCommits التي يضيفها الـBranch فوق `main` تفاعليًا |
| `git rebase -i --autosquash HEAD~5` | ضمّ Commits من نوع `fixup!`/`squash!` تلقائيًا إلى أهدافها |
| `git commit --fixup <commit>` | إنشاء Commit من نوع `fixup!` لـCommit أقدم |
| `git rebase --continue` | المتابعة بعد حل تعارض أو توقف `edit` |
| `git rebase --abort` | الإلغاء واستعادة الـBranch كما كان |

في قائمة المهام: `pick` للإبقاء، و`reword` لتعديل الرسالة، و`edit` للتوقف والتعديل، و`squash` للضم إلى السابق مع إبقاء الرسالتين، و`fixup` للضم إلى السابق مع تجاهل هذه الرسالة، و`drop` لإزالة الـCommit.

## أخطاء شائعة (Common Mistakes)

- **تعديل Commits مشتركة أصلًا:** الـInteractive Rebase يعيد كتابة الـHashes، فتنطبق القاعدة الذهبية من الدرس السابق بقوة كاملة — أعد كتابة Commits غير المنشورة الخاصة بك فقط.
- **حذف سطر من قائمة المهام بالخطأ:** السطر المحذوف يعني Commit ضائعًا. اقرأ القائمة قبل الحفظ، واستخدم `drop` عندما تكون الإزالة مقصودة.
- **محاولة ضمّ أول Commit في القائمة:** يضمّ `squash` و`fixup` إلى الـCommit *السابق*، فليس للسطر الأول ما يُضم إليه. وسّع النطاق بمقدار واحد (`HEAD~4` بدل `HEAD~3`) إن كان الـCommit الهدف خارج النطاق مباشرة.
- **نسيان أن المحرّر سيفتح مجددًا:** بعد `squash`، يفتح Git المحرّر لدمج الرسائل. إغلاقه دون حفظ يبقي الرسالتين، وهو صالح لكنه غير مرتب.
- **اختيار نطاق كبير جدًا:** إعادة كتابة عشرات الـCommits تدعو إلى التعارضات. اقتصر بالنطاق على عملك الأخير، مثل `git rebase -i main` على Branch ميزة.
- **الذعر في منتصف الـRebase:** يشرح `git status` دائمًا أين أنت وما الخطوة التالية، ويستعيد `git rebase --abort` الـBranch الأصلي بأمان.

## تمرين (Exercise)

1. في مشروع تجريبي، اعمل ثلاثة Commits: ميزة، وإصلاح خطأ مطبعي صغير، وميزة أخرى.
2. شغّل `git rebase -i HEAD~3` وضمّ إصلاح الخطأ المطبعي إلى الـCommit الأول. تحقق بـ`git log --oneline`.
3. أعد صياغة رسالة آخر Commit باستخدام `reword`.
4. أضف Commit عديم الفائدة، ثم أزله بـ`drop`.
5. اعمل Commit من نوع `fixup!` لـCommit أقدم وطبّقه بـ`git rebase -i --autosquash`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-rebase](https://git-scm.com/docs/git-rebase)
- [Pro Git: Rewriting History](https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History)

---

[السابق: إعادة ترتيب الـHistory بـRebase — `git rebase`](16-rebasing-history.md) · [فهرس مسار Git](README.md) · [التالي: انتقاء Commit محدد — `git cherry-pick`](18-cherry-picking-a-commit.md)
