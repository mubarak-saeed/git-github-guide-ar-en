# الدرس 55: File Attributes — `.gitattributes`

[English version](../../en/git/55-file-attributes.md)

## ما هو؟

`.gitattributes` ملف نصي (Text File) تضعه في الـRepository (عادة في جذره) يخبر Git كيف يعامل مسارات (Paths) معينة: هل الملف نصي (Text) أم ثنائي (Binary)، وما نهايات الأسطر (Line Endings) التي يجب أن تكون له، وكيف يعمل له Diff أو Merge، وهل يُضمَّن في الأرشيفات المُصدَّرة (Exported Archives).

كل سطر له الشكل نفسه: نمط مسار (Path Pattern)، ثم سمة (Attribute) واحدة أو أكثر.

```text
pattern    attribute1 attribute2=value -attribute3
```

```mermaid
flowchart LR
    A["مسار ملف (File Path)"] --> B{"هل يطابق نمطًا<br/>في .gitattributes؟"}
    B -->|"نعم"| C["يطبّق Git السمات المذكورة:<br/>text, binary, eol, diff, merge..."]
    B -->|"لا"| D["يرجع Git إلى<br/>الكشف التلقائي والإعدادات"]
```

وعلى عكس إعداداتك الشخصية في `git config`، يُعمل Commit لملف `.gitattributes` مع المشروع (Project)، فيحصل الفريق كله على القواعد نفسها على كل جهاز.

## لماذا تحتاجه؟

- **نهايات أسطر متسقة (Consistent Line Endings):** فرض LF للـScripts وCRLF لملفات Windows Batch، مهما كانت إعدادات كل مطوّر (الدرس التالي يتعمق أكثر).
- **معالجة صحيحة للملفات الثنائية (Binary):** منع Git من محاولة عمل Diff أو تحويل للصور وغيرها من الملفات الثنائية.
- **تصديرات أنظف (Cleaner Exports):** إبقاء مجلدات البناء (Build) وبيانات الاختبار خارج أرشيفات الإصدار (Release Archives) المصنوعة بـ`git archive`.
- **Diffs أفضل:** إخبار Git بأي Driver يستخدم لصيغ خاصة، أو تعليم الملفات المُولَّدة (Generated Files) لتبقى المراجعات (Reviews) مقروءة.

## مثال عملي خطوة خطوة (Practical Example)

1. أنشئ `.gitattributes` في جذر الـRepository:

   ```text
   # Normalize line endings for text files, store them as LF
   * text=auto eol=lf

   # Windows scripts need CRLF in the working tree
   *.bat text eol=crlf
   *.cmd text eol=crlf

   # Images are binary: no conversion, no text diff
   *.png binary
   *.jpg binary

   # Markdown gets the built-in markdown diff driver
   *.md text diff=markdown

   # Keep build output out of git archive exports
   build/ export-ignore
   ```

2. اسأل Git عن السمات التي تنطبق على ملفات معينة:

   ```bash
   git check-attr -a -- notes.txt run.bat logo.png
   ```

   سترى أسطرًا مثل:

   ```text
   notes.txt: text: set
   notes.txt: eol: lf
   run.bat: text: set
   run.bat: eol: crlf
   logo.png: binary: set
   logo.png: diff: unset
   logo.png: merge: unset
   logo.png: text: unset
   ```

   لاحظ أن `binary` ماكرو (Macro) مدمج: يتوسع إلى `-diff -merge -text`، ولهذا تظهر أسطر `unset` الثلاثة.

3. انظر كيف تُخزَّن الملفات في الـIndex مقابل Working Tree:

   ```bash
   git ls-files --eol
   ```

   عمود `i/` هو نهاية السطر في الـIndex (ما سيُعمل له Commit)، و`w/` هو Working Tree، و`attr/` يعرض السمات السارية.

4. اعمل Commit للملف لتنتقل القواعد مع المشروع:

   ```bash
   git add .gitattributes
   git commit -m "chore: add gitattributes"
   ```

5. إذا كانت ملفات قد عُمل لها Commit بنهايات خاطئة قبل إضافة القواعد، أعد تطبيعها (Renormalize) مرة واحدة:

   ```bash
   git add --renormalize .
   git status
   ```

   راجع التغييرات في Staging Area، ثم اعمل لها Commit منفصلًا باسم واضح.

## سمات شائعة (Common Attributes)

