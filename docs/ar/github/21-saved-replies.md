# الدرس 21: Saved Replies

[English version](../../en/github/21-saved-replies.md)

## ما هو؟

**Saved Replies** قوالب تعليقات قابلة لإعادة الاستخدام محفوظة في حسابك في GitHub. عندما تعلّق على Issue أو Pull Request، تستطيع إدراج Saved Reply بضغطتين بدل إعادة كتابة النص نفسه. إنها شخصية لحسابك ومتاحة في كل Repository تعلّق فيه. استخدامات نموذجية: طلب خطوات إعادة إنتاج، شرح سبب إغلاق Issue، أو شكر مساهم لأول مرة.

## لماذا تحتاجه؟

- المشرفون يجيبون الأسئلة نفسها مرارًا؛ الـSaved Replies تجعل تلك الإجابات فورية ومتسقة.
- قوالب مكتوبة جيدًا تبقى مهذبة وكاملة حتى عندما تكون مشغولًا أو متعبًا.
- المساهمون الجدد يحصلون على الإرشاد المفيد نفسه كل مرة، بما فيه روابط التوثيق والإرشادات.

## مثال عملي خطوة خطوة (Practical Example)

1. اذهب إلى إعدادات حسابك في GitHub وافتح **Saved replies** (تحت الشريط الجانبي لإعدادات الحساب).
2. اضغط **Add a saved reply**، وأعطه عنوانًا مثل "Needs reproduction steps"، واكتب جسم Markdown، مضمّنًا أي روابط.
3. احفظه، ثم افتح أي Issue واضغط داخل صندوق التعليق.
4. اضغط أيقونة Saved Replies (أيقونة السهم/المستند في شريط أدوات التعليق) واختر ردّك؛ يُدرج نصه في التعليق.
5. خصّص النص المدرج قبل النشر — أضف اسم الشخص أو تفصيلًا خاصًا بـIssue الخاص به.

## أوامر / خطوات الواجهة (Commands / UI Steps)

تُدار Saved Replies في واجهة الويب فقط؛ لا أمر Git. تدفق العمل:

| الخطوة | أين |
|---|---|
| إنشاء الردود أو تحريرها | [github.com/settings/replies](https://github.com/settings/replies) |
| إدراج ردّ | شريط أدوات صندوق التعليق ← أيقونة Saved Replies ← اختر ردًّا |
| التحرير بعد الإدراج | مباشرة في صندوق التعليق قبل النشر |

مثال جسم Saved Reply:

```markdown
Thanks for the report! To help us reproduce this, could you add:

1. The exact steps that trigger the problem
2. What you expected to happen
3. Your operating system and browser versions

Once we can reproduce it, we can start on a fix.
```

## جرّبه على GitHub (Try it on GitHub)

أنشئ أول Saved Reply في إعدادات حسابك: [Saved replies settings](https://github.com/settings/replies). ثم جرّب إدراجه في تعليق على أي Issue في Repository هذا الدليل: [Issues](https://github.com/mubarak-saeed/git-github-guide-ar-en/issues).

## أخطاء شائعة (Common Mistakes)

- **نشر قوالب دون تحرير:** ردّ يتجاهل خصوصيات الـIssue يبدو آليًا؛ خصّص دائمًا.
- **استخدام Saved Replies لإغلاق Issues بفظاظة:** يجب أن يشرح القالب السبب ويشير إلى بدائل، لا أن يقول "closing" فقط.
- **روابط قديمة داخل الردود:** راجع Saved Replies الخاصة بك عندما ينتقل التوثيق.
- **ردود متشابهة كثيرة جدًا:** مجموعة قصيرة مسماة جيدًا أسرع استخدامًا من قائمة طويلة.
- **توقّع ردود مشتركة للفريق:** Saved Replies تنتمي إلى حسابك الشخصي؛ كل مشرف يحتفظ بمجموعته.

## تمرين (Exercise)

1. أنشئ Saved Replyين: واحد يطلب خطوات إعادة إنتاج، وآخر يشكر مساهمًا ويشرح الخطوات التالية.
2. أدرج كل واحد في صندوق تعليق على Issue تمرين، وخصّص النص، وانشر واحدًا منهما.
3. حرّر Saved Reply في الإعدادات وتأكد أن النص المحدّث يظهر في المرة التالية التي تدرجه فيها.

## المصادر الرسمية (Official References)

- [GitHub Docs: Using saved replies](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/using-saved-replies)

---

[⬅ السابق: Issue Forms & PR Templates](20-issue-forms-and-pr-templates.md) · [الفهرس](README.md) · [التالي: GitHub Actions ➡](22-github-actions.md)
