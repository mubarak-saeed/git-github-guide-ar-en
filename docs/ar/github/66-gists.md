# الدرس 66: Gists

[English version](../../en/github/66-gists.md)

## ما هو؟

Gist هي مجموعة صغيرة قابلة للمشاركة من ملف واحد أو أكثر — مقتطف (Snippet) أو جزء من سجل (Log) أو سكربت قصير (Script). كل Gist هو أيضًا Git Repository، لذا له سجل تاريخي ويمكن استنساخه (Clone) أو عمل Fork له. Gist **العامة (Public)** قابلة للاكتشاف؛ أما **السرية (Secret)** فغير مدرجة وغير قابلة للبحث، لكن أي شخص يملك الرابط يستطيع فتحها، لذا «سرية» لا تعني «خاصة» (Private).

## لماذا تحتاجه؟

- مشاركة مقتطف (Snippet) دون إنشاء Repository كامل.
- إرسال مثال قابل لإعادة الإنتاج (Reproducible Example) عند طلب المساعدة.
- الاحتفاظ بملاحظات أو سكربتات صغيرة مع سجل إصدارات (Version History).

## مثال عملي خطوة خطوة (Practical Example)

1. اذهب إلى Gist وسجّل الدخول.
2. اكتب وصفًا واضحًا، وسمِّ الملف بامتداد حقيقي مثل `fix.py`، والصق المحتوى.
3. أضف ملفًا ثانيًا إذا احتاج المثال مدخلات ومخرجات.
4. اختر **Create secret gist** لرابط تشاركه مع أشخاص محددين، أو **Create public gist** لمحتوى موجّه للجميع.
5. انسخ الرابط؛ لاحقًا عدّل Gist وتحقق من **Revisions** لرؤية كل تغيير.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# With GitHub CLI
gh gist create fix.py --desc "Reproducible example"
gh gist list
# Clone a gist like any repository
git clone https://gist.github.com/<gist-id>.git
```

## جرّبه على GitHub (Try it on GitHub)

أنشئ Gists أو تصفحها في [gist.github.com](https://gist.github.com/). قبل إنشاء واحدة، ابحث في نصك عن Tokens وكلمات مرور (Passwords) وروابط خاصة.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| وضع أسرار في Secret Gist | «سرية» تعني فقط غير مدرجة. لا تلصق بيانات اعتماد (Credentials) أبدًا؛ وغيّر أي سر كشفته. |
| غياب امتداد الملف | تلوين الصياغة (Syntax Highlighting) واكتشاف اللغة يحتاجان اسمًا مثل `query.sql` وليس `gistfile1`. |
| استخدام Gist كوثائق مشروع | متى احتاج Issues أو اختبارات (Tests) أو عدة مساهمين، انقله إلى Repository. |

## تمرين (Exercise)

أنشئ Secret Gist بملف Markdown واحد يشرح أمرًا تعلمته. عدّله مرة واحدة، ثم افتح Revisions وتأكد أن النسختين مسجلتان.

## المصادر الرسمية (Official References)

- [GitHub Docs: Editing and sharing content with gists](https://docs.github.com/en/get-started/writing-on-github/editing-and-sharing-content-with-gists)
- [GitHub Docs: Creating gists](https://docs.github.com/en/get-started/writing-on-github/editing-and-sharing-content-with-gists/creating-gists)

---

[⬅ السابق: Insights](65-insights.md) · [الفهرس](README.md) · [التالي: GitHub CLI ➡](67-github-cli.md)
