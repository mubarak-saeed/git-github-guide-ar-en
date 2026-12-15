# الدرس 75: Removing a Sensitive File from All History — `git filter-repo`

[English version](../../en/git/75-removing-a-sensitive-file-from-all-history.md)

## ما هو؟

حذف ملف في Commit جديد **لا** يزيله من التاريخ: يستطيع أي شخص ما زال فتح الـCommit القديم وقراءته. إذا عمل Commit لسرّ يومًا — API Key أو كلمة مرور أو ملف `.env` — فإزالته تتطلب إعادة كتابة **كل** Commit يحتويه.

الأداة الموصى بها هي `git filter-repo`. ليست مدمجة مع Git، لكن توثيق Git الرسمي للأداة الأقدم `git filter-branch` يوصي بها بدلًا منها صراحة، لأنها أسرع وأكثر أمانًا بكثير. تُعيد كتابة الـRepository بأكمله: كل Commit متأثر يحصل على Hash جديد.

```mermaid
flowchart LR
    A["تاريخ فيه .env<br/>في Commits قديمة"] -->|"git filter-repo<br/>--invert-paths --path .env"| B["تاريخ بلا .env<br/>(كل الـHashes تغيرت)"]
    A -.->|"أولًا!"| C["بدّل / ألغِ<br/>السر (Rotate)"]
```

## لماذا تحتاجه؟

- عمل Commit لسرّ ودُفع Push، ولو لفترة وجيزة.
- عمل Commit لملف ضخم بالخطأ ويُثقل كل Clone.
- يجب تطهير بيانات شخصية من تاريخ Repository.

## الخطوة 0: بدّل السر أولًا (Rotate)

> **إعادة كتابة التاريخ لا تُلغي تسرّب سرّ.** بمجرد دفعه Push، افترض أنه نُسخ: تمسح الروبوتات (Bots) عمليات الدفع العامة خلال ثوانٍ، وكل Clone موجود ما زال يحتويه.

قبل أي شيء آخر، ألغِ أو بدّل (Rotate) بيانات الاعتماد المكشوفة لدى مزودها، ثم نظّف التاريخ. التنظيف دون تبديل يترك سرًا صالحًا في أيدٍ مجهولة.

## تثبيت `git filter-repo`

`filter-repo` أداة Python. تشمل طرق التثبيت الرسمية:

```bash
# With pip (Python 3.6 or newer)
pip install git-filter-repo

# Or with your system package manager, where available
# e.g. apt install git-filter-repo, brew install git-filter-repo
```

تحقق من التثبيت:

```bash
git filter-repo --version
```

## مثال عملي خطوة خطوة (Practical Example)

اعمل في **Clone جديد (Fresh Clone)**، لا في نسخة عملك اليومية — يرفض `filter-repo` العمل في Repository ليس Clone جديدًا ما لم تمرّر `--force`، ويزيل Remote الـ`origin` عندما ينتهي، لمنع دفع Push عرضي لتاريخ نصف منظّف.

### الخطوة 1: عمل Clone لنسخة جديدة

```bash
git clone https://github.com/you/your-repo.git cleaned-repo
cd cleaned-repo
```

### الخطوة 2: إزالة الملف الحساس من كل Commit

```bash
git filter-repo --invert-paths --path .env
```

يختار `--path .env` الملف؛ و`--invert-paths` يعني «احتفظ بكل شيء *عدا* المسارات المختارة». لإزالة عدة ملفات، كرر `--path`. ولإزالة مجلد، استخدم `--path folder/`.

لتنظيف *سلسلة* سرّية من محتويات الملفات بدلًا من ذلك، جهّز ملف استبدالات واستخدم `--replace-text replacements.txt`، حيث كل سطر هو السر الحرفي المراد استبداله (يتبعه اختياريًا `==>replacement`).

### الخطوة 3: التحقق أن الملف اختفى من كل التاريخ

```bash
git log --all --oneline -- .env
```

يجب ألا يطبع هذا شيئًا. وابحث أيضًا في المحتويات عن قيمة السر نفسها:

```bash
git log --all -p -S "the-secret-value" --oneline
```

### الخطوة 4: إعادة إضافة الـRemote ودفع التاريخ المنظّف قسريًا

