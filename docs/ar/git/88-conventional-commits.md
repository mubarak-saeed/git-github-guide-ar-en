# الدرس 88: Conventional Commits

[English version](../../en/git/88-conventional-commits.md)

## ما هو؟

**Conventional Commits** مواصفة لرسائل Commit تجعل History مقروءًا للبشر والأدوات معًا. كل رسالة تتبع هذا الشكل:

```text
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

الأنواع الشائعة:

| النوع (Type) | المعنى |
|---|---|
| `feat` | ميزة جديدة |
| `fix` | إصلاح خطأ |
| `docs` | توثيق فقط |
| `refactor` | تغيير كود لا يصلح خطأ ولا يضيف ميزة |
| `test` | إضافة اختبارات أو تصحيحها |
| `chore` | صيانة لا تغيّر كود التطبيق |
| `perf` | تحسين أداء |
| `style` | تنسيق لا يغيّر المعنى |

**Scope** اختياري بين قوسين يسمي المنطقة: `feat(api): add token login`. **Breaking Change** يُوسم بـ`!` قبل النقطتين — `feat(api)!: require token` — و/أو Footer `BREAKING CHANGE:` يشرح ما انكسر. تحت Semantic Versioning، `fix` يقابل إصدار Patch، و`feat` إصدار Minor، وBreaking Change إصدار Major، ولهذا تستطيع الأدوات توليد Changelogs وزيادات إصدار من هذه الرسائل.

```mermaid
flowchart LR
    M["feat(api)!: require token on every request"] --> T["type: feat"]
    M --> S["scope: api"]
    M --> B["!: breaking change"]
    M --> D["description: require token..."]
    T --> V[Tools derive changelog + version bump]
    B --> V
```

## لماذا تحتاجه؟

- يصبح History قابلًا للمسح: النوع وحده يخبر قارئًا أي نوع تغيير كل Commit.
- تستطيع Changelogs وزيادات Semantic Versioning أن تُولَّد تلقائيًا وبموثوقية.
- يستطيع المراجعون وأنت مستقبلًا بحث History حسب النوع، مثلًا كل الإصلاحات منذ الإصدار الأخير.
- الصيغة تجبر وصفًا واضحًا قصيرًا لتغيير Atomic واحد (الدرس السابق).

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: كتابة Commits اليومية بالصيغة

```bash
git commit -m "feat: add login form"
git commit -m "fix: prevent login crash on empty password"
git commit -m "docs: document greeting"
git commit -m "chore(release): bump version to 1.1.0"
```

### الخطوة 2: وسم Breaking Change

```bash
printf 'api v2\n' > api.txt
git add api.txt
git commit -m "feat(api)!: require token on every request" \
  -m "BREAKING CHANGE: anonymous requests are no longer accepted."
```

### الخطوة 3: التحقق من الرسالة

```bash
git log -1 --format='%s%n%b'
```

الناتج:

```text
feat(api)!: require token on every request
BREAKING CHANGE: anonymous requests are no longer accepted.
```

يحمل الموضوع النوع وScope وعلامة الكسر والوصف؛ وFooter يوضح الأثر لأي شخص يرقّي.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git commit -m "feat: add search box"` | Commit ميزة |
| `git commit -m "fix(auth): reject expired tokens"` | إصلاح بـScope |
| `git commit -m "feat(api)!: require token"` | Breaking Change، موسوم بـ`!` |
| `git commit -m "feat: ..." -m "BREAKING CHANGE: ..."` | Breaking Change مشروح في Footer |
| `git log --oneline -10` | مسح History حسب النوع بنظرة |
| `git log --grep='^fix' --oneline` | عرض Commits الإصلاح فقط |
| `git log -1 --format='%s%n%b'` | عرض الرسالة الكاملة لآخر Commit |

## أخطاء شائعة (Common Mistakes)

- **اختراع أنواع** مثل `update:` أو `change:` أو `misc:`: الأدوات والزملاء يتوقعون المجموعة القياسية. اختر أقرب نوع قياسي.
- **إخفاء Breaking Change:** إن وجب على مستخدمين موجودين تغيير كودهم أو إعدادهم، اوسمه بـ`!` وFooter `BREAKING CHANGE:` — لا تدعه ينزلق أبدًا كـ`feat` عادي.
- **أوصاف غامضة** مثل `fix: bug` أو `feat: stuff`: الوصف يجب أن يقول ما تغيّر، بصيغة الأمر: "add" و"prevent" و"require".
- **تكبير الوصف أو إنهاؤه بنقطة بلا اتساق:** اختر أسلوبًا واحدًا — شائعًا أحرف صغيرة، بلا نقطة أخيرة — وأبقِه موحدًا.
- **رسالة واحدة لعدة تغييرات:** Conventional Commits يفترض Atomic Commits. قسّم التغيير أولًا، ثم وسّم كل جزء.
- **استخدام `chore` لكل شيء:** إصلاح مرئي للمستخدم موسوم `chore` يختفي من Changelog المولّد. وسّم حسب الأثر الحقيقي.

## تمرين (Exercise)

1. في Repository تجريبي، اعمل Commit واحدًا من كل نوع: `feat` و`fix` و`docs` و`chore`، كلٌّ بوصف واضح.
2. اعمل Commit خامسًا بـScope، مثل `fix(auth): ...`.
3. اعمل Commit سادسًا هو Breaking Change، مستخدمًا كلًا من `!` وFooter `BREAKING CHANGE:`.
4. شغّل `git log --oneline -6` و`git log --grep='^fix' --oneline`، وأكّد أن History سهل المسح والتصفية.

## المصادر الرسمية (Official References)

يتبع هذا الدرس المصادر الرسمية التالية:

- [Conventional Commits specification](https://www.conventionalcommits.org/en/v1.0.0/)
- [Semantic Versioning](https://semver.org/)
- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Git documentation: git-log](https://git-scm.com/docs/git-log)

---

[السابق: Atomic commits](87-atomic-commits.md) · [فهرس مسار Git](README.md) · [التالي: Reviewing changes before committing](89-reviewing-changes-before-committing.md)
