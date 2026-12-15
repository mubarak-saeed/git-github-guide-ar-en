# الدرس 42: Lightweight Tags

[English version](../../en/git/42-lightweight-tags.md)

## ما هو؟

Tag اسم ثابت يشير إلى Commit محدد واحد، مثل علامة مرجعية (Bookmark) في History عندك. وعلى عكس Branch، Tag لا يتحرك عندما تعمل Commits جديدة: يبقى على Commit الذي علّمته.

**Lightweight Tag** أبسط نوع من Tags. ليس أكثر من اسم يشير مباشرة إلى Commit — لا رسالة، لا مؤلف (Author)، لا تاريخ خاص به. تنشئه بـ`git tag <name>`:

```bash
git tag v1.0.0
```

```mermaid
flowchart LR
    A["main يتحرك<br/>مع Commits جديدة"] --> B["commit C"]
    C["tag v1.0.0<br/>يبقى ثابتًا"] --> D["commit B"]
    B --> E["commit A"]
    D --> E
```

## لماذا تحتاجه؟

- لتعليم نقطة مهمة في History، مثل Release، حتى تستطيع العودة إليها بالاسم بدل تذكّر Commit Hash.
- لإعطاء Release اسمًا مقروءًا مثل `v1.0.0` تستطيع عمل Checkout له أو مقارنته أو نشره (Deploy) لاحقًا.
- لعلامات مرجعية سريعة وشخصية لا تحتاج فيها رسالة أو معلومات إضافية مرفقة.

## مثال عملي خطوة خطوة (Practical Example)

### تعليم Commit الحالي بـTag

بعد عمل Commit للنسخة التي تريد تعليمها:

```bash
git tag v1.0.0
```

هذا يعلّم Commit الذي يشير إليه `HEAD` حاليًا. لا يُطبع شيء عند النجاح.

### عرض Tags (Listing Tags)

```bash
git tag
```

```text
v1.0.0
```

لعرض Tags المطابقة لنمط فقط، استخدم `-l` مع Wildcard:

```bash
git tag -l "v1.*"
```

### تعليم Commit أقدم بـTag

تستطيع تعليم أي Commit، لا الأحدث فقط، بإضافة Hash الخاص به (أو مرجع مثل `HEAD~2`):

```bash
git log --oneline
git tag v0.9.0 HEAD~2
```

### رؤية Tags في History

```bash
git log --oneline --decorate
```

```text
567ae36 (HEAD -> main) fix: another
0d3c998 fix: small fix
15575e4 (tag: v1.0.0, origin/main) feat: first release
```

وسم `(tag: v1.0.0)` يعرض بالضبط أي Commit يشير إليه Tag.

### عمل Checkout لـTag

```bash
git checkout v1.0.0
```

هذا يضعك في حالة "Detached HEAD": تنظر إلى تلك النسخة بالضبط، لكنك لست على أي Branch. لا بأس به لفحص Release قديم أو بنائه. وللعودة إلى عملك:

```bash
git switch main
```

وإذا أردت بدء إصلاح شيء من ذلك Release، أنشئ Branch من Tag بدلًا من ذلك:

```bash
git switch -c hotfix-1.0 v1.0.0
```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git tag v1.0.0` | إنشاء Lightweight Tag على Commit الحالي |
| `git tag v0.9.0 HEAD~2` | تعليم Commit أقدم بـTag |
| `git tag` | عرض كل Tags |
| `git tag -l "v1.*"` | عرض Tags المطابقة لنمط |
| `git log --oneline --decorate` | عرض Tags بجانب Commits الخاصة بها |
| `git checkout v1.0.0` | فحص النسخة المعلّمة بـTag (Detached HEAD) |
| `git switch -c hotfix v1.0.0` | بدء Branch جديد من Tag |

## أخطاء شائعة (Common Mistakes)

- **توقّع أن يتحرك Tag مثل Branch:** لا يفعل. Commits الجديدة تحرّك `main` إلى الأمام؛ و`v1.0.0` يبقى على Commit الذي علّمته. هذه هي النقطة كلها.
- **التعليم بـTag قبل Commit:** Tag يشير إلى Commit، فالتغييرات غير الملتزمة (Uncommitted) غير مشمولة. اعمل Commit أولًا، ثم Tag.
- **العمل في Detached HEAD وفقدان Commits:** Commits التي تعملها بعد `git checkout v1.0.0` لا تنتمي إلى أي Branch وقد تضيع عندما تنتقل بعيدًا. أنشئ Branch من Tag إذا نويت عمل Commit.
- **افتراض أن Tag على GitHub أصلًا:** Tags محلية حتى تدفعها. هذا موضوع الدرس 44.
- **استخدام Lightweight Tags لـReleases عامة:** لا تحمل رسالة ولا تاريخًا ولا صاحب Tag (Tagger). للـReleases التي تشاركها مع آخرين، فضّل Annotated Tags — الدرس التالي.

## تمرين (Exercise)

1. في مشروع تجريبي، اعمل Commitين أو ثلاثة.
2. علّم أحدث Commit بـ`git tag v1.0.0` وواحدًا أقدم بـ`git tag v0.9.0 HEAD~1`.
3. شغّل `git tag` و`git log --oneline --decorate` وتأكد أن كل Tag على Commit الصحيح.
4. اعمل Checkout لـ`v0.9.0`، وانظر إلى الملفات، ثم عد بـ`git switch main`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)
- [Git documentation: Tagging basics (Pro Git)](https://git-scm.com/book/en/v2/Git-Basics-Tagging)

---

[السابق: Safe Force Push — `git push --force-with-lease`](41-safe-force-push.md) · [فهرس مسار Git](README.md) · [التالي: Annotated Tags](43-annotated-tags.md)
