# الدرس 36: Pushing Changes — `git push`

[English version](../../en/git/36-pushing-changes.md)

## ما هو؟

أمر `git push` يرفع Local Commits عندك إلى Remote Branch، فينشر عملك حتى يستطيع الزملاء جلبه (Fetch) وحتى يكون له نسخة احتياطية (Backup) خارج جهازك.

Push يحرّك Commits، لا ملفات: لا يُرسل إلا العمل الذي عملت له **Commit**. أما التغييرات غير الملتزمة (Uncommitted) والملفات Untracked فتبقى كما هي بالضبط.

يقبل Git الـPush فقط إذا كان **Fast-forward** للـRemote Branch — أي إن Remote Branch ليس عنده Commits ليست عندك أصلًا. فإذا دفع زميل في هذه الأثناء، يُرفض Push عندك حتى لا يُكتب فوق عمله بصمت أبدًا.

```mermaid
flowchart LR
    A["Commits عندك<br/>على Local main"] -->|git push| B["Remote main<br/>Fast-forward"]
    C["زميل دفع أولًا"] -.->|"Push مرفوض:<br/>اعمل Fetch أولًا"| A
```

## لماذا تحتاجه؟

- لمشاركة العمل المنتهي مع فريقك وجعله متاحًا للمراجعة (Review) في Pull Request.
- لعمل نسخة احتياطية من Commits عندك: العمل الموجود على Laptop عندك فقط على بُعد عطل قرص واحد من الضياع.
- لتشغيل ما يشغّله Remote عند Commits جديدة، مثل CI Checks أو Deployment.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: اعمل Commit، ثم Push

```bash
git add app.txt
git commit -m "feat: add app file"
git push
```

يعمل `git push` وحده عندما يكون عند Branch الحالي عندك **Upstream** Branch مُعدّ (الدرس 39) — وهو تلقائي للـBranches التي عملت لها Clone أو دفعتها بـ`-u`. والمخرجات تؤكد ما تحرك:

```text
To https://github.com/username/repository.git
   471c9e8..0dd6668  main -> main
```

تقدّم `main` على Remote من `471c9e8` إلى `0dd6668`. وإذا كان كل شيء منشورًا أصلًا، يجيب Git ‏`Everything up-to-date`.

### الخطوة 2: أول Push لمشروع جديد

Branch لم يُدفع أبدًا ليس عنده Upstream بعد، فيتوقف `git push` وحده ويخبرك بالأمر الدقيق الذي تشغّله:

```text
fatal: The current branch main has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin main
```

شغّله مرة واحدة — `git push -u origin main` هو الصيغة المختصرة — ويعمل `git push` وحده من بعدها. وهذا مشروح بالتفصيل في الدرس التالي.

### الخطوة 3: عندما يُرفض Push

إذا دفع زميل إلى نفس Branch بينما كنت تعمل، يُرفض Push عندك:

```text
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/username/repository.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
```

هذا Git يحمي Commits زميلك، وليس خطأ في عملك. والحل دائمًا نفس الإيقاع:

```bash
git pull    # integrate their commits (merge or rebase, Lesson 35)
git push    # now your push is a fast-forward again
```

حل أي Conflict أثناء Pull، ثم ادفع. ولا تفرض طريقك أبدًا متجاوزًا هذا الرفض على Branch مشترك — وهذا ما يحرص عليه الدرس 41.

### معاينة Push (Previewing a Push)

```bash
git push --dry-run
```

هذا يعرض ما كان سيُرسل دون إرسال أي شيء.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git push` | دفع Branch الحالي إلى Upstream Branch الخاص به |
| `git push origin main` | دفع Local `main` إلى `main` على `origin`، صراحة |
| `git push -u origin main` | أول Push: النشر وتحديد Upstream Branch |
| `git push --dry-run` | معاينة ما كان سيُدفع، دون إرسال شيء |
| `git status -sb` | عرض كم Commit أنت متقدم عن Upstream |

## أخطاء شائعة (Common Mistakes)

- **الدفع قبل Commit:** العمل Uncommitted وUntracked لا يُدفع أبدًا. إذا كان `git status` ما زال يعرض تغييراتك، اعمل لها Commit أولًا.
- **معاملة الرفض كفشل تفرض تجاوزه:** ‏`(fetch first)` و`(non-fast-forward)` يعنيان أن عند Remote عملًا ينقصك. اعمل Pull وادمج ثم ادفع — ولا تلجأ إلى `--force`.
- **الدفع من Branch خاطئ:** ‏`git push` ينشر Branch الذي تقف عليه. تحقق بـ`git branch` أو `git status -sb` أولًا، خصوصًا قبل دفع `main`.
- **افتراض أن Push ناجحًا يعني أن العمل دُمج:** دفع Feature Branch ينشره فقط. يصل إلى `main` عبر Merge أو Pull Request.
- **دفع أسرار (Secrets) "مرة واحدة فقط":** Commit المدفوع يُنسخ إلى كل Clone ويبقى في History حتى لو حذفت الملف لاحقًا. أبقِ الأسرار خارج Commits تمامًا.

## تمرين (Exercise)

1. في Repository تجريبي مرتبط بـRemote، اعمل Commit لتغيير وادفعه بـ`git push` وحده. اقرأ سطر `old..new main -> main`.
2. شغّل `git push` من جديد وتأكد من `Everything up-to-date`.
3. اعمل تغييرًا دون Commit وشغّل `git push --dry-run`؛ تأكد أنه لا يُرسل شيء، ثم اعمل Commit وادفع فعليًا.
4. باستخدام نسختي Clone لنفس Repository، اعمل Commit في كليهما، وادفع من الأول، وحاول الدفع من الثاني. اقرأ الرفض، ثم تعافَ بـ`git pull` يليه `git push`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Pro Git: Working with Remotes](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes)

---

[السابق: سحب التحديثات — `git pull`](35-pulling-updates.md) · [فهرس مسار Git](README.md) · [التالي: دفع Branch جديد — `git push -u origin branch`](37-pushing-a-new-branch.md)
