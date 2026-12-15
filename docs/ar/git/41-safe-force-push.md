# الدرس 41: Safe Force Push — `git push --force-with-lease`

[English version](../../en/git/41-safe-force-push.md)

## ما هو؟

أحيانًا تعيد كتابة Commit دفعته أصلًا — تعدّل رسالته (Amend)، أو تعمل Rebase لFeature Branch عندك على `main` أحدث، أو تعمل Squash لـCommits. History المعاد كتابته لم يعد Fast-forward من Remote Branch، فيُرفض Push العادي (الدرس 36).

أمر `git push --force` سيكتب فوق Remote Branch دون قيد أو شرط — بما في ذلك Commits دفعها زميل قبل خمس دقائق ولم ترها أبدًا. وهكذا يُدمَّر العمل.

أمر `git push --force-with-lease` هو النسخة الآمنة. يكتب فوق Remote Branch **فقط إذا كان Remote Branch ما زال بالضبط حيث رأيته آخر مرة** (سجل `origin/<branch>` عندك). فإذا دفع شخص آخر في هذه الأثناء، يفشل فحص Lease، ويُرفض Push، ولا يضيع شيء.

```mermaid
flowchart LR
    A["أعدت كتابة Branch عندك<br/>Amend / Rebase / Squash"] --> B{"Remote Branch ما زال<br/>حيث رأيته آخر مرة؟"}
    B -->|"نعم"| C["Force Push ينجح<br/>Forced Update"]
    B -->|"لا: زميل دفع"| D["مرفوض: Stale Info<br/>اعمل Fetch وأعد التفكير"]
```

## لماذا تحتاجه؟

- لنشر رسالة Commit معدّلة أو سلسلة Commits منظّفة على Feature Branch الخاص بك.
- لتحديث Pull Request Branch بعد عمل Rebase له على أحدث `main`.
- لفعل كل ذلك دون أي خطر محو Commits زميل بصمت — Lease يجعل الكتابة فوق مشروطة بأن لا أحد غيرك لمس Branch.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: أعد كتابة Commit مدفوع

دفعت Commit فيه خطأ مطبعي (Typo) في رسالته:

```bash
git commit --amend -m "fix: typo in message"
git push
```

يُرفض Push العادي، لأن Commit المعدّل عندك وCommit الأصلي على Remote تباعدا:

```text
 ! [rejected]        main -> main (non-fast-forward)
```

### الخطوة 2: اعمل Force Push مع Lease

```bash
git push --force-with-lease
```

```text
To https://github.com/username/repository.git
 + 265f82e...2257142 main -> main (forced update)
```

علامة `+` و`(forced update)` تدلان على إعادة كتابة History على Remote. نجح لأن Remote Branch كان ما زال عند Commit الذي توقعته — لم يدفع أحد غيرك.

### الخطوة 3: عندما يحميك Lease

تخيّل الآن أن زميلًا دفع Commit جديدًا إلى نفس Branch بعد آخر Fetch عندك، وأنت تعدّل وتعمل Force Push من جديد:

```bash
git push --force-with-lease
```

```text
 ! [rejected]        main -> main (stale info)
error: failed to push some refs to 'https://github.com/username/repository.git'
```

‏`(stale info)` تعني: Remote Branch **ليس** حيث رأيته آخر مرة. صورتك عن Remote قديمة، فيرفض Git الكتابة فوق عمل لم تره. هذا الرفض هو الميزة تعمل كما صُممت.

الاستجابة الصحيحة هي النظر قبل تقرير أي شيء:

```bash
git fetch
git log --oneline HEAD..origin/main
```

الآن تستطيع رؤية Commit زميلك ودمجه بشكل صحيح — عادة بعمل Rebase لعملك المعاد كتابته فوقه — بدل محوه.

### الصيغة الصريحة (The Explicit Form)

تستطيع ذكر Commit الدقيق الذي تتوقع أن يكون Remote Branch عنده:

```bash
git push --force-with-lease=feature/login:<expected-commit>
```

عندها ينجح Push فقط إذا كان `feature/login` على Remote ما زال عند `<expected-commit>`. هذه أشد الصيغ وهي مفيدة في Scripts، حيث يجب تثبيت "حيث رأيته آخر مرة" بدقة.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git push --force-with-lease` | الكتابة فوق Remote Branch فقط إذا لم يتحرك منذ آخر Fetch عندك |
| `git push --force-with-lease=feature/login:<commit>` | الكتابة فوق فقط إذا كان Remote Branch بالضبط عند `<commit>` |
| `git fetch` | تحديث صورتك عن Remote بعد رفض `(stale info)` |
| `git log --oneline HEAD..origin/main` | رؤية Commits التي ظهرت على Remote |
| `git push --force` | كتابة فوق دون قيد — تجنّبه؛ قد يمحو عمل الزملاء |

## أخطاء شائعة (Common Mistakes)

- **استخدام `--force` بحكم العادة:** يكتب فوق ما على Remote، مرئيًا كان أم غير مرئي. اجعل `--force-with-lease` الافتراضي عندك؛ لا يوجد تقريبًا سبب أبدًا لتفضيل `--force` وحده.
- **عمل Fetch قبل Force Push مباشرة لـ"إصلاح" Lease قديم:** Fetch جديد يحدّث توقعك، فيمر Lease — وتكتب فوق Commit زميلك على أي حال. بعد `(stale info)`، افحص Commits الجديدة وادمجها؛ لا تعيد تسليح Lease فقط.
- **عمل Force Push لBranch مشترك مثل `main`:** حتى مع Lease، إعادة كتابة `main` تكسر كل Clone سحبه أصلًا. اعمل Force Push لFeature Branches الخاصة بك فقط، وقبل دمجها فقط. (المثال أعلاه استخدم Repository تجريبيًا؛ في مشروع حقيقي هذا مكانه Feature Branch.)
- **إعادة كتابة Commits بنى آخرون عملًا عليها:** إذا تفرّع زميل من Commits المدفوعة عندك، إعادة كتابتك تترك Branch عنده عالقًا. نسّق أولًا، أو تجنّب إعادة الكتابة بمجرد اعتماد آخرين على History.
- **توقّع أن يفحص Lease المحتوى (Content):** يفحص فقط أن مؤشر Remote Branch حيث تتوقع. لا يستطيع معرفة إن كانت الكتابة فوق فكرة جيدة — ذلك الحكم ما زال لك.

## تمرين (Exercise)

1. في Repository تجريبي، ادفع Commit، وعدّل رسالته بـ`git commit --amend`، وتأكد أن `git push` وحده مرفوض.
2. انشر التعديل بـ`git push --force-with-lease` واقرأ سطر `(forced update)`.
3. باستخدام نسختي Clone، ادفع Commit جديدًا من Clone الثاني. في Clone الأول — دون Fetch — عدّل من جديد وحاول `git push --force-with-lease`. تأكد أنه مرفوض بـ`(stale info)`.
4. في Clone الأول، شغّل `git fetch` و`git log --oneline HEAD..origin/main` لترى Commit الذي حماه Lease.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Pro Git: Rebasing — The Perils of Rebasing](https://git-scm.com/book/en/v2/Git-Branching-Rebasing)

---

[السابق: مزامنة Fork](40-syncing-a-fork.md) · [فهرس مسار Git](README.md) · [التالي في الخطة: فهرس مسار Git — الدرس 42 قادم](README.md)
