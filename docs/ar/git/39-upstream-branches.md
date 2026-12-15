# الدرس 39: Upstream Branches

[English version](../../en/git/39-upstream-branches.md)

## ما هو؟

**Upstream Branch** (ويسمى أيضًا علاقة Tracking Branch) هو Remote Branch المرتبط به Local Branch عندك. وهو يجيب عن ثلاثة أسئلة لـGit:

- من أين يجلب `git pull` وحده ويدمج؟
- إلى أين يرسل `git push` وحده هذا Branch؟
- مقارنة بماذا يعدّ `git status` ‏"ahead" و"behind"؟

لقد قابلت Upstreams مرتين أصلًا دون تسميتهما: Clone يجعل `main` يتابع `origin/main`، و`git push -u origin feature/login` (الدرس 37) يجعل `feature/login` يتابع `origin/feature/login`. هذا الدرس يعرض كيفية فحص ذلك الرابط، وتحديده يدويًا، وحذفه.

```mermaid
flowchart LR
    A["Local feature/profile"] -->|"Upstream:<br/>origin/feature/profile"| B["Remote Branch"]
    A -.->|"git status: ahead 1"| B
    B -.->|"git pull / git push<br/>لا يحتاجان وسائط"| A
```

## لماذا تحتاجه؟

- حتى يعمل `git pull` و`git push` اليوميان دون وسائط (Arguments) ودون تخمين.
- حتى يستطيع `git status` تحذيرك أنك متقدم (Ahead) (Commits غير مدفوعة) أو متأخر (Behind) (Commits غير مسحوبة).
- لإصلاح Branch دُفع دون `-u`، أو يتابع Remote Branch خاطئًا بعد إعادة تسمية.
- لفهم رسائل مثل `[origin/feature/login: gone]` بدل الحيرة منها.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: اعرض كل Branch وUpstream الخاص به

```bash
git branch -vv
```

```text
  feature/login   9656198 [origin/feature/login: gone] feat: login page
* feature/profile b86cd89 [origin/feature/profile] feat: profile
  main            6152013 [origin/main] Merge branch 'main'
```

الجزء بين القوسين هو Upstream. وBranch دون قوسين ليس عنده Upstream. و`: gone` تعني أن Upstream Branch حُذف على Remote (الدرس 38) — Local Branch عندك يتابع الآن شبحًا وهو عادة جاهز للحذف.

أمر `git status -sb` يعرض نفس الرابط لBranch الحالي، مع العدّ:

```text
## feature/profile...origin/feature/profile [ahead 1]
```

### الخطوة 2: اسأل Git عن Upstream مباشرة

```bash
git rev-parse --abbrev-ref --symbolic-full-name @{u}
```

```text
origin/feature/profile
```

‏`@{u}` (أو `@{upstream}`) هو اختصار Git لـ"Upstream الخاص بBranch الحالي". يعمل في أوامر كثيرة، مثلًا `git log --oneline @{u}..HEAD` يعرض Commits غير المدفوعة عندك.

### الخطوة 3: حدّد Upstream يدويًا

إذا كان Branch موجودًا على Remote أصلًا لكن الرابط مفقود — مثلًا دفعت دون `-u`، أو أنشأت Local Branch من Remote Branch — اربطه صراحة:

```bash
git branch --set-upstream-to=origin/feature/profile
```

```text
branch 'feature/profile' set up to track 'origin/feature/profile'.
```

الصيغة المختصرة هي `git branch -u origin/feature/profile`. وانتبه للفرق عن الدرس 37: ‏`git push -u` ينشر **ويربط**؛ أما `git branch -u` فيربط فقط بـRemote Branch موجود أصلًا في سجلاتك (شغّل `git fetch` أولًا إذا لم يكن موجودًا).

### الخطوة 4: احذف Upstream

```bash
git branch --unset-upstream
```

