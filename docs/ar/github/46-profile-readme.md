# الدرس 46: Profile README

[English version](../../en/github/46-profile-readme.md)

## ما هو؟

ملف تعريف الملف الشخصي (Profile README) هو ملف Markdown يظهر أعلى ملفك الشخصي في GitHub. يعيش في Repository عام خاص يطابق اسمه اسم المستخدم عندك تمامًا، داخل ملف `README.md` في جذره.

## لماذا تحتاجه؟

- يعرّف بك للزوار: من أنت، وماذا تبني، وأين يتواصلون معك.
- يمكنه إبراز المشاريع المميزة والمهارات والعمل الحالي في مكان واحد.
- يحوّل ملفك الشخصي من قائمة Repositories إلى صفحة أعمال (Portfolio) قصيرة.

## مثال عملي خطوة خطوة (Practical Example)

1. أنشئ Repository **عامًا** جديدًا باسمه مطابق تمامًا لاسم المستخدم عندك (مثل `mubarak-saeed/mubarak-saeed`). سيعرض GitHub تلميحًا بأنه Repository خاص.
2. هيّئه بملف `README.md`.
3. حرّر الـREADME: مقدمة من سطر واحد، وتقنياتك الرئيسية، وروابط المشاريع المميزة، وروابط التواصل.
4. اعمل Commit للتغيير وافتح ملفك الشخصي لترى الـREADME معروضًا في الأعلى.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```markdown
# Hi, I'm Your Name

Full-stack developer building web and mobile products.

- Working with: Laravel, Flutter, Next.js
- Featured project: [Project name](https://example.com)
- Reach me: [LinkedIn](https://www.linkedin.com/)
```

يمكنك أيضًا عمل Clone وتحريره محليًا:

```bash
git clone https://github.com/OWNER/OWNER.git
cd OWNER
# edit README.md, then commit and push
git add README.md
git commit -m "Update profile README"
git push
```

## جرّبه على GitHub (Try it on GitHub)

➡ [أنشئ الـRepository الخاص المسمى باسم المستخدم عندك](https://github.com/new)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| تسمية الـRepository باسم مختلف عن اسم المستخدم | يجب أن يطابق اسم المستخدم تمامًا، وإلا لن يعرضه GitHub في ملفك الشخصي. |
| جعل الـRepository خاصًا (Private) | يجب أن يكون Repository ملف تعريف الملف الشخصي عامًا ليظهر. |
| كتابة سيرة ذاتية طويلة | اجعله سريع المسح: أسطر قليلة وعمل مميز وروابط أفضل من جدار نص. |
| ادعاء مهارات أو أرقام لا تستطيع إثباتها | انشر فقط ما تستطيع إظهاره؛ فقد يتحقق الزوار من الـRepositories عندك. |

## تمرين (Exercise)

1. أنشئ Repository اسم المستخدم عندك مع README.
2. أضف مقدمة وثلاث تقنيات ورابط مشروع مميز واحد.
3. افتح ملفك الشخصي في نافذة خاصة (Private/Incognito) لترى ما يراه الزوار.

## المصادر الرسمية (Official References)

- [Managing your profile README](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme)
- [About your profile](https://docs.github.com/en/account-and-profile/concepts/personal-profile)

---

[⬅ السابق: Sponsors](45-sponsors.md) · [الفهرس](README.md) · [التالي: Achievements ➡](47-achievements.md)
