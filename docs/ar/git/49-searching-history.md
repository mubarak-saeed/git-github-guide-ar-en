# الدرس 49: Searching History — `git log -S` و`git log -G`

[English version](../../en/git/49-searching-history.md)

## ما هو؟

أمر `git grep` (الدرس السابق) يبحث محتوى الملفات في نقطة زمنية واحدة. أما `git log -S` و`git log -G` فيبحثان *عبر History*: يعرضان Commits التي ظهرت فيها كلمة أو نمط، أو اختفت، أو تغيّرت. هذه التقنية تسمى "Pickaxe".

الخياران يختلفان فيما يُعد مطابقة:

- `-S 'word'` ‏(Pickaxe): Commits التي تغيّر فيها **عدد مرات ظهور** الكلمة — أُضيفت أو حُذفت.
- `-G 'pattern'`: Commits التي في Diff الخاص بها سطر مضاف أو محذوف **يطابق Regex**، حتى لو بقي العدد الكلي نفسه.

```mermaid
flowchart LR
    A["Commit 1<br/>login feature"] --> B["Commit 2<br/>signin feature"]
    B --> C["Commit 3<br/>TODO wording clarified"]
    A -. "git log -S 'login'<br/>العدد تغيّر" .-> B
    B -. "git log -G 'TODO'<br/>السطر تغيّر، العدد نفسه" .-> C
```

## لماذا تحتاجه؟

- لإيجاد Commit الذي أدخل Function أو إعدادًا أو خطأ.
- لإيجاد متى حُذفت كلمة أو أُعيدت تسميتها، وفي أي Commit.
- للإجابة عن "متى بدأ هذا السطر يقول ذلك؟" دون قراءة Log كله.

## مثال عملي خطوة خطوة (Practical Example)

افترض أن History يحتوي: `feat: add app and guide` (مع سطر `login feature`)، ثم `refactor: rename login to signin`، ثم `docs: clarify TODO wording` (يعيد صياغة سطر `TODO` دون إضافة واحد أو حذف واحد).

1. جد أين ظهرت `login` أو اختفت:

   ```bash
   git log --oneline -S 'login'
   ```

   ```text
   f718860 refactor: rename login to signin
   1aa91f9 feat: add app and guide
   ```

   Commit الأول أضاف `login`؛ والثاني حذفها. كلاهما غيّر العدد، فكلاهما معروض، الأحدث أولًا.

2. جد أين أُدخلت `signin`:

   ```bash
   git log --oneline -S 'signin'
   ```

   ```text
   f718860 refactor: rename login to signin
   ```

3. استخدم `-G` مع Regex لالتقاط أي من الكلمتين في سطر متغيّر:

   ```bash
   git log --oneline -G 'login|signin'
   ```

   ```text
   f718860 refactor: rename login to signin
   1aa91f9 feat: add app and guide
   ```

4. انظر الفرق بين `-S` و`-G`. Commit صياغة `TODO` غيّر سطر `TODO` لكن أبقى العدد اثنين:

   ```bash
   git log --oneline -S 'TODO'
   git log --oneline -G 'TODO'
   ```

   ```text
   f718860 refactor: rename login to signin
   1aa91f9 feat: add app and guide
   3a63a77 docs: clarify TODO wording
   f718860 refactor: rename login to signin
   1aa91f9 feat: add app and guide
   ```

   ‏`-S` يفوّت Commit الصياغة لأن العدد لم يتغير؛ و`-G` يشمله لأن سطرًا متغيّرًا يطابق.

5. أضف `-p` لرؤية Diff الفعلي لكل Commit مطابق:

   ```bash
   git log -S 'login' -p --oneline
   ```

6. حدّد البحث بملف واحد، أو ابحث كل Branches:

   ```bash
   git log --oneline -S 'login' -- src/app.txt
   git log --oneline --all -S 'feature line'
   ```

7. لا تخلط هذا ببحث رسائل Commit، وهو `--grep`:

   ```bash
   git log --oneline --grep='rename'
   ```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git log --oneline -S 'login'` | Commits التي تغيّر فيها عدد `login` |
| `git log --oneline -G 'login\|signin'` | Commits التي أسطر Diff الخاصة بها تطابق Regex |
| `git log -S 'login' -p` | Commits المطابقة مع Diffs الخاصة بها |
| `git log --oneline -S 'login' -- src/app.txt` | بحث Pickaxe في ملف واحد فقط |
| `git log --oneline --all -S 'word'` | البحث عبر كل Branches |
| `git log --oneline --grep='rename'` | بحث رسائل Commit، لا المحتوى |
| `git log --oneline -S 'word' -n 5` | أحدث 5 مطابقات فقط |

## أخطاء شائعة (Common Mistakes)

- **توقّع أن يجد `-S` كل Commit لمس الكلمة:** إذا كان Commit يعيد صياغة سطر يحتوي الكلمة فقط، يبقى العدد نفسه ويتخطاه `-S`. استخدم `-G` لذلك.
- **نسيان أن `-S` يأخذ نصًا عاديًا افتراضيًا:** ‏`-S 'login|signin'` يبحث عن ذلك النص حرفيًا. لـRegex مع `-S`، أضف `--pickaxe-regex`؛ أو استخدم `-G`، وهو دائمًا Regex.
- **بحث Branch الحالي فقط:** افتراضيًا `git log` يمشي من `HEAD`. أضف `--all` إذا كان التغيير قد يكون على Branch آخر.
- **الخلط بين `--grep` وPickaxe:** ‏`--grep` يطابق رسائل Commit؛ و`-S`/`-G` يطابقان محتوى الملفات.
- **قراءة القائمة بالعكس:** النتائج الأحدث أولًا، فالسطر *الأخير* عادة Commit الذي أدخل الكلمة أولًا.

## تمرين (Exercise)

1. اختر كلمة موجودة في مشروعك وشغّل `git log --oneline -S 'word'` لإيجاد أين أُدخلت.
2. أعد صياغة سطر يحتوي تلك الكلمة دون إضافتها أو حذفها، واعمل Commit، وقارن نتائج `-S` و`-G`.
3. شغّل نفس البحث بـ`-p` واقرأ Diff الخاص بـCommit الذي أدخلها.
4. ابحث رسائل Commit بـ`--grep` ولاحظ كيف تختلف النتائج عن Pickaxe.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-log](https://git-scm.com/docs/git-log)
- [Pro Git: Searching](https://git-scm.com/book/en/v2/Git-Tools-Searching)

---

[السابق: البحث في Code — `git grep`](48-searching-code.md) · [فهرس مسار Git](README.md) · [التالي: History ملف محدد](50-history-of-a-specific-file.md)
