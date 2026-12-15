# الدرس 64: Git LFS

[English version](../../en/git/64-git-lfs.md)

## ما هو؟

Git LFS (Large File Storage) امتداد لGit لإصدار الملفات الكبيرة — صور وفيديو وصوت وملفات تصميم ومجموعات بيانات وثنائيات. وبدل تخزين الملف الكبير نفسه داخل Git Repository، يخزّن Git **ملف مؤشر** (Pointer File) صغيرًا (بضعة أسطر نص)، ويُرفع المحتوى الحقيقي إلى خادم LFS ويُزَّل عند الطلب.

Git LFS برنامج منفصل (`git-lfs`) تثبّته بجانب Git؛ ليس مدمجًا في Git نفسه.

```mermaid
flowchart LR
    A["ملف كبير<br/>video.mp4 (500 MB)"] --> B["يخزّن Git Repository<br/>ملف مؤشر صغيرًا"]
    A --> C["يخزّن خادم LFS<br/>المحتوى الحقيقي"]
    B --> D["git push / git clone"]
    C --> D
```

## لماذا تحتاجه؟

- Git مصمم للنص. عمل Commit لفيديو 500 MB يجعل كل Clone ينزّل ذلك الفيديو للأبد، حتى بعد حذفه من أحدث Commit.
- مع LFS، تبقى Clones سريعة: تنزّل الملفات الكبيرة فقط للـCommit الذي تعمل له Checkout فعلًا.
- يستطيع المصممون وفرق الوسائط إصدار PSD وصادرات Figma وصوت وفيديو في الـRepository نفسه مع الكود.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: تثبيت Git LFS

نزّله من [git-lfs.com](https://git-lfs.com/) أو ثبّته بمدير حزمك، ثم فعّله مرة لحساب مستخدمك:

```bash
git lfs install
git lfs version
```

`git lfs install` يهيّئ Git Hooks وFilters التي يحتاجها LFS. شغّله مرة لكل جهاز.

### الخطوة 2: إخبار LFS أي ملفات يتتبع

داخل Repository، تتبّع نمط ملف. ضع النمط بين اقتباس حتى لا يوسّعه الـShell:

```bash
git lfs track "*.psd"
git lfs track "*.mp4"
```

كل أمر يضيف سطرًا إلى `.gitattributes`، مثلًا:

```text
*.psd filter=lfs diff=lfs merge=lfs -text
```

اعمل Commit لملف `.gitattributes` — فهو كيف يعرف Git عند زملائك أن تلك الملفات تخص LFS:

```bash
git add .gitattributes
git commit -m "chore: track design and video files with Git LFS"
```

### الخطوة 3: إضافة ملف كبير وعمل Commit له كالمعتاد

```bash
git add assets/intro.mp4
git commit -m "feat: add intro video"
git push
```

عند `git push`، يُرفع الفيديو الحقيقي إلى خادم LFS، بينما يحتوي الـCommit نفسه ملف المؤشر فقط، الذي يبدو هكذا:

```text
version https://git-lfs.github.com/spec/v1
oid sha256:4d7a21466428fa89f9934b13d79b8245227d259c36c9c239743c5b18c41b8f9e1
size 524288000
```

### الخطوة 4: Clone والعمل بملفات LFS

Clone عادي ينزّل ملفات LFS للـCommit المعمول له Checkout تلقائيًا، ما دام Git LFS مثبّتًا:

```bash
git clone https://github.com/example/project.git
git lfs ls-files
```

`git lfs ls-files` يعرض الملفات المدارة بـLFS في الـCommit الحالي. إذا لم تُنزَّل ملفات LFS (مثلًا بعد `GIT_LFS_SKIP_SMUDGE=1 git clone ...`، Clone سريع يتخطاها)، اجلبها بـ:

```bash
git lfs pull
```

### الخطوة 5: تحرير مساحة قرص محلية (اختياري)

كائنات LFS القديمة تتراكم في `.git/lfs`. أزل الكائنات التي لم تعد لازمة محليًا (تبقى على الخادم):

```bash
git lfs prune
```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git lfs install` | تفعيل LFS لحساب مستخدمك (مرة لكل جهاز) |
| `git lfs track "*.psd"` | تتبع نمط بـLFS (يكتب إلى `.gitattributes`) |
| `git lfs ls-files` | عرض الملفات المدارة بـLFS في الـCommit الحالي |
| `git lfs pull` | تنزيل ملفات LFS للـCommit الحالي |
| `git lfs fetch` | تنزيل كائنات LFS دون عمل Checkout لها |
| `git lfs prune` | حذف كائنات LFS المحلية غير اللازمة |
| `git lfs migrate import --include="*.mp4"` | نقل ملفات كبيرة مُسلَّمة أصلًا إلى LFS (يعيد كتابة History) |

## أخطاء شائعة (Common Mistakes)

- **التتبع بعد عمل Commit:** `git lfs track` يؤثر فقط في ملفات يُعمل لها Commit بعدها. ملف كبير في History أصلًا يبقى في History؛ ونقله يشترط `git lfs migrate import`، الذي يعيد كتابة History ويجب تنسيقه مع الفريق كله.
- **نسيان عمل Commit لملف `.gitattributes`:** دونه، يعمل الزملاء Commit لأنواع الملفات نفسها كملفات Git عادية.
- **عمل Clone دون تثبيت Git LFS:** تحصل على ملفات مؤشر بدل المحتوى الحقيقي — ملف نص صغير حيث ينبغي أن يكون فيديوك. ثبّت LFS، ثم شغّل `git lfs pull`.
- **افتراض أن كل مضيف يدعم LFS:** الـRemote يجب أن يدعم Git LFS، ومضيفون مثل GitHub يطبقون حصص تخزين ونطاق ترددي (Bandwidth). تحقق من خطتك قبل Push لغيغابايتات.
- **أنماط دون اقتباس:** `git lfs track *.psd` يدع الـShell يوسّع النمط إلى ملفات مطابقة في المجلد الحالي. ضع اقتباسًا دائمًا: `"*.psd"`.
- **تتبع ملفات نصية:** LFS للثنائيات الكبيرة. الكود المصدري مكانه Git العادي، حيث تعمل Diffs وMerges صحيحًا.

## تمرين (Exercise)

1. ثبّت Git LFS وشغّل `git lfs install`، ثم تأكد بـ`git lfs version`.
2. في Repository تجريبي، شغّل `git lfs track "*.bin"`، وافحص `.gitattributes`، واعمل له Commit.
3. أنشئ ملف `sample.bin`، وأضفه واعمل له Commit، ثم شغّل `git lfs ls-files` و`git show HEAD:sample.bin` لترى ملف المؤشر المخزّن في الـCommit.
4. اعمل Clone للـRepository التجريبي إلى مجلد ثانٍ وتأكد أن `sample.bin` يصل بمحتواه الحقيقي.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git وGit LFS الرسمي:

- [Git LFS official site](https://git-lfs.com/)
- [Git documentation: gitattributes](https://git-scm.com/docs/gitattributes)

---

[السابق: Credential Helpers](63-credential-helpers.md) · [فهرس مسار Git](README.md) · [التالي: Submodules](65-submodules.md)
