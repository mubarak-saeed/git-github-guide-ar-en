# الدرس 83: Trunk-based development

[English version](../../en/git/83-trunk-based-development.md)

## ما هو؟

**Trunk-Based Development** سير عمل يدمج فيه الجميع تغييرات صغيرة في Branch واحد — الـ**Trunk**، عادةً `main` — بتكرار كبير، مرة في اليوم على الأقل. لا وجود لـFeature Branches طويلة العمر:

- يعمل المطوّرون Commit مباشرةً على الـTrunk، أو يستخدمون Branches تعيش ساعات لا أسابيع، وتندمج عودةً في اليوم نفسه.
- الميزات غير المنتهية مخفية خلف **Feature Flags** (مفاتيح وقت تشغيل) بدل إبقائها على Branch.
- الاختبارات الآلية والتكامل المستمر (Continuous Integration) يحرسان الـTrunk: كل Commit يُبنى ويُختبر، وTrunk مكسور يُصلَح فورًا.
- تُقطع الإصدارات من الـTrunk عند الحاجة؛ وقد يوجد Release Branch قصير العمر فقط لتثبيت إصدار.

```mermaid
flowchart LR
    A[Small change] --> T[main / trunk]
    B[Small change + feature flag off] --> T
    C[Short-lived branch, merged same day] --> T
    T --> CI[CI: build + tests on every commit]
    CI --> REL[Release from trunk]
```

## لماذا تحتاجه؟

- **مشاكل التكامل تظهر فورًا:** دمج تغييرات ضئيلة يوميًا يتجنب «جحيم الـMerge» في Branches طويلة العمر.
- الـTrunk قريب دائمًا من قابلية الإصدار، ما يمكّن التسليم المستمر (Continuous Delivery).
- Feature Flags تفصل **نشر (Deploy)** الكود عن **إطلاق (Release)** ميزة: الكود يستطيع الإطلاق مخفيًا ويُشغَّل لاحقًا.
- يطالب بانضباط في المقابل: اختبارات آلية قوية، وCommits صغيرة، وعادة فريق بإصلاح Trunk مكسور قبل أي شيء آخر.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: عمل Commit لتغيير صغير كامل مباشرةً على `main`

```bash
git switch main
printf 'flag_new_checkout = false\n' > flags.txt
git add flags.txt
git commit -m "feat: add checkout behind a feature flag"
```

كود الدفع الجديد يستطيع الآن النشر بأمان: الـFlag مطفأ، فيرى المستخدمون التدفق القديم.

### الخطوة 2: مواصلة التكامل بخطوات صغيرة

```bash
printf 'small fix on trunk\n' >> README.md
git commit -am "fix: correct readme wording"
git log --oneline -3
git branch --show-current
```

كل Commit صغير ومختبَر وكامل بذاته — لا أحد ينتظر أيامًا ليتكامل.

### الخطوة 3: إن تفرّعت، أبقِه قصير العمر

```bash
git switch -c fix/login-typo
# make the fix, commit, push, get a quick review
git switch main
git merge --no-ff fix/login-typo
git branch -d fix/login-typo
```

يوجد الـBranch فقط بقدر ما تكفي مراجعة؛ يندمج ويُحذف في اليوم نفسه.

### الخطوة 4: تشغيل الميزة

حين يجهز الدفع، اقلب الـFlag في Commit ضئيل (أو في خدمة Flags لديك) بدل دمج Branch عملاق:

```bash
printf 'flag_new_checkout = true\n' > flags.txt
git commit -am "feat: enable new checkout"
```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git switch main` | العمل على الـTrunk |
| `git commit -m "feat: ..."` | دمج تغيير صغير كامل |
| `git pull --rebase` | المزامنة مع الـTrunk قبل Push، مع إبقاء History خطيًا |
| `git switch -c fix/name` | Branch قصير العمر اختياري للمراجعة |
| `git merge --no-ff fix/name` | دمجه عودةً في اليوم نفسه |
| `git branch -d fix/name` | حذفه فورًا بعد الـMerge |
| `git log --oneline -5` | رؤية التيار الثابت من Commits الـTrunk الصغيرة |

## أخطاء شائعة (Common Mistakes)

- **ترك Branch «قصير العمر» يعيش أسابيع:** هذا سير عمل Feature Branch مجددًا، بألم الـMerge نفسه. ادمج العمل أو قسّمه.
- **عمل Commit لكود غير منتهٍ بلا Flag على الـTrunk:** العمل غير المكتمل يجب أن يُخفى خلف Feature Flag أو يُبقى خارجًا حتى يصبح آمنًا.
- **اختبارات آلية ضعيفة أو بطيئة:** بلا CI سريع، لا أحد يعرف إن كان الـTrunk يعمل، وتنهار الثقة بسير العمل.
- **Commits الانفجار الكبير:** Commit من 2,000 سطر لا يمكن مراجعته أو عكسه بأمان. قسّمه إلى خطوات صغيرة كاملة.
- **تجاهل Trunk مكسور:** حين يفشل CI على `main`، إصلاحه أول عمل الفريق؛ والعمل الجديد ينتظر.
- **ترك Feature Flags ميتة للأبد:** أزل Flag ومسار كوده القديم متى أُطلقت الميزة كليًا.

## تمرين (Exercise)

1. في Repository تجريبي على `main`، أضف ملف `flags.txt` بـFlag مضبوط على `false` واعمل له Commit.
2. اعمل Commitين صغيرين مستقلين إضافيين مباشرةً على `main` واعرضهما بـ`git log --oneline -3`.
3. أنشئ Branch لإصلاح ضئيل، وادمجه عودةً في الجلسة نفسها، واحذفه.
4. اقلب الـFlag إلى `true` في Commit خاص به، كما لو أطلقت الميزة.

## المصادر الرسمية (Official References)

يتبع هذا الدرس المصادر الرسمية التالية:

- [Trunk Based Development](https://trunkbaseddevelopment.com/)
- [Trunk Based Development: Feature Flags](https://trunkbaseddevelopment.com/feature-flags/)
- [Pro Git: Branching Workflows](https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows)
- [Git documentation: git-switch](https://git-scm.com/docs/git-switch)

---

[السابق: GitHub Flow](82-github-flow.md) · [فهرس مسار Git](README.md) · [التالي: Feature branches](84-feature-branches.md)
