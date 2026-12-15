# الدرس 70: Bare Repositories

[English version](../../en/git/70-bare-repositories.md)

## ما هو؟

**Bare Repository** هو Git Repository بلا Working Tree: يحتوي بيانات Git نفسها فقط — `HEAD` و`config` و`objects/` و`refs/` و`hooks/` — ولا ملفات معمول لها Checkout تستطيع تحريرها. بالاتفاق ينتهي اسم مجلده بـ`.git`، مثلًا `project.git`.

Bare Repositories هي كيف تخزّن خوادم Git المشاريع: GitHub وGitLab وخادم بسيط تهيّئه بنفسك كلها تحفظ Bare Repositories يعمل منها المطوّرون Clone ويدفعون إليها Push.

```mermaid
flowchart LR
    A["نسختك Clone<br/>(Working Tree + .git)"] -->|"git push"| B["Bare Repository<br/>project.git (خادم)"]
    B -->|"git clone / git pull"| C["نسخة زميلك Clone"]
```

## لماذا تحتاجه؟

- لاستضافة Repository مركزي مشترك على خادمك أو قرص مشترك، دون أي خدمة استضافة.
- لفهم ما تدفع إليه Push: كل Remote Repository هو Bare.
- لنسخ احتياطية ومرايا (Mirrors) لـRepository (`--mirror`).

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: إنشاء Bare Repository

من الصفر:

```bash
git init --bare project.git
ls project.git
```

```text
HEAD  branches  config  description  hooks  info  objects  refs
```

لاحظ لا مجلد `.git` بالداخل — هذا المجلد **هو** بيانات Git، ولا ملفات مشروع.

أو حوّل Repository موجودًا إلى نسخة Bare:

```bash
git clone --bare ./project project.git
```

### الخطوة 2: Push إليه وClone منه

في Repository عملك العادي:

```bash
git remote add origin /path/to/project.git
git push -u origin main
```

أي شخص يستطيع الآن عمل Clone للـBare Repository والحصول على نسخة عمل عادية:

```bash
git clone /path/to/project.git
```

الشيء نفسه يعمل عبر SSH لخادم حقيقي: `git clone user@server:/srv/git/project.git`.

### الخطوة 3: فحص Bare Repository

لا تستطيع تحرير ملفات في Bare Repository، لكنك تستطيع قراءة History الخاص به بتوجيه Git إليه:

```bash
git -C project.git log --oneline
git -C project.git rev-parse --is-bare-repository
```

```text
true
```

### الخطوة 4: مرآة Repository (نسخ احتياطي / ترحيل)

```bash
git clone --mirror https://github.com/example/project.git
```

`--mirror` يُضمّن `--bare` وينسخ **كل** Refs تمامًا كما هي — كل Branch وTag — ويبقيها محدّثة كمرآة عند Fetch. Clone `--bare` العادي ينسخ Branches لكن يرسمها كClone عادي. استخدم `--mirror` للنسخ الاحتياطية ولنقل Repository بين مضيفين؛ واحذر `git push --mirror`، الذي يحدّث قسرًا كل Ref على الوجهة.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git init --bare project.git` | إنشاء Bare Repository فارغ |
| `git clone --bare <repo> project.git` | إنشاء نسخة Bare من Repository موجود |
| `git clone --mirror <url>` | مرآة كل Refs تمامًا (نسخ احتياطي/ترحيل) |
| `git -C project.git log --oneline` | قراءة History داخل Bare Repository |
| `git -C project.git rev-parse --is-bare-repository` | طباعة `true` إذا كان Bare |

## أخطاء شائعة (Common Mistakes)

- **محاولة التحرير أو عمل Commit داخل Bare Repository:** لا Working Tree، فلا شيء للتحرير. اعمل له Clone، واعمل في النسخة، وادفع عودة Push.
- **Push إلى Branch معمول له Checkout في Repository غير Bare:** يرفض Git افتراضيًا (`receive.denyCurrentBranch`)، لأن تحديث الـBranch سيُخرج الملفات على القرص عن المزامنة. هذا الرفض بالضبط لماذا تستخدم الخوادم Bare Repositories.
- **نسيان اتفاق لاحقة `.git`:** غير مطلوبة، لكن `project.git` يشير «Bare» للجميع. اتبعه.
- **الخلط بين `--bare` و`--mirror`:** `--bare` للاستضافة؛ و`--mirror` ينسخ كل Ref حرفيًا للنسخ الاحتياطي/الترحيل، و`push --mirror` يستطيع الكتابة فوق Refs على الوجهة. استخدمه عمدًا.
- **توقّع عمل `git status` هناك:** بلا Working Tree، الحالة بلا معنى. استخدم `git log` و`git branch` و`git show` للفحص بدلًا من ذلك.

## تمرين (Exercise)

1. أنشئ Bare Repository بـ`git init --bare practice.git` واعرض محتوياته.
2. في Repository تجريبي موجود، أضفه كـ`origin` وادفع `main` Push.
3. اعمل Clone ل`practice.git` إلى مجلد جديد وتأكد أنك تحصل على Working Tree عادي بملفاتك.
4. شغّل `git -C practice.git log --oneline` و`git -C practice.git rev-parse --is-bare-repository`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-init](https://git-scm.com/docs/git-init)
- [Git documentation: git-clone](https://git-scm.com/docs/git-clone)

---

[السابق: Shallow Clone](69-shallow-clone.md) · [فهرس مسار Git](README.md) · [التالي في الخطة: فهرس مسار Git — الدرس 71 قادم](README.md)
