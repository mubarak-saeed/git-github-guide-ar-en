# الدرس 90: Never committing secrets

[English version](../../en/git/90-never-committing-secrets.md)

## ما هو؟

**Secret** هو أي شيء يمنح وصولًا: كلمات مرور، وAPI Keys، وAccess Tokens، ومفاتيح SSH خاصة، وبيانات اعتماد قاعدة بيانات، وملفات `.env` التي تحتويها. متى عُمل Commit لسر، حذفه في Commit لاحق **لا** يزيله: يبقى في History، وفي كل Clone، و— إن دُفع Push — ربما في العلن، حيث تجد ماسحات آلية مفاتيح مسرّبة خلال دقائق.

القاعدة إذن مطلقة: **الأسرار لا تدخل Commit أبدًا.** أبقِها في Environment Variables أو مدير أسرار (Secret Manager)، وتجاهل الملفات التي تحملها، واعمل Commit لقالب Placeholder فقط مثل `.env.example`.

```mermaid
flowchart LR
    S[Real secret] --> ENV[".env (ignored, local only)"]
    ENV -.->|never committed| X[Git history]
    T[".env.example with placeholders"] --> C[Committed safely]
    G[.gitignore] -->|blocks| ENV
    CHK["git check-ignore + diff review"] --> G
```

## لماذا تحتاجه؟

- مفتاح مسرّب يتيح لأي شخص استخدام حسابك، أو إنفاق حصتك، أو قراءة بياناتك — والإلغاء (Revocation) العلاج الحقيقي الوحيد.
- إعادة كتابة History (الدرس 75) معطِّلة ولا تستطيع استرجاع نسخ عمل لها آخرون Clone أصلًا.
- الوقاية رخيصة: إدخال `.gitignore`، وملف مثال، ومراجعة Diff قبل كل Commit (الدرس السابق).
- يضيف GitHub شبكات أمان — مسح الأسرار (Secret Scanning) وحماية Push تستطيع حظر أنماط أسرار معروفة — لكنها خط دفاع أخير، لا بديل عن إبقاء الأسرار خارجًا.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: تجاهل ملفات الأسرار قبل إنشائها

```bash
printf '.env\n*.pem\n' > .gitignore
```

أضف أنماط Stack الخاص بك أيضًا، مثل `*.key` أو `credentials.json` أو ملفات إعداد محلية — قبل وجود الملفات الحقيقية، فلا تُتعقَّب أبدًا بالصدفة.

### الخطوة 2: عمل Commit لقالب Placeholder، وإبقاء الملف الحقيقي محليًا

```bash
printf 'API_KEY=replace-with-your-own-key\n' > .env.example
printf 'API_KEY=not-a-real-secret-for-demo-only\n' > .env
git add .gitignore .env.example
git commit -m "chore: ignore env files and add example"
```

ينسخ الزملاء `.env.example` إلى `.env` ويملؤون قيمهم؛ القيم الحقيقية لا تغادر جهازهم أبدًا.

### الخطوة 3: التحقق أن ملف السر متجاهَل وغير متعقَّب

```bash
git check-ignore -v .env
git status --short
git ls-files | grep env
```

يبلّغ `git check-ignore -v` أي سطر `.gitignore` يطابق:

```text
.gitignore:1:.env	.env
```

يُظهر `git status --short` لا شيء لـ`.env`، و`git ls-files` يعرض `.env.example` فقط — الملف الحقيقي غير متعقَّب.

### الخطوة 4: مسح Diff المعمول له Stage قبل عمل Commit

```bash
git diff --staged | grep -iE 'api_key|password|secret'
```

لا ناتج يعني لا نمط سر واضح معمول له Stage. اجعل هذا — مع قراءة `git diff --staged` — عادة، وفكّر في Pre-Commit Hook (الدرس 57) أو ماسح مخصص للفريق كله.

### إن عُمل Commit لسر رغم ذلك

