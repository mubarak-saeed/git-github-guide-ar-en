# الدرس 18: Cherry-Picking a Commit — `git cherry-pick`

[English version](../../en/git/18-cherry-picking-a-commit.md)

## ما هو؟

أمر `git cherry-pick` ينسخ Commit محددًا واحدًا من Branch آخر ويطبّقه كـCommit جديد على الـBranch الحالي. وبخلاف الدمج، الذي يجلب Branch كاملًا، يأخذ Cherry-pick الـCommits التي تسمّيها فقط.

يحتفظ الـCommit المنسوخ بالتغييرات والرسالة والمؤلف الأصليين، لكنه يحصل على Hash جديد لأنه يجلس الآن فوق أب (Parent) مختلف.

```mermaid
flowchart LR
    A["main"] --> B["main work"]
    A --> C["fix: urgent bug<br/>(on feature)"]
    C --> D["feat: unfinished<br/>(on feature)"]
    B --> E["fix: urgent bug<br/>(copied onto main)"]
```

## لماذا تحتاجه؟

- لجلب إصلاح خطأ عاجل من Branch ميزة إلى `main` (أو Branch إصدار) دون أخذ العمل غير المنتهي حوله.
- لنقل Commit عملته بالخطأ على الـBranch الخطأ.
- لنقل إصلاح إلى Branch إصدار أقدم (Backport).

## مثال عملي خطوة خطوة (Practical Example)

افترض أن Branch باسم `feature` يحتوي إصلاحًا عاجلًا يليه عمل غير منتهٍ، وأن `main` يحتاج الإصلاح فقط.

1. اعثر على Hash الـCommit الذي تريده:

   ```bash
   git log --oneline feature
   ```

   ```text
   9f31c2a feat: unfinished
   ea2896c fix: urgent bug
   71197bb feat: base
   ```

2. انتقل إلى الـBranch المستقبِل وانتقِ الإصلاح:

   ```bash
   git switch main
   git cherry-pick ea2896c
   ```

   ```text
   [main 8a0be69] fix: urgent bug
    1 file changed, 1 insertion(+)
   ```

   يبقى الـCommit غير المنتهي على `feature`؛ نُسخ الإصلاح فقط، بالـHash الجديد `8a0be69`.

3. لتسجيل من أين جاء الـCommit — وهو مفيد عند Backport — أضف `-x`. يلحق Git سطرًا بالرسالة:

   ```bash
   git cherry-pick -x ea2896c
   ```

   ```text
   fix: urgent bug

   (cherry picked from commit ea2896ca1d45a931d8f9194b892f4b07f529d077)
   ```

4. لتطبيق التغييرات دون Commit، لتعدّلها أولًا:

   ```bash
   git cherry-pick -n ea2896c
   ```

   توضع التغييرات في Staging Area؛ راجعها بـ`git status` واعمل Commit عندما تكون جاهزًا.

5. يمكن انتقاء Commits عدة دفعة واحدة، كقائمة أو كنطاق. النطاق `A..B` ينتقي الـCommits بعد `A` حتى `B` شاملًا إياه، الأقدم أولًا:

   ```bash
   git cherry-pick ea2896c 9f31c2a
   git cherry-pick main..feature
   ```

6. إن تعارض الـCommit المنسوخ مع الـBranch الخاص بك، يتوقف Git كما في الدمج تمامًا. حلّ الملفات، وضعها في Staging Area، وتابع — أو ألغِ:

   ```bash
   git add app.txt
   git cherry-pick --continue
   # or: git cherry-pick --abort
   ```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git cherry-pick <hash>` | نسخ Commit واحد إلى الـBranch الحالي |
| `git cherry-pick <hash1> <hash2>` | نسخ Commits عدة، بالترتيب المعطى |
| `git cherry-pick A..B` | نسخ نطاق الـCommits بعد `A` حتى `B` |
| `git cherry-pick -x <hash>` | النسخ وتسجيل الـHash الأصلي في الرسالة |
| `git cherry-pick -n <hash>` | تطبيق التغييرات في Staging Area، دون Commit |
| `git cherry-pick --continue` | المتابعة بعد حل تعارض |
| `git cherry-pick --skip` | تخطي الـCommit المتعارض حاليًا |
| `git cherry-pick --abort` | الإلغاء واستعادة حالة ما قبل الانتقاء |

## أخطاء شائعة (Common Mistakes)

- **الانتقاء بدل الدمج كعادة:** الـCommits المنسوخة مكررة. عندما تندمج الـBranches لاحقًا، يتعرّف Git عادة على التغيير، لكن الانتقاء الكثيف يجعل الـHistory صعب المتابعة. فضّل دمج الـBranches كاملة؛ وانتقِ للإصلاحات المفردة أو العاجلة أو المنقولة لإصدار أقدم.
- **انتقاء Commit تنقصه التبعيات:** إن كان الإصلاح مبنيًا على Commits أقدم من الـBranch الخاص به، فقد يتعارض الانتقاء أو ينتج كودًا مكسورًا. تحقق مما يحتاجه الـCommit، واختبر بعد الانتقاء.
- **الانتقاء إلى الـBranch الخطأ:** مثل الدمج، ينطبق Cherry-pick على الـBranch الذي أنت عليه حاليًا. تأكد بـ`git branch --show-current` أولًا.
- **توقّع بقاء الـHash كما هو:** النسخة Commit جديد بـHash جديد. استخدم `-x` عندما تريد تسجيل المصدر.
- **نسيان الـCommit بعد `-n`:** مع `-n` لم يُعمل Commit لشيء بعد؛ تجلس التغييرات في Staging Area حتى تعمل لها Commit بنفسك.
- **انتقاء Merge Commit دون `-m`:** يرفض Git لأن للـMerge Commit أبوين ولا يعرف أي جانب يقارن به. هذا نادر؛ فضّل انتقاء الـCommits المفردة بدلًا من ذلك.

## تمرين (Exercise)

1. في مشروع تجريبي، أنشئ Branch باسم `feature` فيه Commitان: «fix» وتغيير «unfinished».
2. انتقل إلى `main`، واعمل Commit لشيء غير مرتبط، ثم انتقِ الإصلاح فقط. تحقق بـ`git log --oneline` وبعرض الملفات.
3. أنشئ Branch باسم `release` من Commit أقدم وانتقِ الإصلاح إليه بـ`-x`؛ واقرأ الرسالة الناتجة بـ`git log -1`.
4. انتقِ Commit يتعارض مع `main`، ثم ألغِه بـ`git cherry-pick --abort`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-cherry-pick](https://git-scm.com/docs/git-cherry-pick)

---

[السابق: Interactive Rebase](17-interactive-rebase.md) · [فهرس مسار Git](README.md) · [التالي: العمل على Worktrees متعددة — `git worktree`](19-working-with-multiple-worktrees.md)
