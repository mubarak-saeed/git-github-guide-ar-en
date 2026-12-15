# الدرس 40: Syncing a Fork

[English version](../../en/git/40-syncing-a-fork.md)

## ما هو؟

**Fork** هو نسختك الخاصة من Repository شخص آخر على GitHub. تدفع تغييراتك إلى Fork عندك وتقترحها على المشروع الأصلي بـPull Request.

المشروع الأصلي يبقى يتحرك بينما تعمل، فيتأخر Fork عندك تدريجيًا. **مزامنة Fork** (Syncing a Fork) تعني جعل Branch عندك في Fork (عادة `main`) محدّثًا مع Branch في Repository الأصلي.

يشارك Remoteان، وإبقاؤهما مميزين هو الدرس كله:

- `origin` — **Fork عندك**. تستطيع الدفع إليه.
- `upstream` — **المشروع الأصلي**. تستطيع الجلب (Fetch) منه فقط.

```mermaid
flowchart LR
    A["المشروع الأصلي<br/>upstream"] -->|"git fetch upstream"| B["Clone المحلي عندك"]
    B -->|"git merge upstream/main"| B
    B -->|"git push origin main"| C["Fork عندك<br/>origin"]
    C -.->|"Pull Request"| A
```

## لماذا تحتاجه؟

- لبناء عمل جديد على أحدث Code للمشروع بدل نسخة قديمة.
- لإبقاء Pull Requests عندك قابلة للدمج: كلما ابتعد Branch عندك عن `main` الأصلي، زادت Conflicts التي تواجهها.
- لأخذ إصلاحات وميزات دمجها المشروع منذ عملت Fork.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: اعمل Clone لـFork عندك

على GitHub، اعمل Fork للمشروع، ثم اعمل Clone لـ**Fork عندك** (لا الأصلي):

```bash
git clone https://github.com/your-username/repository.git
cd repository
git remote -v
```

‏`origin` يشير إلى Fork عندك، كالعادة.

### الخطوة 2: أضف المشروع الأصلي باسم `upstream`

انسخ URL الخاص بـRepository الأصلي من زر **Code** عنده، ثم:

```bash
git remote add upstream https://github.com/original-owner/repository.git
git remote -v
```

يجب أن ترى الآن أربعة أسطر: `origin` (Fork عندك) و`upstream` (الأصلي)، كلٌّ مع URLَي Fetch وPush. لن تدفع إلى `upstream` أبدًا — ليست عندك صلاحية — لكن Git يعرض URL على أي حال.

### الخطوة 3: اجلب أحدث عمل للمشروع الأصلي

```bash
git fetch upstream
```

هذا ينزّل Branches الأصلي بأسماء `upstream/main` و`upstream/<branch>` وهكذا، دون أن يمس ملفاتك (الدرس 34). انظر ما الجديد:

```bash
git log --oneline main..upstream/main
```

### الخطوة 4: ادمج `upstream/main` في `main` عندك

```bash
git switch main
git merge upstream/main
```

إذا لم تعمل Commit لأي شيء من عندك على `main` — العادة الموصى بها — فهذا Fast-forward نظيف. أما إذا عملت Commit على `main`، فتحصل على Merge (وربما Conflicts تحلّها)، وهذا بالضبط سبب أن عمل Feature مكانه Branch خاص به، لا `main` في Fork عندك.

### الخطوة 5: ادفع `main` المزامَن إلى Fork عندك

```bash
git push origin main
```

Fork عندك على GitHub محدّث الآن مع المشروع الأصلي. والإيقاع الكامل، بعد إعداد `upstream`، ثلاثة أوامر فقط:

```bash
git fetch upstream
git merge upstream/main   # while on main
git push origin main
```

### اختصار GitHub (The GitHub Shortcut)

يستطيع GitHub مزامنة Default Branch في Fork عندك من واجهة الويب: افتح Fork عندك، وإذا كان متأخرًا، انقر **Sync fork**، ثم **Update branch**. هذا يحدّث Fork على GitHub؛ وما زلت تشغّل `git pull` محليًا لجلب النتيجة إلى Clone عندك. طريقة سطر الأوامر أعلاه تعمل لأي Branch وتعرض لك بالضبط ما هو قادم، فتستحق أن تعرفها أولًا.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git clone https://github.com/your-username/repository.git` | Clone لـFork عندك؛ `origin` يشير إليه |
| `git remote add upstream https://github.com/original-owner/repository.git` | ربط المشروع الأصلي باسم `upstream` |
| `git remote -v` | التحقق أن `origin` هو Fork عندك و`upstream` هو الأصلي |
| `git fetch upstream` | تنزيل أحدث Branches للمشروع الأصلي |
| `git log --oneline main..upstream/main` | معاينة ما عند الأصلي وينقصك |
| `git switch main` | الوقوف على Branch الذي ستزامنه |
| `git merge upstream/main` | دمج `main` الأصلي في `main` عندك |
| `git push origin main` | نشر Branch المزامَن إلى Fork عندك |

## أخطاء شائعة (Common Mistakes)

- **عمل Clone للأصلي بدل Fork عندك:** عندها يشير `origin` إلى Repository لا تستطيع الدفع إليه، ويفشل كل Push بخطأ صلاحية (Permission). تحقق بـ`git remote -v`؛ وأصلح URL بـ`git remote set-url` عند الحاجة.
- **محاولة الدفع إلى `upstream`:** ليست عندك صلاحية كتابة على المشروع الأصلي — لهذا توجد Pull Requests. ادفع إلى `origin` فقط.
- **عمل Commit لعملك على `main` في Fork عندك:** المزامنة عندها تتطلب Merges وتخاطر بـConflicts. أبقِ `main` مرآة نظيفة لـ`upstream/main` واعمل عملك على Feature Branches.
- **مزامنة Fork على GitHub لكن ليس محليًا (أو العكس):** زر **Sync fork** يحدّث GitHub فقط؛ و`git pull` يحدّث Clone عندك. النسختان تحتاجان التحديث.
- **نسيان المزامنة قبل بدء عمل جديد:** Feature تفرّع من `main` عمره شهر يرث شهرًا من الانحراف (Drift). اجلب وزامن أولًا، ثم تفرّع.

## تمرين (Exercise)

1. اعمل Fork لـRepository عام صغير على GitHub (أو حاكِ واحدًا محليًا: اثنين من Bare Repository، واحد يعمل كالأصلي وواحد كـFork، إضافة إلى Clone للـFork).
2. اعمل Clone لـFork عندك وأضف الأصلي باسم `upstream`. تحقق من الـRemoteَين بـ`git remote -v`.
3. اعمل Commit جديدًا في المشروع الأصلي (في المحاكاة، ادفع واحدًا من Clone ثانٍ للأصلي).
4. في Clone الخاص بـFork عندك، شغّل `git fetch upstream`، وعاين بـ`git log --oneline main..upstream/main`، وادمج `upstream/main` في `main`، وادفع إلى `origin`.
5. تأكد أن `main` في Fork عندك يطابق الآن الأصلي، مثلًا بـ`git log --oneline -3` في كليهما.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git وGitHub الرسمي:

- [GitHub Docs: Syncing a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork)
- [GitHub Docs: Configuring a remote repository for a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/configuring-a-remote-repository-for-a-fork)
- [Git documentation: git-remote](https://git-scm.com/docs/git-remote)
- [Git documentation: git-fetch](https://git-scm.com/docs/git-fetch)

---

[السابق: Upstream Branches](39-upstream-branches.md) · [فهرس مسار Git](README.md) · [التالي: Safe Force Push — `git push --force-with-lease`](41-safe-force-push.md)
