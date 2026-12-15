# الدرس 30: Cleaning Untracked Files — `git clean`

[English version](../../en/git/30-cleaning-untracked-files.md)

## ما هو؟

أمر `git clean` يحذف الملفات الـ**Untracked** — ملفات في Working Directory لا يتتبّعها Git (تظهر `??` في `git status`). لا تُمسّ الملفات الـTracked أبدًا.

> ⚠️ **تحذير — الملفات الـUntracked المحذوفة تضيع للأبد.** لم يُعمل لها Commit قط، فليس لدى Git نسخة ولا يستطيع `git reflog` المساعدة. عاين دائمًا بـ`-n` (Dry Run) قبل حذف أي شيء.

```mermaid
flowchart LR
    A["git clean -n<br/>(Dry Run: معاينة)"] --> B["اقرأ القائمة بعناية"]
    B --> C["git clean -f<br/>(الحذف فعليًا)"]
```

## لماذا تحتاجه؟

- تراكمت في مجلدك ملفات مؤقتة ومخرجات اختبار وتنزيلات لم يُقصد عمل Commit لها قط.
- مخرجات البناء والمجلدات المولّدة تزحم `git status` وتخفي التغييرات التي تهمك.
- تريد Working Directory نقية، تطابق تمامًا الملفات الـTracked للـCommit الحالي.

## مثال عملي خطوة خطوة (Practical Example)

افترض أن `git status -s` يُظهر فوضى Untracked، وأن `.gitignore` محفوظة في Commit تتجاهل `*.log` أصلًا:

```text
?? build/
?? scratch.txt
```

(`ignored.log` موجود على القرص أيضًا، لكنه Ignored، فلا يظهر.)

1. **عاين أولًا — دائمًا:**

   ```bash
   git clean -n
   ```

   ```text
   Would remove scratch.txt
   ```

   لاحظ أن مجلد `build/` غير مدرج: افتراضيًا، لا يحذف `git clean` المجلدات. أضف `-d` لشمولها:

   ```bash
   git clean -nd
   ```

   ```text
   Would remove build/
   Would remove scratch.txt
   ```

2. عندما تكون قائمة المعاينة بالضبط ما تريد ضياعه، احذف فعليًا بـ`-f` (Force — يرفض Git التنظيف بدونه، كإجراء أمان):

   ```bash
   git clean -f
   ```

   يزيل هذا `scratch.txt` لكن يترك `build/` والـ`ignored.log` الـIgnored.

3. أزل المجلدات الـUntracked أيضًا:

   ```bash
   git clean -fd
   ```

4. لإزالة الملفات الـ**Ignored** أيضًا (مثل `ignored.log`، وعادة مخرجات البناء ومجلدات التبعيات)، أضف `-x`:

   ```bash
   git clean -fdx -n
   git clean -fdx
   ```

   > ⚠️ **تحذير:** يتجاهل `-x` حمايات `.gitignore` الخاصة بك. يمكنه حذف إعدادات محلية وتبعيات منزّلة وملفات بيئة مثل `.env` إن كانت Ignored. عاين بـ`-n` واقرأ كل سطر قبل تشغيله فعليًا.

5. لحماية ملف محدد من التنظيف، استثنه بـ`-e`:

   ```bash
   git clean -f -e keep.tmp
   ```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git clean -n` | Dry Run: عرض الملفات الـUntracked التي ستُزال |
| `git clean -nd` | Dry Run شاملًا المجلدات الـUntracked |
| `git clean -f` | حذف الملفات الـUntracked (الـForce مطلوب) |
| `git clean -fd` | حذف الملفات والمجلدات الـUntracked |
| `git clean -fdx -n` | معاينة حذف الملفات الـUntracked **والـIgnored** |
| `git clean -fdx` | حذف الملفات الـUntracked والـIgnored — استخدم بحذر كبير |
| `git clean -f -e keep.tmp` | حذف الملفات الـUntracked عدا `keep.tmp` |
| `git clean -i` | الوضع التفاعلي: اختيار ما يُحذف من قائمة |

## أخطاء شائعة (Common Mistakes)

- **تخطي الـDry Run:** يحذف `git clean -fd` فورًا، دون سلة مهملات ودون تراجع. معاينة `-n` تأخذ ثانيتين وتمنع فقدان ملف ما زلت تحتاجه.
- **نسيان `-d`:** بدونه، تنجو المجلدات الـUntracked، ويبقى `git status` يعرضها. إن بقي مجلد بعد التنظيف، فهذا هو السبب.
- **استخدام `-x` بلا مبالاة:** الملفات الـIgnored غالبًا Ignored *لأنها مهمة محليًا* — `.env` وبيانات اعتماد وقواعد بيانات محلية. يحذفها `-fdx` كلها.
- **توقّع أن `git clean` يلغي التعديلات:** يزيل الملفات الـUntracked فقط. الملفات الـTracked المعدّلة لا تُمسّ؛ رمي تلك التعديلات هو `git restore` (الدرس 23).
- **التنظيف في المجلد الخطأ:** يعمل `git clean` من المجلد الحالي إلى الأسفل. شغّله من جذر الـRepository إن قصدت المشروع كله، وتحقق من مسارات المعاينة.

## تمرين (Exercise)

1. في مشروع تجريبي، أنشئ `scratch.txt` ومجلد `build/` فيه ملف و`ignored.log` تغطيه `.gitignore` محفوظة في Commit.
2. شغّل `git clean -n` و`git clean -nd`. ما الفرق في القائمتين؟
3. احذف الملفات فقط بـ`git clean -f`، وتأكد مما يبقى، ثم أزل المجلد بـ`git clean -fd`.
4. عاين `git clean -fdx -n` — لماذا يظهر `ignored.log` الآن؟ احذفه بـ`git clean -fdx`.
5. أنشئ `keep.tmp` و`drop.tmp`، ثم نظّف مع حماية واحد: `git clean -f -e keep.tmp`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-clean](https://git-scm.com/docs/git-clean)
- [Git documentation: gitignore](https://git-scm.com/docs/gitignore)

---

[السابق: استرداد الـCommits الضائعة — `git reflog`](29-recovering-lost-commits.md) · [فهرس مسار Git](README.md) · [التالي: العثور على الـCommit الذي أدخل خطأ — `git bisect`](31-finding-the-commit-that-introduced-a-bug.md)