```bash
git remote add origin https://github.com/you/your-repo.git
git push --force --all
git push --force --tags
```

### الخطوة 5: إخبار كل متعاون

أخبر كل متعاون أن **يحذف Clone القديم ويعيد عمل Clone**. إذا دفع أي شخص Push من Clone قديم، عاد السر مباشرة. دمج التاريخين القديم والجديد Merge يعيد إدخال كل ما أزلته.

## تحذيرات (Warnings)

- **كل الـHashes تتغير.** Pull Requests المفتوحة والـForks والإشارات إلى Commits قديمة تنكسر أو تحتفظ بالبيانات القديمة. في GitHub، تستطيع Pull Request Refs والعروض المخزنة مؤقتًا (Cached Views) الاحتفاظ بمحتوى مُزال؛ يشرح توثيق GitHub (أدناه) متى تتواصل مع دعم GitHub لتطهير العروض المخزنة والإشارات.
- **الـForks تحتفظ بنسخها.** تنظيف الـRepository الخاص بك لا يفعل شيئًا للـForks — سبب آخر لكون التبديل Rotate أولًا.
- **لا تستخدم `git filter-branch`:** مهجور (Deprecated) وبطيء وله مزالق كثيرة؛ توثيق Git نفسه يوجّهك إلى `filter-repo`.
- **أضف الملف إلى `.gitignore`** وفكّر في Hook لفحص الأسرار أو فحص أسرار GitHub حتى لا يحدث مجددًا (الدرس 90).

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `pip install git-filter-repo` | تثبيت الأداة |
| `git filter-repo --invert-paths --path .env` | إزالة `.env` من كل Commit |
| `git filter-repo --replace-text replacements.txt` | تنظيف سلاسل سرّية من المحتويات |
| `git log --all --oneline -- .env` | التحقق أن الملف اختفى من التاريخ |
| `git push --force --all` / `--tags` | نشر التاريخ المنظّف |
| `git filter-repo --analyze` | تقرير أي ملفات تُثقل الـRepository |

## أخطاء شائعة (Common Mistakes)

- **حذف الملف فقط في Commit جديد:** يبقى السر مقروءًا في Commits قديمة. `git rm --cached` (الدرس 12) يوقف التتبع المستقبلي؛ لا يطهّر التاريخ.
- **تنظيف التاريخ دون تبديل السر Rotate:** الخطأ الأخطر. عامل السر كمخترَق.
- **تشغيل `filter-repo` في نسخة عملك الرئيسية:** استخدم Clone جديدًا، كما تتوقع الأداة؛ `--force` يتجاوز فحوص أمانها.
- **نسيان الـTags وBranches أخرى:** ادفع Push بـ`--all` و`--tags`، وإلا أبقت Refs قديمة السر قابلًا للوصول على الـRemote.
- **ترك المتعاونين يحتفظون بـClones قديمة:** Push واحد من Clone قديم يستعيد السر. الجميع يعيد عمل Clone.

## تمرين (Exercise)

1. في Repository تجريبي (أبدًا سرّ حقيقي)، اعمل Commit لملف `.env` وهمي، ثم أزله في Commit لاحق. تأكد أن `git log --all -p -- .env` ما زال يعرض محتوياته.
2. ثبّت `git filter-repo`، واعمل Clone جديدًا لـRepository التجريبي، وطهّر `.env` بـ`--invert-paths`.
3. تحقق أن `git log --all --oneline -- .env` لا يطبع شيئًا، ولاحظ كيف تغيرت Hashes الـCommits.
4. أضف `.env` إلى `.gitignore` في الـRepository المنظّف.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git وGitHub الرسمي:

- [Git documentation: git-filter-branch](https://git-scm.com/docs/git-filter-branch) — يوصي بـ`git filter-repo` بدلًا منه
- [git-filter-repo project](https://github.com/newren/git-filter-repo)
- [GitHub Docs: Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

---

[السابق: Splitting a Large Commit](74-splitting-a-large-commit.md) · [فهرس مسار Git](README.md) · [التالي: Replacing a Commit Temporarily — `git replace`](76-replacing-a-commit-temporarily.md)
