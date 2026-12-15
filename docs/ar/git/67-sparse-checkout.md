# الدرس 67: Sparse Checkout

[English version](../../en/git/67-sparse-checkout.md)

## ما هو؟

Sparse Checkout يحدّ **Working Tree** الخاص بك بمجموعة فرعية من مجلدات الـRepository. الـRepository ما زال يعرف كل ملف، لكن المجلدات التي تختارها فقط تُكتب إلى القرص؛ والباقي مخفي.

هي أداة Monorepos: Repository ضخم واحد، لكنك تعمل فقط على `src/` (أو خدمة واحدة من خمسين).

```mermaid
flowchart LR
    A["Repository<br/>src/ docs/ assets/ services/"] --> B["Sparse Checkout: set src"]
    B --> C["Working Tree<br/>README.md + src/ فقط"]
```

## لماذا تحتاجه؟

- لإبقاء Checkout لـMonorepo صغيرًا وسريعًا على جهازك.
- لتقليل الضوضاء: المحرّرات والبحث والبناءات ترى فقط الجزء الذي تعمل عليه.
- مدمجًا مع Partial Clone (الدرس التالي)، لتجنّب حتى تنزيل الأجزاء التي لا تحتاجها.

## مثال عملي خطوة خطوة (Practical Example)

افترض Repository يحتوي `src/` و`docs/` و`assets/`، وتحتاج `src/` فقط.

### الخطوة 1: Clone دون Checkout، ثم ضبط نمط Sparse

```bash
git clone --no-checkout https://github.com/example/monorepo.git
cd monorepo
git sparse-checkout init --cone
git sparse-checkout set src
git checkout main
```

`--cone` هو الوضع الموصى به: تسمّي مجلدات، ويضمّن Git تلك المجلدات ومحتوياتها وملفات جذر الـRepository. Working Tree الآن يحتوي فقط:

```text
README.md
src/
```

`docs/` و`assets/` ليسا على القرص — لكنهما ما زالا موجودين في الـRepository وفي كل Commit.

### الخطوة 2: رؤية الاختيار وتغييره

```bash
git sparse-checkout list
```

```text
src
```

أضف مجلدًا آخر، أو استبدل الاختيار:

```bash
git sparse-checkout add docs
git sparse-checkout set src assets
```

كل تغيير يحدّث Working Tree فورًا: المجلدات المضمّنة حديثًا تظهر، والمزالة تختفي من القرص (محتواها يبقى آمنًا في الـRepository).

### الخطوة 3: Clone مباشرة إلى Sparse Checkout

لRepository كبير، ادمج Sparse Checkout مع Partial Clone فلا تُنزَّل الملفات غير اللازمة أصلًا:

```bash
git clone --filter=blob:none --sparse https://github.com/example/monorepo.git
cd monorepo
git sparse-checkout set src
```

`--sparse` يبدأ بملفات الجذر فقط معمولًا لها Checkout؛ ثم `set` يضيف مجلداتك.

### الخطوة 4: إيقاف Sparse Checkout

```bash
git sparse-checkout disable
```

يُستعاد Working Tree الكامل.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git sparse-checkout init --cone` | تفعيل Sparse Checkout في وضع Cone (المجلدات) |
| `git sparse-checkout set <dir>...` | استبدال المجلدات المضمّنة |
| `git sparse-checkout add <dir>` | إضافة مجلد إلى الاختيار |
| `git sparse-checkout list` | عرض الاختيار الحالي |
| `git sparse-checkout disable` | استعادة Working Tree الكامل |
| `git clone --filter=blob:none --sparse <url>` | Clone متناثر، تنزيل الملفات عند الطلب |

## أخطاء شائعة (Common Mistakes)

- **الظن أن الملفات المخفية حُذفت:** لم تُحذف. هي في الـRepository؛ Working Tree فقط مرشّح. `git sparse-checkout disable` يعيد كل شيء.
- **عمل Commit لحذف لم تعمله:** لا تستطيع حذف ملفات مخفية بالخطأ بعمل Commit — يعرف Git أنها غائبة عمدًا عن Working Tree.
- **استخدام أنماط غير Cone دون حاجة:** وضع الأنماط الأقدم (`.git/info/sparse-checkout` بأنماط أسلوب `.gitignore`) ما زال موجودًا، لكن وضع Cone أسرع وأبسط. فضّل `--cone`.
- **توقّع أن يوفّر Sparse Checkout وحده حجم التنزيل:** وحده يرشّح Working Tree فقط؛ الـClone نزّل كل شيء أصلًا. ازوجه مع `--filter=blob:none` (Partial Clone) لتوفير النطاق الترددي (Bandwidth) أيضًا.
- **تحرير ملف خارج الاختيار:** إذا لم يكن ملف على القرص، أضف مجلده أولًا بـ`git sparse-checkout add`.

## تمرين (Exercise)

1. في Repository تجريبي، أنشئ `src/` و`docs/` و`assets/` في كل منها ملف، زائد `README.md` في الجذر، واعمل Commit.
2. اعمل له Clone بـ`--no-checkout`، وفعّل وضع Cone، و`set src`، واعمل Checkout ل`main`. تأكد أن `README.md` و`src/` فقط على القرص.
3. شغّل `git sparse-checkout add docs` وتأكد أن `docs/` يظهر.
4. شغّل `git sparse-checkout disable` وتأكد أن الشجرة الكاملة عادت.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-sparse-checkout](https://git-scm.com/docs/git-sparse-checkout)
- [Git documentation: git-clone](https://git-scm.com/docs/git-clone)

---

[السابق: Subtree](66-subtree.md) · [فهرس مسار Git](README.md) · [التالي: Partial Clone](68-partial-clone.md)
