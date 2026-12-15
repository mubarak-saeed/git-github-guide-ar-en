# الدرس 45: Deleting Tags Locally and Remotely

[English version](../../en/git/45-deleting-tags-locally-and-remotely.md)

## ما هو؟

حذف Tag له نصفان منفصلان:

1. **محليًا:** ‏`git tag -d v1.0.0` يحذف Tag من جهازك.
2. **عن بُعد (Remotely):** ‏`git push origin --delete v1.0.0` يحذفه من Remote.

فعل نصف واحد فقط يترك Tag حيًّا في المكان الآخر — و`git fetch --tags` أو `git push --tags` لاحق قد يعيده.

```mermaid
flowchart LR
    A["git tag -d v1.0.0"] --> B["اختفى محليًا"]
    C["git push origin --delete v1.0.0"] --> D["اختفى على Remote"]
    B --> E["محذوف بالكامل"]
    D --> E
```

## لماذا تحتاجه؟

- لحذف Tag أُنشئ بالخطأ، مثلًا على Commit خاطئ، قبل أن يعتمد عليه أحد.
- لتنظيف Test Tags أو Tags مؤقتة دُفعت بالصدفة.
- لإيقاف Release Tag معطّل حتى لا ينشر أحد منه (عادة مع نشر نسخة مُصلحة).

## مثال عملي خطوة خطوة (Practical Example)

### حذف Local Tag

```bash
git tag -d v1.0.0
```

```text
Deleted tag 'v1.0.0' (was 15575e4)
```

Commit نفسه لا يُحذف؛ الاسم الذي يشير إليه فقط يُحذف.

### حذف Remote Tag

```bash
git push origin --delete v1.0.0
```

```text
To https://github.com/you/project.git
 - [deleted]         v1.0.0
```

صيغة أقدم مكافئة قد تراها في Scripts موجودة:

```bash
git push origin :refs/tags/v1.0.0
```

### التنظيف الكامل، بالترتيب

```bash
git tag -d v1.0.0
git push origin --delete v1.0.0
git ls-remote --tags origin
```

الأمر الأخير يتحقق أن Tag اختفى فعلًا من Remote.

### عندما ما زال عند زميل Tag المحذوف

حذف Remote Tag لا يحذفه من أجهزة أشخاص آخرين. فإذا شغّل زميل لاحقًا `git push --tags`، يعود Tag. ولـTag يجب أن يبقى محذوفًا، أخبر الفريق أن يحذفوه محليًا أيضًا:

```bash
git tag -d v1.0.0
git fetch origin --prune --prune-tags
```

‏`--prune-tags` يحذف Local Tags التي لم تعد موجودة على Remote (عند جلب كل Tags).

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git tag -d v1.0.0` | حذف Tag محليًا |
| `git push origin --delete v1.0.0` | حذف Tag على Remote |
| `git push origin :refs/tags/v1.0.0` | صيغة أقدم لحذف Remote Tag |
| `git ls-remote --tags origin` | التحقق أي Tags ما زالت عند Remote |
| `git fetch origin --prune --prune-tags` | حذف Local Tags المحذوفة على Remote |

## أخطاء شائعة (Common Mistakes)

- **الحذف محليًا فقط:** Tag يبقى على GitHub للجميع. تحقق دائمًا من النصفين.
- **الحذف عن بُعد فقط:** نسختك المحلية تبقى، و`git push --tags` مستقبلي يعيده إلى الحياة على Remote.
- **حذف Release Tag منشور بلا مبالاة:** أشخاص آخرون وScripts وDeployments قد يشيرون إلى تلك النسخة. فضّل نشر نسخة مُصلحة جديدة (مثلًا `v1.0.1`) وترك Tag القديم مكانه، ما لم يكن Tag نفسه خاطئًا أو خطيرًا.
- **توقّع أن يمحو الحذف Commit أو ملفات Release:** حذف Tag يحذف الاسم فقط. Commit يبقى في History، وGitHub Release المبني من Tag يحتاج حذفه منفصلًا على GitHub.
- **إعادة إنشاء نفس اسم Tag على Commit مختلف مباشرة بعد الحذف:** الزملاء الذين ما زال عندهم Tag القديم سيواجهون Conflicts عند Fetch. إذا وجب تغيير نسخة، استخدم رقم نسخة جديدًا.

## تمرين (Exercise)

1. في مشروع تجريبي مع Remote، أنشئ Tag باسم `v9.9.9-test` وادفعه.
2. احذفه محليًا بـ`git tag -d v9.9.9-test`، ثم تحقق بـ`git ls-remote --tags origin` — لاحظ أنه ما زال على Remote.
3. احذفه عن بُعد بـ`git push origin --delete v9.9.9-test` وتحقق من جديد.
4. اجلب بـ`git fetch origin --tags` وتأكد أن Tag لا يعود.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)
- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Git documentation: git-fetch](https://git-scm.com/docs/git-fetch)

---

[السابق: دفع Tags](44-pushing-tags.md) · [فهرس مسار Git](README.md) · [التالي: Semantic Versioning](46-semantic-versioning.md)