| السمة (Attribute) | المعنى |
|---|---|
| `text` | معاملة الملف كنصي؛ تطبيع نهايات الأسطر إلى LF في الـRepository |
| `text=auto` | ترك Git يقرر هل الملف نصي، ثم التطبيع إن كان كذلك |
| `-text` | عدم تحويل نهايات الأسطر لهذا الملف أبدًا |
| `binary` | ماكرو لـ`-diff -merge -text`: المعاملة كثنائي |
| `eol=lf` / `eol=crlf` | فرض نهاية السطر هذه في Working Tree (يُضمّن `text`) |
| `diff` / `-diff` | توليد Text Diff، أو عدم عمل Diff لهذا الملف أبدًا |
| `diff=markdown` | استخدام Diff Driver مسمّى (المدمجة تشمل `markdown` و`python` و`ruby`) |
| `merge` / `-merge` | السماح بـText Merging، أو إبقاء جانب واحد عند التعارض (Conflict) |
| `export-ignore` | استبعاد المسار من صادرات `git archive` |
| `linguist-generated` | خاص بـGitHub: طيّ الملف في Pull Request Diffs |

الأنماط (Patterns) تتبع أسلوب `.gitignore` نفسه: `*.txt` يطابق في أي مستوى، و`/docs/*.md` مثبّت في الجذر، والنمط المنتهي بـ`/` يطابق مجلدًا (Directory).

يمكن للسمات أيضًا أن تعيش في `.gitattributes` داخل مجلد فرعي (تنطبق تحته فقط)، أو في `.git/info/attributes` (محلي لنسختك Clone، ولا يُعمل له Commit أبدًا)، أو في الملف المسمّى في `core.attributesFile` (افتراضياتك الشخصية لكل الـRepositories). وعندما تضع ملفات عدة السمة نفسها، يفوز الأقرب إلى الملف، وداخل الملف الواحد يفوز آخر سطر مطابق.

## أوامر جاهزة (Commands)

```bash
# Show all attributes that apply to files
git check-attr -a -- notes.txt logo.png

# Show one attribute only
git check-attr eol -- notes.txt

# Line endings in index vs working tree, with attributes
git ls-files --eol

# Re-apply the rules to already-tracked files
git add --renormalize .

# Commit the rules with the project
git add .gitattributes
git commit -m "chore: add gitattributes"
```

## أخطاء شائعة (Common Mistakes)

- **توقّع أن تصلح القواعد Commits قديمة:** `.gitattributes` يؤثر في Checkouts وCommits جديدة. الملفات المخزنة بـCRLF تبقى كذلك حتى تشغّل `git add --renormalize .` وتعمل Commit للنتيجة.
- **نسيان عمل Commit لملف `.gitattributes`:** القواعد غير المُسلَّمة تحمي جهازك فقط؛ ويظل زملاؤك يصطدمون بالمشاكل نفسها.
- **تعليم ملف نصي `binary` بالخطأ:** عندها يتوقف Git عن عرض Diffs وعن عمل Merge له، ما يخفي تغييرات حقيقية.
- **استخدام `export-ignore` وتوقّع أن يتجاهل الملفات:** يؤثر فقط في صادرات `git archive`. لإيقاف تتبع (Tracking) الملفات ما زلت تحتاج `.gitignore` (الدرس 11).
- **أخطاء الأنماط:** `build` و`build/` ليسا الشيء نفسه، والنمط بلا شرطة مائلة يطابق في أي عمق. تحقق بـ`git check-attr -a` بدل التخمين.
- **الاعتماد محليًا على سمات خاصة بـGitHub فقط:** `linguist-generated` وأخواتها يقرأها GitHub؛ وGit العادي يتجاهلها، وهذا غير ضار لكنه يستحق المعرفة.

## تمرين (Exercise)

1. في مشروع تجريبي، أضف `.gitattributes` يضع `* text=auto eol=lf`، ويعلّم `*.png` كـ`binary`، ويعطي `*.bat` القيمة `eol=crlf`.
2. أنشئ `notes.txt` و`run.bat` و`logo.png` وهميًا، ثم شغّل `git check-attr -a` على الثلاثة واقرأ الناتج.
3. أضف الملفات وشغّل `git ls-files --eol`؛ وحدّد أعمدة `i/` و`w/` و`attr/` لكل ملف.
4. أضف مجلد `build/` فيه ملف، وعلّمه `export-ignore`، واعمل Commit لكل شيء، وتأكد أن `git archive --format=tar HEAD | tar -tf -` لا يعرض مخرجات البناء.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: gitattributes](https://git-scm.com/docs/gitattributes)
- [Git documentation: git-check-attr](https://git-scm.com/docs/git-check-attr)
- [Git documentation: git-archive](https://git-scm.com/docs/git-archive)

---

[السابق: Checking Repository Integrity — `git fsck`](54-checking-repository-integrity.md) · [فهرس مسار Git](README.md) · [التالي: Line Endings: LF and CRLF](56-line-endings.md)
