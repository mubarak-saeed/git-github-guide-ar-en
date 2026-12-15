# الدرس 48: Searching Code — `git grep`

[English version](../../en/git/48-searching-code.md)

## ما هو؟

أمر `git grep` يبحث عن كلمة أو نمط (Pattern) داخل الملفات التي يتابعها Git. افتراضيًا يبحث في الملفات Tracked في Working Tree عندك، فيرى فقط الملفات التي يعرفها Git — الملفات Untracked تُتخطى ما لم تطلبها.

يستطيع أيضًا البحث داخل Commit قديم، وهذا ما يجعله مختلفًا عن بحث المجلد بمحرر: تستطيع أن تسأل "أين استُخدم `login` قبل Commitين؟" دون عمل Checkout لأي شيء.

```mermaid
flowchart LR
    A["git grep -n 'TODO'<br/>الملفات Tracked الآن"] --> B["src/app.txt:3:TODO: add tests"]
    C["git grep -n 'login' HEAD~2<br/>ملفات في Commit قديم"] --> D["HEAD~2:src/app.txt:2:login feature"]
```

## لماذا تحتاجه؟

- لإيجاد كل مكان تُستخدم فيه Function أو Variable أو كلمة قبل إعادة تسميتها أو حذفها.
- لجمع كل ملاحظات `TODO` المتروكة في المشروع.
- للتحقق إن كانت كلمة ما زالت موجودة في نسخة قديمة من Code.
- للبحث في الملفات Tracked فقط، متجاهلًا Build Output وضجيج Untracked الآخر.

## مثال عملي خطوة خطوة (Practical Example)

افترض أن `src/app.txt` يحتوي سطر `signin feature` وسطرَي `TODO`، كما في الدروس السابقة.

1. ابحث عن كلمة، مع أرقام الأسطر:

   ```bash
   git grep -n 'TODO'
   ```

   ```text
   src/app.txt:3:TODO: add tests
   src/app.txt:4:TODO: add docs
   ```

   كل نتيجة `file:line:matching text`. دون `-n`، يطبع Git الملف والسطر المطابق فقط.

2. تجاهل حالة الأحرف بـ`-i`:

   ```bash
   git grep -n -i 'SIGNIN'
   ```

   ```text
   src/app.txt:2:signin feature
   ```

3. اعرض أسماء الملفات المطابقة فقط، أو عدّ المطابقات لكل ملف:

   ```bash
   git grep -l 'TODO'
   git grep -c 'TODO'
   ```

   ```text
   src/app.txt
   src/app.txt:2
   ```

4. ابحث داخل Commit قديم بتسميته بعد النمط:

   ```bash
   git grep -n 'login' HEAD~2
   ```

   ```text
   HEAD~2:src/app.txt:2:login feature
   ```

   النتائج مسبوقة بـCommit الذي بحثت فيه. ملفاتك الحالية لا تتغير.

5. حدّد البحث بمجلد واحد بـPathspec بعد `--`:

   ```bash
   git grep -n 'TODO' -- src/
   ```

6. ابحث عن أي من كلمتين بتكرار `-e`:

   ```bash
   git grep -n -e 'hello' -e 'Manual'
   ```

   ```text
   docs/manual.md:1:# Manual
   src/app.txt:1:hello world
   ```

7. الملفات Untracked لا يُبحث فيها افتراضيًا. إذا كان `notes.txt` Untracked ويحتوي كلمة `untracked`، فهذا لا يجد شيئًا ويخرج برمز (Exit Code) 1:

   ```bash
   git grep -n 'untracked'
   ```

   أضف `--untracked` لشملها:

   ```bash
   git grep -n --untracked 'untracked'
   ```

   ```text
   notes.txt:1:untracked TODO here
   ```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git grep -n 'TODO'` | بحث الملفات Tracked، مع إظهار أرقام الأسطر |
| `git grep -n -i 'signin'` | بحث متجاهلًا حالة الأحرف |
| `git grep -l 'TODO'` | أسماء الملفات المطابقة فقط |
| `git grep -c 'TODO'` | عدد الأسطر المطابقة لكل ملف |
| `git grep -n -w 'TODO'` | مطابقة كلمات كاملة فقط |
| `git grep -n -F 'TODO:'` | معاملة النمط كنص عادي، لا Regex |
| `git grep -n 'login' HEAD~2` | بحث ملفات Commit قديم |
| `git grep -n 'TODO' -- src/` | البحث داخل `src/` فقط |
| `git grep -n -e 'hello' -e 'Manual'` | مطابقة أي من النمطين |
| `git grep -n --untracked 'word'` | بحث الملفات Untracked أيضًا |
| `git grep --cached -n 'TODO'` | بحث النسخ Staged ‏(Index) |
| `git grep -q 'TODO'` | لا طباعة؛ Exit Code ‏0 يعني "وُجد" |

## أخطاء شائعة (Common Mistakes)

- **توقّع بحث الملفات Untracked:** افتراضيًا لا يُبحث فيها. استخدم `--untracked`، أو اعمل Stage للملف أولًا.
- **نسيان أن النمط Regex:** أحرف مثل `.` و`*` لها معانٍ خاصة. استخدم `-F` لنص حرفي (Literal String)، مثلًا عند بحث `app.txt`.
- **وضع Options بعد النمط:** ‏`git grep 'TODO' --cached` يفشل برسالة `option '--cached' must come before non-option arguments`. Options قبل النمط؛ والمسارات (Paths) بعد `--`.
- **الخلط بين "لا مطابقة" وخطأ:** عندما لا يطابق شيء، `git grep` لا يطبع شيئًا ويخرج برمز 1. هذه نتيجة عادية، لا فشل.
- **بحث History بـ`git grep`:** هو يبحث محتوى الملفات في نقطة زمنية واحدة. لإيجاد *أي Commit* أدخل كلمة أو حذفها، استخدم `git log -S`، الدرس التالي.

## تمرين (Exercise)

1. في أي Repository، ابحث عن كلمة تعرف أنها موجودة بـ`git grep -n 'word'`.
2. كرر بـ`-l` و`-c`، وقارن ماذا تخبرك كل صيغة.
3. أنشئ ملفًا Untracked يحتوي كلمة فريدة، وتأكد أن `git grep` لا يجده، ثم جده بـ`--untracked`.
4. ابحث عن كلمة في Commit قديم بـ`git grep -n 'word' HEAD~1` ولاحظ البادئة في النتائج.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-grep](https://git-scm.com/docs/git-grep)
- [Pro Git: Searching](https://git-scm.com/book/en/v2/Git-Tools-Searching)

---

[السابق: وصف Commit نسبة إلى Tag — `git describe`](47-describing-a-commit-relative-to-a-tag.md) · [فهرس مسار Git](README.md) · [التالي: البحث في History — `git log -S` و`git log -G`](49-searching-history.md)
