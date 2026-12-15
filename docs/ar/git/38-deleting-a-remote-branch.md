# الدرس 38: Deleting a Remote Branch

[English version](../../en/git/38-deleting-a-remote-branch.md)

## ما هو؟

عندما يُدمج Feature Branch — عادة عبر Pull Request — يكون Branch على Remote قد أدّى مهمته. وحذفه يبقي قائمة Branches في Repository نظيفة ويمنع أي شخص من البناء بالصدفة على عمل قديم.

حذف Remote Branch يتم بـ`git push`، لأنه تغيير تنشره إلى Remote:

```bash
git push origin --delete feature/login
```

هذا يحذف Branch **على Remote** فقط. أما Local Branch عندك بنفس الاسم فشيء منفصل ويبقى حتى تحذفه بنفسك.

```mermaid
flowchart LR
    A["feature/login<br/>دُمج عبر Pull Request"] -->|"git push origin --delete feature/login"| B["Remote Branch محذوف"]
    B -.->|"Local Branch ما زال موجودًا<br/>احذفه منفصلًا"| C["git branch -d feature/login"]
    B -.->|"الزملاء ينظّفون السجلات القديمة"| D["git fetch --prune"]
```

## لماذا تحتاجه؟

- لإبقاء قائمة Branches قابلة للقراءة: عشرات Branches المدموجة تخفي القليلة التي ما زالت نشطة.
- للإشارة بوضوح أن العمل انتهى ودُمج، حتى لا يدفع أحد Commits جديدة عليه.
- للتنظيف بعد نشر Branch بالخطأ أو باسم خاطئ.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: تأكد أن Branch دُمج

قبل الحذف، تأكد أن العمل بأمان في `main` — مثلًا Pull Request يظهر كمدموج على GitHub. حذف Remote Branch غير مدموج قد يترك Commits عالقة لا توجد في أي مكان آخر.

### الخطوة 2: احذف Remote Branch

```bash
git push origin --delete feature/login
```

```text
To https://github.com/username/repository.git
 - [deleted]         feature/login
```

تحقق مما عند Remote فعلًا الآن:

```bash
git ls-remote --heads origin
```

‏`feature/login` لم يعد يظهر في القائمة. (GitHub يقدّم أيضًا زر **Delete branch** على Pull Request المدموج، ويفعل نفس الشيء.)

### الخطوة 3: احذف Local Branch عندك

انتقل بعيدًا عن Branch أولًا — Git لن يحذف Branch الذي تقف عليه:

```bash
git switch main
git branch -d feature/login
```

‏`-d` الصغير هو الحذف الآمن: يرفض إذا احتوى Branch على Commits غير مدموجة في Branch الحالي عندك. فإذا رفض وكنت متأكدًا أن العمل مدموج على Remote (قد يكون `main` المحلي عندك متأخرًا فقط — اعمل `git pull` أولًا)، فصيغة الفرض هي `git branch -D feature/login`.

### الخطوة 4: الزملاء ينظّفون سجلاتهم القديمة

نسخ Clone الأخرى ما زالت تعرض `origin/feature/login` في `git branch -r`، لأن تلك القائمة مجرد سجل من آخر Fetch عندهم. ينظّفونها بـ:

```bash
git fetch --prune
```

```text
 - [deleted]         (none)     -> origin/feature/login
```

بعد Prune، Local Branch الذي كان يتابع Branch المحذوف يعرض `[origin/feature/login: gone]` في `git branch -vv` — وهي إشارة حذف ذلك Local Branch أيضًا.

### الصيغة الأقدم (The Older Syntax)

قد ترى هذه الصيغة ما زالت في أدلة أقدم؛ تفعل نفس الشيء بالضبط:

```bash
git push origin :feature/login
```

الجزء الفارغ قبل النقطتين يعني "ادفع لا شيء إلى `feature/login`"، وهذا يحذفه. فضّل صيغة `--delete` الصريحة في العمل الجديد.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git push origin --delete feature/login` | حذف Branch على Remote |
| `git push origin :feature/login` | صيغة أقدم لنفس الحذف |
| `git ls-remote --heads origin` | التحقق أي Branches عند Remote فعلًا |
| `git switch main` | مغادرة Branch قبل حذفه محليًا |
| `git branch -d feature/login` | حذف Local Branch إذا كان مدموجًا بالكامل |
| `git branch -D feature/login` | فرض حذف Local Branch، مدموجًا كان أم لا |
| `git fetch --prune` | حذف سجلات Remote-tracking القديمة في Clone عندك |
| `git branch -vv` | رصد Branches التي Upstream الخاص بها `[gone]` |

## أخطاء شائعة (Common Mistakes)

- **الحذف قبل Merge:** إذا لم يُدمج Branch أبدًا ولا يملك أحد نسخة محلية، قد تضيع Commits الخاصة به. تأكد من Merge أولًا؛ وعند الشك، أبقِ Branch.
- **الظن أن Local Branch حُذف أيضًا:** ‏`git push origin --delete` يمس Remote فقط. احذف Local Branch منفصلًا بـ`git branch -d`.
- **محاولة حذف Branch الذي تقف عليه:** انتقل إلى Branch آخر (عادة `main`) أولًا.
- **حذف `main` أو Branch محمي آخر:** حماية Branches في GitHub ترفض هذا عادة، ولسبب وجيه. Default Branch لا يُحذف أبدًا كتنظيف.
- **الحيرة من بقاء Branch ظاهرًا في `git branch -r`:** هذا سجل محلي قديم، لا Remote الحقيقي. شغّل `git fetch --prune`، وتحقق بـ`git ls-remote --heads origin`.
- **استخدام `-D` لإسكات رفض "not fully merged" دون تحقق:** اعمل Pull لـ`main` أولًا — غالبًا `main` المحلي عندك متأخر عن Merge فقط. لا تفرض إلا عندما تعرف أن Commits موجودة في مكان آخر.

## تمرين (Exercise)

1. في Repository تجريبي، أنشئ `feature/cleanup`، واعمل Commit، وانشره بـ`git push -u origin feature/cleanup`.
2. ادمجه في `main` محليًا وادفع `main`.
3. احذف Remote Branch بـ`git push origin --delete feature/cleanup` وتحقق بـ`git ls-remote --heads origin`.
4. احذف Local Branch بـ`git branch -d feature/cleanup`.
5. في Clone ثانٍ كان قد جلب Branch، شغّل `git branch -r`، ثم `git fetch --prune`، وشغّل `git branch -r` من جديد لترى السجل يختفي.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Git documentation: git-branch](https://git-scm.com/docs/git-branch)
- [Pro Git: Remote Branches](https://git-scm.com/book/en/v2/Git-Branching-Remote-Branches)

---

[السابق: دفع Branch جديد — `git push -u origin branch`](37-pushing-a-new-branch.md) · [فهرس مسار Git](README.md) · [التالي: Upstream Branches](39-upstream-branches.md)
