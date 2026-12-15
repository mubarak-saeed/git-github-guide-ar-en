# الدرس 65: Submodules

[English version](../../en/git/65-submodules.md)

## ما هو؟

الـ**Submodule** هو Git Repository مضمّن داخل Git Repository آخر في مسار معين. الـRepository الأب (Parent) لا ينسخ ملفات الـSubmodule إلى History الخاص به؛ يسجّل شيئين:

1. رابط الـSubmodule، في ملف `.gitmodules`.
2. Commit الـSubmodule الدقيق المراد استخدامه، مخزّنًا كمدخل خاص (Gitlink) في شجرة الأب.

إذن الأب يثبّت الـSubmodule على Commit دقيق واحد — لا على Branch.

```mermaid
flowchart LR
    A["Parent Repository"] --> B[".gitmodules<br/>المسار + الرابط"]
    A --> C["vendor/lib<br/>مثبّت على commit a151f76"]
    C --> D["Library Repository<br/>(History خاص به)"]
```

## لماذا تحتاجه؟

- لتضمين مكتبة (Library) أو قالب (Theme) أو مكوّن مشترك يعيش في Repository خاص به وله دورة إصدار خاصة.
- لتثبيت اعتماد (Dependency) على Commit مختبَر، وترقيته عمدًا، Commit بعد Commit.
- لإبقاء الـRepository الأب صغيرًا: History الـSubmodule يُعمل له Clone منفصلًا.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: إضافة Submodule

```bash
git submodule add https://github.com/example/lib.git vendor/lib
```

يعمل Git Clone للمكتبة إلى `vendor/lib`، وينشئ `.gitmodules`، ويعمل Stage لكليهما. اعمل لهما Commit:

```bash
git status
git commit -m "feat: add lib as a submodule"
```

يحتوي `.gitmodules` الآن:

```ini
[submodule "vendor/lib"]
	path = vendor/lib
	url = https://github.com/example/lib.git
```

> ملاحظة: عند إضافة Submodule من مسار محلي (مثلًا `git submodule add ../lib vendor/lib`)، يرفض Git الحديث بروتوكول `file` افتراضيًا للأمان. لRepository تجريبي محلي تستطيع السماح به لذلك الأمر الواحد: `git -c protocol.file.allow=always submodule add ../lib vendor/lib`.

### الخطوة 2: Clone لمشروع فيه Submodules

`git clone` العادي يترك مجلدات الـSubmodules فارغة. اعمل Clone بمحتواها:

```bash
git clone --recurse-submodules https://github.com/example/project.git
```

إذا عملت Clone دونها أصلًا، هيّئ الـSubmodules واجلبها بعدها:

```bash
git submodule update --init --recursive
```

### الخطوة 3: فحص حالة الـSubmodule

```bash
git submodule status
```

```text
 a151f765358e24e72d0e9422d28a7fc4a5a409f2 vendor/lib (heads/main)
```

المسافة البادئة تعني أن الـCommit المعمول له Checkout يطابق المسجل في الأب. وعلامة `+` تعني أن الـSubmodule معمول له Checkout عند Commit مختلف عما يسجله الأب.

### الخطوة 4: تحديث Submodule إلى Commit أحدث

```bash
git submodule update --remote vendor/lib
git add vendor/lib
git commit -m "chore: update lib submodule"
```

`--remote` يجلب الـSubmodule ويعمل Checkout لطرف Branch المتتبَّع. ثم يسجل الأب الـCommit المثبّت الجديد — تحديث Submodule دائمًا Commit في الأب.

### الخطوة 5: إزالة Submodule

```bash
git rm vendor/lib
git commit -m "chore: remove lib submodule"
```

يزيل Git الحديث المجلد والـGitlink ومدخل `.gitmodules` معًا.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git submodule add <url> <path>` | إضافة Submodule في مسار |
| `git clone --recurse-submodules <url>` | Clone شاملًا محتويات الـSubmodules |
| `git submodule update --init --recursive` | تهيئة كل الـSubmodules وجلبها |
| `git submodule status` | عرض Commit Checkout لكل Submodule |
| `git submodule update --remote` | نقل الـSubmodules إلى أطراف Branches الخاصة بها |
| `git submodule deinit vendor/lib` | إفراغ مجلد Submodule دون إزالته |
| `git rm vendor/lib` | إزالة Submodule بالكامل |

## أخطاء شائعة (Common Mistakes)

- **مجلدات Submodule فارغة بعد Clone:** عملت Clone دون `--recurse-submodules`. شغّل `git submodule update --init --recursive`.
- **عمل Commit داخل الـSubmodule لا في الأب:** التغييرات داخل `vendor/lib` تخص Library Repository. اعمل لها Commit وPush هناك أولًا، ثم اعمل Commit للـCommit المثبّت الجديد في الأب — وإلا لن يستطيع الزملاء جلب الـCommit الذي ثبّتّه.
- **المفاجأة بـ«Detached HEAD» داخل Submodule:** هذا طبيعي. الـSubmodule معمول له Checkout عند Commit مثبّت، لا على Branch. أنشئ Branch داخله قبل عمل Commit لعمل جديد هناك.
- **تحرير `.gitmodules` يدويًا ونسيان المزامنة:** بعد تغيير رابط، شغّل `git submodule sync` لتلتقطه الإعدادات المحلية.
- **توقّع أن يتبع الـSubmodule Branch الخاص به تلقائيًا:** لا يفعل أبدًا. الأب يثبّت Commit دقيقًا حتى يحدّثه أحدهم عمدًا (الخطوة 4).

## تمرين (Exercise)

1. أنشئ Repositoryين تجريبيين: `lib` فيه ملف معمول له Commit، و`main`.
2. في `main`، أضف `lib` كـSubmodule في `vendor/lib` (استخدم صيغة `protocol.file.allow=always` للمسار المحلي) واعمل Commit.
3. اعمل Clone ل`main` إلى مجلد ثالث بـ`--recurse-submodules` وتأكد أن `vendor/lib` يحتوي ملف المكتبة.
4. أضف Commit جديدًا في `lib`، ثم حدّث الـSubmodule في `main` واعمل Commit للتثبيت الجديد. تحقق بـ`git submodule status`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-submodule](https://git-scm.com/docs/git-submodule)
- [Git documentation: gitsubmodules](https://git-scm.com/docs/gitsubmodules)
- [Git documentation: gitmodules](https://git-scm.com/docs/gitmodules)

---

[السابق: Git LFS](64-git-lfs.md) · [فهرس مسار Git](README.md) · [التالي: Subtree](66-subtree.md)
