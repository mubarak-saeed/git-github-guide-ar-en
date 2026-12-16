# الدرس 85: GitHub Classroom

[English version](../../en/github/85-github-classroom.md)

## ما هو؟

GitHub Classroom يساعد المعلمين على إدارة الأعمال الدراسية على GitHub. ينتمي فصل دراسي (Classroom) إلى منظمة؛ وكل **واجب (Assignment)** يعطي كل طالب (أو مجموعة) Repository خاصًا به منشأ من كود بداية (Starter Code)، واختياريًا مع اختبارات **تصحيح تلقائي (Autograding)** تعمل عند كل Push. يتتبع المعلمون التقدم من لوحة معلومات (Dashboard)، ويتركون ملاحظات عبر Pull Requests، ويستطيعون ربط قائمة طلاب (Roster) أو نظام إدارة تعلم (Learning Management System).

## لماذا تحتاجه؟

- إعطاء كل طالب Repository متماثلًا جاهزًا للبرمجة بنقرة واحدة.
- التصحيح تلقائيًا بالاختبارات، مع مراجعة سجل Git الحقيقي أيضًا.
- تعليم سير عمل GitHub الفعلي الذي سيستخدمه الطلاب في العمل.

## مثال عملي خطوة خطوة (Practical Example)

1. أنشئ فصلًا دراسيًا مرتبطًا بمنظمتك وأضف الطلاب عبر قائمة الطلاب أو رابط دعوة.
2. أنشئ واجبًا: اختر عملًا فرديًا أو جماعيًا، وعيّن موعدًا نهائيًا، واختر Template Repository ككود بداية.
3. أضف اختبارات تصحيح تلقائي تعمل عند Push، مع نقاط لكل اختبار إذا أردت درجة.
4. شارك رابط دعوة الواجب؛ كل طالب يقبل ويستلم Repository الخاص به.
5. تابع التسليمات في لوحة معلومات الفصل، وافتح Repository طالب، وقدّم ملاحظات في Feedback Pull Request.

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `classroom.github.com → New classroom → organization → New assignment → starter code + autograding + deadline → invitation link`. بعدها يعمل الطلاب بشكل طبيعي:

```bash
git clone https://github.com/OWNER/assignment-USERNAME.git
# edit, commit, push — autograding runs on each push
```

## جرّبه على GitHub (Try it on GitHub)

ابدأ من [classroom.github.com](https://classroom.github.com/). تحتاج منظمة تديرها؛ أنشئ منظمة اختبارية مجانية أولًا إذا لم تكن لديك واحدة.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| استخدام Repository مشترك واحد لكل الطلاب | الطلاب يكتبون فوق عمل بعضهم وينسخونه. الواجبات تنشئ Repository واحدًا لكل طالب أو مجموعة. |
| اختبارات تصحيح تلقائي يستطيع الطلاب تعديلها للنجاح | أبقِ الاختبارات الحقيقية محمية أو خارج Repository الطالب، وعامل الاختبارات المرئية كإرشاد. |
| غياب موعد نهائي أو سياسة تأخير في الواجب | عيّنهما في Classroom حتى تقرر الطوابع الزمنية التأخير، لا الجدالات. |

## تمرين (Exercise)

أنشئ فصلًا دراسيًا اختباريًا بواجب فردي واحد من Template Repository، واقبله بحساب ثانٍ إن أمكن، وادفع Commit، وتأكد أن التصحيح التلقائي يبلّغ عن نتيجة.

## المصادر الرسمية (Official References)

- [GitHub Docs: About GitHub Classroom](https://docs.github.com/en/education/manage-coursework-with-github-classroom/get-started-with-github-classroom/about-github-classroom)
- [GitHub Docs: Create an individual assignment](https://docs.github.com/en/education/manage-coursework-with-github-classroom/teach-with-github-classroom/create-an-individual-assignment)

---

[⬅ السابق: Enterprise Managed Users](84-enterprise-managed-users.md) · [الفهرس](README.md) · [التالي: الفهرس ➡](README.md)
