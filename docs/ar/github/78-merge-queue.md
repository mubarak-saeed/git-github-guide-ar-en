# الدرس 78: Merge Queue

[English version](../../en/github/78-merge-queue.md)

## ما هو؟

قائمة انتظار الدمج (Merge Queue) تصفّ Pull Requests الموافق عليها وتدمجها واحدًا تلو الآخر، مختبرة كل واحد مقابل أحدث حالة Base Branch مضافًا إليها Pull Requests التي قبله. ينشئ GitHub فروع Merge Group مؤقتة ويشغّل فحوصاتك المطلوبة هناك، فيبقى `main` أخضر حتى عندما تصل Pull Requests كثيرة في يوم واحد. تُفعّل عبر Branch Protection أو Ruleset، ويجب أن تستجيب Workflows لحدث `merge_group`.

## لماذا تحتاجه؟

- إنهاء دورة «حدّث Branch، انتظر CI، شخص آخر دمج أولًا».
- اكتشاف التعارضات بين Pull Requests نجح كل منها وحده.
- إبقاء `main` المزدحم قابلًا للإصدار دائمًا.

## مثال عملي خطوة خطوة (Practical Example)

1. تأكد أن Repository مؤهل وأن `main` يطلب Status Checks أصلًا.
2. في Branch Protection أو Ruleset، فعّل **Require merge queue** واختر إعدادات التجميع والمهلة.
3. أضف `merge_group` إلى مشغّلات Workflow حتى تعمل الفحوصات المطلوبة للقائمة.
4. في Pull Request موافق عليه، اختر **Merge when ready** لإدخاله القائمة.
5. راقب القائمة: GitHub يختبر Merge Group، ثم يدمج تلقائيًا إذا نجحت الفحوصات.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```yaml
# Required checks must also run for the merge queue
on:
  pull_request:
  merge_group:
```

خطوات الواجهة: `Settings → Branches → rule for main → Require merge queue`. بعدها يستخدم المساهمون **Merge when ready** في Pull Request.

## جرّبه على GitHub (Try it on GitHub)

إعدادات القائمة تعيش مع Branch Protection في [Settings → Branches](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/branches)؛ وPull Requests في القائمة تظهر في [قائمة Pull Requests](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulls). التوفر يعتمد على الخطة ونوع Repository — تحقق من الصفحة الرسمية أدناه.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| نسيان مشغّل `merge_group` | الفحوصات المطلوبة لا تبلّغ أبدًا لـMerge Group وتتوقف القائمة. |
| CI طويل جدًا على كل إدخال قائمة | القائمة تضاعف تشغيلات CI. أبقِ الفحوصات المطلوبة سريعة وانقل المجموعات البطيئة إلى مكان آخر. |
| تفعيلها على Repository هادئ | مع دمج واحد في اليوم، تضيف القائمة انتظارًا دون فائدة. استخدمها عندما يكون الازدحام حقيقيًا. |

## تمرين (Exercise)

تحقق مما إذا كان أنشط Repository لديك مؤهلًا لـMerge Queue. اسرد فحوصاته المطلوبة وتأكد أن كل Workflow سيعمل على `merge_group`؛ ولاحظ أيها سيوقف القائمة.

## المصادر الرسمية (Official References)

- [GitHub Docs: Managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue)
- [GitHub Docs: About protected branches: require merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-merge-queue)

---

[⬅ السابق: Required Checks](77-required-checks.md) · [الفهرس](README.md) · [التالي: Auto-merge ➡](79-auto-merge.md)