بعد هذا، يعرض `git status -sb` ‏`## feature/profile` فقط دون عدّ، ويطلب `git push`/`git pull` وحدهما منك تحديد الوجهة من جديد. Branch وCommits الخاصة به لا تُمس — الرابط وحده اختفى.

### أين يُحفظ الرابط؟ (Where the Link Is Stored)

Upstream إعداد عادي (Configuration)، ولهذا يبقى بعد إعادة التشغيل:

```bash
git config --get branch.feature/profile.remote   # origin
git config --get branch.feature/profile.merge    # refs/heads/feature/profile
```

نادرًا ما تعدّل هذه يدويًا؛ الأوامر أعلاه تصونها لك.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git branch -vv` | عرض Local Branches مع Upstreams وAhead/Behind |
| `git status -sb` | Branch الحالي وUpstream الخاص به وعدّا Ahead/Behind |
| `git push -u origin feature/profile` | نشر Branch جديد وتحديد Upstream الخاص به |
| `git branch --set-upstream-to=origin/feature/profile` | الربط بـRemote Branch موجود |
| `git branch -u origin/feature/profile` | صيغة مختصرة لـ`--set-upstream-to` |
| `git branch --unset-upstream` | حذف رابط Upstream، مع بقاء Branch |
| `git rev-parse --abbrev-ref --symbolic-full-name @{u}` | طباعة Upstream الخاص بBranch الحالي |
| `git log --oneline @{u}..HEAD` | عرض Commits غير المدفوعة بعد |

## أخطاء شائعة (Common Mistakes)

- **دفع Branch جديد دون `-u`:** Branch منشور لكن غير مرتبط، فيبقى `git push` وحده يفشل برسالة "no upstream branch". أصلحه بـ`git branch -u origin/<branch>`، أو ادفع مرة أخرى بـ`-u`.
- **متابعة Branch خاطئ:** ربط `feature/profile` بـ`origin/main` يجعل عدّ Status وPull بلا معنى أو خطيرين. Upstream يجب أن يكون دائمًا تقريبًا Branch بنفس الاسم على Remote.
- **تجاهل `[gone]`:** يعني أن Remote Branch حُذف، عادة بعد Merge. Local Branch عندك عمل منتهٍ — احذفه بدل دفعِه عائدًا إلى الحياة بالصدفة.
- **توقّع أن Ahead/Behind حيّان:** العدّ يقارن بآخر Fetch عندك. شغّل `git fetch` قبل الثقة بـ"behind".
- **الخلط بين Upstream وRemote المسمى `upstream`:** في سير عمل Fork (الدرس التالي)، ‏`upstream` أيضًا **اسم Remote** شائع. Upstream *Branch* هو رابط Tracking؛ أما `upstream` *Remote* فعنوان. فكرتان مرتبطتان لكنهما شيئان مختلفان.

## تمرين (Exercise)

1. في Repository تجريبي، أنشئ `feature/profile`، واعمل Commit، وتحقق بـ`git branch -vv` — تأكد أنه ليس عنده Upstream وأن `git status -sb` لا يعرض عدًّا.
2. انشره بـ`git push -u origin feature/profile` وتحقق بـ`git branch -vv` من جديد.
3. اعمل Commit مرة أخرى وتأكد أن `git status -sb` يبلّغ `[ahead 1]`؛ واعرض Commit غير المدفوع بـ`git log --oneline @{u}..HEAD`.
4. شغّل `git branch --unset-upstream`، ولاحظ فشل `git push` وحده، ثم أعد الرابط بـ`git branch -u origin/feature/profile` وادفع.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-branch](https://git-scm.com/docs/git-branch)
- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Pro Git: Remote Branches](https://git-scm.com/book/en/v2/Git-Branching-Remote-Branches)

---

[السابق: حذف Remote Branch](38-deleting-a-remote-branch.md) · [فهرس مسار Git](README.md) · [التالي: مزامنة Fork](40-syncing-a-fork.md)
