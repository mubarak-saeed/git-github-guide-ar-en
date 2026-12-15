# الدرس 27: Hard Reset — `git reset --hard`

[English version](../../en/git/27-hard-reset.md)

## ما هو؟

أمر `git reset --hard HEAD~1` ينقل الـBranch الخاص بك **Commit واحدًا إلى الخلف** ويجعل Staging Area وWorking Directory **تطابقان تمامًا** ذلك الـCommit الأقدم. تُزال تغييرات الـCommit الملغى من ملفاتك، وتُمحى أي تعديلات غير محفوظة في Commit أيضًا.

> ⚠️ **تحذير — هذا أكثر الـResets تدميرًا.** التغييرات غير المحفوظة في Commit التي يدمّرها `--hard` **تضيع للأبد**: لم يُعمل لها Commit قط، فليس لدى Git نسخة. أما الـCommits الملغاة نفسها فيمكن عادة استردادها بـ`git reflog` (الدرس 29)، لكن العمل غير المحفوظ في Commit لا يمكن.

```mermaid
flowchart LR
    A["... → C1 → C2<br/>(HEAD) + تعديلات غير محفوظة في Commit"] -->|"git reset --hard HEAD~1"| B["... → C1<br/>(HEAD)"]
    B --> C["الملفات تطابق C1 تمامًا<br/>تغييرات C2 والتعديلات: ضاعت"]
```

## لماذا تحتاجه؟

- تجربة محلية في الـCommits ساءت بالكامل وتريد العودة إلى Commit معروف الجودة، متجاهلًا كل ما بعده.
- Working Directory فوضى من تعديلات نصف منتهية وتريد نسخة نظيفة تمامًا من آخر Commit.
- تحتاج التخلي عن Commit محلي بالكامل — لا إبقاء تغييراته في Staging Area (`--soft`) أو خارجها (`--mixed`)، بل محوها من ملفاتك.

## مثال عملي خطوة خطوة (Practical Example)

1. قبل أي شيء آخر، **تحقق مما أنت على وشك تدميره**:

   ```bash
   git status
   git log --oneline
   ```

   إن أظهر `git status` عملًا غير محفوظ في Commit قد تريده، احفظه بـStash أولًا (الدرس 20) أو اعمل له Commit على Branch مؤقت.

2. افترض أن آخر Commit أنشأ `temp.txt` ولديك أيضًا تعديل غير محفوظ في Commit في `app.txt`. ارمِ كليهما:

   ```bash
   git reset --hard HEAD~1
   ```

   يبلّغ Git `HEAD is now at <hash> <message>`. بعد ذلك، لم يعد `temp.txt` موجودًا، ويطابق `app.txt` الـCommit الأقدم، و`git status` نظيف.

3. لمحو التعديلات غير المحفوظة في Commit فقط وإبقاء كل الـCommits، اعمل Reset إلى الـCommit الحالي:

   ```bash
   git reset --hard HEAD
   ```

   > ⚠️ **تحذير:** يحذف هذا كل تعديل في Staging Area وخارجها في الملفات الـTracked، دون تأكيد ودون تراجع. الملفات الـUntracked (`??`) تنجو — إزالة تلك هي `git clean` (الدرس 30).

4. للرجوع إلى Commit أقدم محدد بالـHash الخاص به (من `git log --oneline`):

   ```bash
   git reset --hard <commit-hash>
   ```

> ⚠️ **تحذير — لا تعمل Hard Reset أبدًا لـHistory منشور.** إن كانت الـCommits دُفعت أصلًا وسحبها آخرون، فعمل Reset ثم Force Push يعيد كتابة History مشترك ويكسر Branches زملائك. ولـCommit منشور، استخدم `git revert` (الدرس التالي)، الذي يلغي التغييرات بأمان بـCommit جديد.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git status` | **شغّله دائمًا أولًا** — انظر أي عمل غير محفوظ في Commit سيُدمّر |
| `git reset --hard HEAD~1` | إلغاء آخر Commit ومحو تغييراته من ملفاتك |
| `git reset --hard HEAD` | محو كل التعديلات غير المحفوظة في Commit، مع إبقاء كل Commit |
| `git reset --hard <commit-hash>` | نقل الـBranch إلى Commit محدد ومطابقته تمامًا |
| `git reflog` | العثور على الـCommits الملغاة إن عملت Reset بعيدًا جدًا (الدرس 29) |

## أخطاء شائعة (Common Mistakes)

- **تشغيل `--hard` مع عمل غير محفوظ في Commit ما زلت تحتاجه:** يُحذف فورًا وبشكل دائم. تحقق من `git status` أولًا؛ واحفظ بـStash أو اعمل Commit لأي شيء قد تريده.
- **استخدام `--hard` عندما كان `--soft` أو `--mixed` كافيًا:** إن أردت إعادة عمل الـCommit فقط، تبقي الـResets الألطف تغييراتك. الجأ إلى `--hard` فقط عندما تريد حقًا ضياع التغييرات.
- **عمل Hard Reset لـCommits مدفوعة ثم Force Push:** هذا يعيد كتابة History مشترك. الأخطاء المنشورة تُصلح بـ`git revert`، لا Reset.
- **توقّع اختفاء الملفات الـUntracked:** يؤثر `--hard` على الملفات الـTracked فقط. الملفات الجديدة (`??`) تبقى؛ انظر `git clean` (الدرس 30).
- **افتراض أن الـHard Reset غير قابل للاسترداد بكل الطرق:** الـ*Commits* الملغاة تنجو عادة في Reflog لفترة ويمكن استعادتها (الدرس 29). أما *التعديلات* غير المحفوظة في Commit فلا.

## تمرين (Exercise)

1. في مشروع تجريبي، اعمل Commit، ثم أضف تعديلًا غير محفوظ في Commit إلى ملف Tracked وأنشئ ملفًا Untracked جديدًا.
2. شغّل `git status` وتوقّع ما سيحذفه `git reset --hard HEAD` وما لن يحذفه.
3. شغّله وتأكد من توقّعك.
4. اعمل Commit آخر، ثم أزله بالكامل بـ`git reset --hard HEAD~1`. تأكد بـ`git log --oneline` و`git status`.
5. اعثر على الـCommit المزال في `git reflog` — ستتعلم استعادته في الدرس 29.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-reset](https://git-scm.com/docs/git-reset)
- [Pro Git: Reset Demystified](https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified)

---

[السابق: Mixed Reset — `git reset --mixed`](26-mixed-reset.md) · [فهرس مسار Git](README.md) · [التالي: إلغاء Commit منشور — `git revert`](28-reverting-a-published-commit.md)
