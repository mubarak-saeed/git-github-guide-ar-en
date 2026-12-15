# الدرس 68: Partial Clone

[English version](../../en/git/68-partial-clone.md)

## ما هو؟

Partial Clone ينزّل فقط جزءًا من كائنات (Objects) Repository عند وقت Clone ويجلب الباقي **عند الطلب**، عندما يحتاجها أمر فعلًا. مرشّح (Filter) يقرر ما يُترك — الأكثر شيوعًا `blob:none`، الذي ينزّل كل Commits وأشجار المجلدات (Directory Trees) لكن لا محتويات ملفات (Blobs) حتى يحتاجها Checkout.

الـRemote الذي عملت Clone منه يصبح **Promisor Remote**: يعد بتوفير الكائنات المفقودة لاحقًا، كلما طلب Git.

```mermaid
flowchart LR
    A["git clone --filter=blob:none"] --> B["Commits + Trees<br/>تُنزَّل الآن"]
    B --> C["محتويات الملفات تُجلب<br/>عند الطلب من Promisor"]
```

لا تخلط أدوات «Clone الصغير» الثلاث:

- **Sparse Checkout** (الدرس السابق) يرشّح Working Tree.
- **Partial Clone** يرشّح أي كائنات تُنزَّل.
- **Shallow Clone** (الدرس التالي) يحدّ عمق History.

تتدمج جيدًا: Partial + Sparse هو إعداد Monorepo القياسي.

## لماذا تحتاجه؟

- لعمل Clone لRepository ضخم في ثوانٍ بدل تنزيل سنوات من محتويات الملفات.
- للعمل في Monorepo تلمس فيه جزءًا صغيرًا: الملفات التي تفتحها فقط تُنزَّل أبدًا.
- لإبقاء History الكامل (على عكس Shallow Clone) مع Clone سريع رغم ذلك.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: Clone بمرشّح

```bash
git clone --filter=blob:none https://github.com/example/monorepo.git
```

ينزّل Git الـHistory والأشجار، ثم يجلب فقط الـBlobs اللازمة لـCheckout الأولي. تصفح History (`git log`) يعمل فورًا؛ وفتح نسخة قديمة من ملف يجلب ذلك الـBlob في تلك اللحظة.

مرشّحات مفيدة أخرى:

```bash
# No trees or blobs at all — the smallest clone; everything is fetched on demand
git clone --filter=tree:0 https://github.com/example/monorepo.git

# Skip blobs larger than 1 MB
git clone --filter=blob:limit=1m https://github.com/example/monorepo.git
```

### الخطوة 2: الدمج مع Sparse Checkout

```bash
git clone --filter=blob:none --sparse https://github.com/example/monorepo.git
cd monorepo
git sparse-checkout set src
```

`src/` فقط (زائد ملفات الجذر) يُعمل له Checkout، وتلك الـBlobs فقط تُنزَّل.

### الخطوة 3: فحص إعدادات Promisor

```bash
git config --get remote.origin.promisor
git config --get remote.origin.partialclonefilter
```

```text
true
blob:none
```

هذه الإعدادات تخبر Git من أين يجلب الكائنات المفقودة، وأي مرشّح استُخدم.

### الخطوة 4: معرفة شرط الخادم

Partial Clone يحتاج خادمًا يدعم ترشيح الكائنات (Object Filtering). GitHub ومضيفون رئيسيون آخرون يدعمون. Clone محلي عادي لا: Clone من مسار محلي أو رابط `file://` يطبع

```text
warning: filtering not recognized by server, ignoring
```

وينفّذ بصمت Clone كاملًا — إعدادات Promisor قد تُسجَّل رغم ذلك، لكن لا شيء رُشّح فعلًا. لخادم مستضاف ذاتيًا، الترشيح يجب تفعيله صراحة (مثلًا `uploadpack.allowFilter`).

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git clone --filter=blob:none <url>` | Clone دون محتويات ملفات؛ جلب Blobs عند الطلب |
| `git clone --filter=tree:0 <url>` | Clone بـCommits فقط؛ جلب Trees وBlobs عند الطلب |
| `git clone --filter=blob:limit=1m <url>` | تخطي Blobs الأكبر من الحد |
| `git clone --filter=blob:none --sparse <url>` | Partial Clone زائد Sparse Checkout |
| `git config --get remote.origin.partialclonefilter` | عرض المرشّح المستخدم لهذا الـClone |

## أخطاء شائعة (Common Mistakes)

- **تجربته ضد مسار محلي ورؤية لا أثر:** Clones محلية/`file://` تحذّر `filtering not recognized by server, ignoring` وتنزّل كل شيء. اختبر Partial Clone ضد مضيف يدعمه.
- **العمل دون اتصال واصطدام كائنات مفقودة:** أوامر تحتاج Blobs غير مجلوبة (Checkout لCommit قديم، `git blame` على ملفات غير ملموسة) تشترط وصول شبكة إلى Promisor Remote.
- **حذف Promisor Remote أو إعادة تسميته:** دونه لا يستطيع Git جلب الكائنات المفقودة. أبقِ `origin` قابلًا للوصول.
- **الخلط بين Partial وShallow:** Partial Clone يبقي History الـCommits الكامل؛ الكائنات هي المفقودة، لا الـCommits. إذا احتجت History حديثًا فقط، Shallow Clone الأداة الأبسط.
- **تشغيل `git fsck` والذعر من كائنات مفقودة:** في Partial Clone، كائنات Promisor المفقودة متوقعة، لا فساد (Corruption).

## تمرين (Exercise)

1. اختر Repository عامًا كبيرًا على مضيف يدعم Partial Clone واعمل له Clone بـ`--filter=blob:none`. قارن وقت Clone وحجم `.git` مع Clone عادي.
2. شغّل `git config --get remote.origin.promisor` و`git config --get remote.origin.partialclonefilter` في Partial Clone.
3. اعمل Checkout لCommit أقدم ولاحظ Git يجلب الـBlobs اللازمة.
4. اعمل Clone لRepository محلي صغير بـ`--filter=blob:none` عبر رابط `file://` ولاحظ تحذير `filtering not recognized by server`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: partial-clone](https://git-scm.com/docs/partial-clone)
- [Git documentation: git-clone](https://git-scm.com/docs/git-clone)

---

[السابق: Sparse Checkout](67-sparse-checkout.md) · [فهرس مسار Git](README.md) · [التالي: Shallow Clone](69-shallow-clone.md)
