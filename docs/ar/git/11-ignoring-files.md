# الدرس 11: Ignoring Files — `.gitignore`

[English version](../../en/git/11-ignoring-files.md)

## ما هو؟

`.gitignore` ملف نصي تضعه في جذر الـRepository، تكتب فيه Patterns للملفات والمجلد (Folder)ات التي لا تريد من Git أن يعمل لها Tracking. أي ملف Untracked يطابق Pattern فيه لن يظهر في `git status` ولن يدخل في Commits.

```mermaid
flowchart TD
    A["ملف جديد في المشروع"] --> B{"هل هو Tracked أصلًا؟"}
    B -->|"نعم"| C[".gitignore لا يؤثر فيه"]
    B -->|"لا"| D{"هل يطابق Pattern في .gitignore؟"}
    D -->|"نعم"| E["يصبح Ignored ولا يظهر في git status"]
    D -->|"لا"| F["يظهر كملف Untracked"]
```

## لماذا تحتاجه؟

- **الأسرار (Secrets):** ملف `.env` فيه كلمات مرور ومفاتيح API، ولا يجب أن يدخل History أبدًا.
- **ملفات تُولَّد تلقائيًا:** مثل `node_modules/` ومجلدات الـBuild مثل `dist/` و`build/`، فهي كبيرة ويمكن إعادة إنشائها.
- **ملفات شخصية ومؤقتة:** ملفات Log مثل `*.log` وإعدادات المحرر وملفات نظام التشغيل (Operating System).

القاعدة الذهبية: اعمل Tracking للكود والمصدر، وتجاهل ما يُولَّد منه أو ما هو سرّي.

## مثال عملي خطوة خطوة (Practical Example)

1. أنشئ ملف `.gitignore` في جذر الـRepository (لاحظ النقطة في بداية الاسم، وبدون أي امتداد).
2. اكتب فيه الـPatterns، كل Pattern في سطر:

   ```gitignore
   # الأسرار
   .env

   # Dependencies وBuild
   node_modules/
   dist/
   build/

   # ملفات Log
   *.log
   !important.log
   ```

   الأسطر التي تبدأ بـ`#` تعليقات للتوضيح فقط.

3. تحقق أن التجاهل يعمل: أنشئ ملفًا تجريبيًا ثم اعرض الـStatus:

   ```bash
   git status
   ```

   لن يظهر `debug.log` ولا `.env` في القائمة، بينما يظهر `important.log` لأن سطر `!important.log` يستثنيه من التجاهل.

4. لتعرف لماذا يُتجاهل ملف معيّن بالضبط:

   ```bash
   git check-ignore -v debug.log
   ```

   سيطبع السطر (Line) المسؤول من `.gitignore`، مثل:

   ```text
   .gitignore:10:*.log	debug.log
   ```

5. اعمل Commit لملف `.gitignore` نفسه، حتى يستفيد منه كل من يعمل على المشروع (Project):

   ```bash
   git add .gitignore
   git commit -m "chore: add gitignore"
   ```

## Ready Patterns

| الـPattern | معناه |
|---|---|
| `.env` | ملف بهذا الاسم في أي مجلد |
| `*.log` | كل ملف ينتهي بـ`.log` |
| `node_modules/` | مجلد بهذا الاسم وكل ما فيه |
| `/dist/` | مجلد `dist` في جذر الـRepository فقط |
| `docs/*.tmp` | ملفات `.tmp` داخل `docs` مباشرة |
| `**/temp/` | مجلد `temp` في أي مستوى |
| `!important.log` | استثناء: لا تتجاهل هذا الملف (File) |
| `# تعليق` | سطر توضيحي لا يؤثر |

## أخطاء شائعة (Common Mistakes)

- **الملف Tracked أصلًا:** إذا دخل `.env` في Commit سابق، فإضافته إلى `.gitignore` لا توقف الـTracking الخاص به. الحل في الدرس التالي: `git rm --cached .env` ثم Commit، مع إضافة الـPattern إلى `.gitignore`.
- **السر دخل History فعلًا:** إيقاف الـTracking لا يمحو النسخ القديمة من Commits السابقة. غيّر كلمة المرور أو المفتاح فورًا، واعتبره مكشوفًا.
- **تجاهل مجلد ثم استثناء ملف داخله:** Pattern مثل `logs/` مع `!logs/keep.txt` لا يعمل، لأن Git لا يدخل المجلد الـIgnored أصلًا. تجاهل المحتوى (Content) بدلًا من ذلك: `logs/*` ثم `!logs/keep.txt`.
- **وضع `.gitignore` في مجلد داخلي:** عندها تسري الـPatterns الخاصة به على ذلك المجلد وما تحته فقط. المكان المعتاد هو جذر الـRepository.
- **نسيان عمل Commit لملف `.gitignore`:** بدون Commit لن يصل إلى زملائك، وسيعود كل واحد لمشكلة الملفات الزائدة.
- **مسافات زائدة في نهاية السطر:** قد تُحسب جزءًا من الـPattern فلا يطابق شيئًا. تحقق دائمًا بـ`git check-ignore -v`.

## تمرين (Exercise)

1. في مشروع تجريبي، أنشئ `.gitignore` وتجاهل فيه `.env` و`*.log` ومجلد `temp/`.
2. أنشئ الملفات الثلاثة فعليًا، ثم شغّل `git status` وتأكد أنها لا تظهر.
3. أضف استثناء `!important.log` وأنشئ الملف، وتأكد أنه ظهر الآن.
4. تحقق من سبب تجاهل ملف بـ`git check-ignore -v`، ثم اعمل Commit لملف `.gitignore`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: gitignore](https://git-scm.com/docs/gitignore)
- [GitHub Docs: Ignoring files](https://docs.github.com/en/get-started/git-basics/ignoring-files)

---

[السابق: عرض Commit أو ملف — `git show`](10-viewing-a-commit-or-file.md) · [فهرس مسار Git](README.md) · [التالي: حذف ونقل الملفات — `git rm` و`git mv`](12-removing-and-moving-files.md)