1. **دوّره فورًا (Rotate):** ألغِ المفتاح المسرّب وأصدر جديدًا. هذه الخطوة غير اختيارية، حتى إن كان الـRepository خاصًا.
2. أزله من كل History بأداة مثل `git filter-repo` (الدرس 75) وادفع History المعاد كتابته Force Push.
3. أخبر كل من لديه Clone أن يعيد Clone، وافحص سجلات المزوّد بحثًا عن سوء استخدام.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `echo ".env" >> .gitignore` | تجاهل ملف Environment الحقيقي |
| `git check-ignore -v .env` | إظهار أي قاعدة تجاهل تطابق مسارًا |
| `git ls-files` | عرض ملفات متعقَّبة؛ الأسرار يجب ألا تظهر |
| `git rm --cached .env` | إيقاف تعقّب ملف مع إبقائه على القرص |
| `git diff --staged` | قراءة بالضبط ما على وشك عمل Commit له |
| `git log --all --full-history -- .env` | فحص إن دخل مسار History أبدًا |
| `git grep -iE 'api_key\|password\|secret'` | بحث محتوى متعقَّب عن أنماط مشبوهة |

## أخطاء شائعة (Common Mistakes)

- **عمل Commit لـ`.env` «هذه المرة فقط» لمشاركة إعدادات:** شارك `.env.example` بـPlaceholders بدلًا من ذلك؛ القيم الحقيقية تسافر عبر مدير أسرار أو قناة خاصة، لا Git أبدًا.
- **حذف السر في Commit متابِع والشعور بالأمان:** الـCommit القديم ما يزال يحتويه. دوّر السر وأعد كتابة History.
- **إضافة `.env` إلى `.gitignore` بعد تعقّبه أصلًا:** قواعد التجاهل لا تلغي تعقّب ملفات. شغّل `git rm --cached .env`، واعمل Commit لذلك، ودوّر أي شيء تعرّض.
- **ترميز مفاتيح ثابتًا في كود مصدر أو اختبارات:** اقرأها من Environment Variables في كل مكان، بما فيه Scripts وإعداد CI.
- **الثقة بـRepository خاص:** خاص اليوم يستطيع أن يصبح عامًا غدًا، وكل Clone نسخة. القاعدة تنطبق في كل مكان.
- **لصق أسرار حقيقية في Issues أو Pull Requests أو سجلات:** معرّضة بالقدر نفسه هناك. احجب أولًا، ودوّر إن انزلق واحد.

## تمرين (Exercise)

1. في Repository تجريبي، أضف `.env` و`*.pem` إلى `.gitignore` قبل إنشاء أي ملف سر.
2. أنشئ `.env.example` بـPlaceholder و`.env` بقيمة عرض وهمية؛ اعمل Commit لـ`.gitignore` و`.env.example` فقط.
3. أثبت أن الإعداد يعمل: شغّل `git check-ignore -v .env` و`git status --short` و`git ls-files`، وأكّد أن `.env` متجاهَل وغير متعقَّب.
4. اعمل Stage لتغيير غير مؤذٍ وامسحه بـ`git diff --staged | grep -iE 'api_key|password|secret'`؛ أكّد لا مطابقة.

> **التالي:** هذا يكمل مسار Git. مسار GitHub يبدأ بفهرس GitHub.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git وGitHub الرسمي:

- [Git documentation: gitignore](https://git-scm.com/docs/gitignore)
- [Git documentation: git-check-ignore](https://git-scm.com/docs/git-check-ignore)
- [GitHub Docs: About secret scanning](https://docs.github.com/en/code-security/secret-scanning/about-secret-scanning)
- [GitHub Docs: Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

---

[السابق: Reviewing changes before committing](89-reviewing-changes-before-committing.md) · [فهرس مسار Git](README.md) · [التالي: فهرس مسار GitHub](../github/README.md)
