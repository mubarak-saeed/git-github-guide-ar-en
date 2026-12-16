# الدرس 16: CODEOWNERS

[English version](../../en/github/16-codeowners.md)

## ما هو؟

ملف **`CODEOWNERS`** يربط مسارات ملفات في Repository بالأشخاص أو الفرق المسؤولة عنها. عندما يمسّ Pull Request تلك المسارات، يطلب GitHub تلقائيًا مراجعة من المالكين المدرجين. مدمجًا مع حماية الـBranch (Branch Protection) ("require review from code owners")، يضمن أن تعديلات مناطق حساسة — كود دفع، إعدادات CI، توثيق — يعتمدها الأشخاص الذين يعرفونها أفضل.

## لماذا تحتاجه؟

- المراجعون الصحيحون يُطلبون تلقائيًا؛ لا يحتاج الكتّاب معرفة من يملك ماذا.
- المسارات الحساسة تحصل على اعتماد خبير إلزامي بدل الاعتماد على الذاكرة أو حسن النية.
- الملكية موثّقة في الـRepository نفسه، مرئية للجميع.

## مثال عملي خطوة خطوة (Practical Example)

1. أنشئ ملفًا باسم `CODEOWNERS` في جذر الـRepository، أو مجلد `docs/`، أو مجلد `.github/` (موقع `.github/` شائع).
2. أضف قواعد بأنماط مسارات مشابهة لـ`.gitignore`، تليها أسماء مستخدمين أو أسماء فرق أو عناوين بريد إلكتروني.
3. اعمل Commit للملف إلى الـDefault Branch؛ يتحقق GitHub من الصياغة ويحذّر عن مستخدمين أو فرق غير معروفة.
4. افتح Pull Request يغيّر مسارًا مغطى وشاهد GitHub يطلب مراجعة من المالكين تلقائيًا.
5. اختياريًا فعّل **Require review from Code Owners** في حماية الـBranch حتى يصبح اعتمادهم إلزاميًا قبل الدمج.

## أوامر / خطوات الواجهة (Commands / UI Steps)

مثال `.github/CODEOWNERS`:

```text
# Default owner for everything not matched below
*                    @mubarak-saeed

# Documentation is reviewed by the docs team
/docs/               @mubarak-saeed/docs-team
*.md                 @mubarak-saeed

# CI and workflow changes need the maintainers
/.github/workflows/  @mubarak-saeed
```

تُقيَّم القواعد من الأعلى إلى الأسفل، وآخر نمط مطابق يفوز لملف معين. يجب أن يملك المالكون صلاحية كتابة في الـRepository (مباشرة أو عبر فريق) ليكونوا Code Owners صالحين.

## جرّبه على GitHub (Try it on GitHub)

ابدأ إنشاء ملف `CODEOWNERS` في Repository هذا الدليل (ستحتاج صلاحية كتابة لعمل Commit فعليًا): [New file: .github/CODEOWNERS](https://github.com/mubarak-saeed/git-github-guide-ar-en/new/main/.github?filename=CODEOWNERS). في Repository الخاص بك، استبدل المالك والـRepository: `https://github.com/OWNER/REPO/new/main/.github?filename=CODEOWNERS`.

## أخطاء شائعة (Common Mistakes)

- **إدراج أشخاص بلا صلاحية كتابة:** يتجاهل GitHub المالكين غير الصالحين ويعرض تحذير صياغة؛ امنح صلاحية أو استخدم فريقًا.
- **نسيان قاعدة آخر تطابق يفوز (Last-match-wins):** قاعدة `*` واسعة في الأسفل تتجاوز قواعد محددة فوقها.
- **توقّع أن CODEOWNERS وحده يمنع الدمج:** دون حماية Branch تتطلب مراجعة Code Owner، إنه يطلب مراجعات فقط.
- **مالكون لا يردّون أبدًا:** ملكية قديمة تحظر العمل؛ راجع الملف عندما يغيّر الأشخاص أدوارهم.
- **موقع أو اسم ملف خاطئ:** يجب أن يُسمى بالضبط `CODEOWNERS` (بلا امتداد) في الجذر أو `docs/` أو `.github/`.

## تمرين (Exercise)

1. في Repository للتمرين، أضف `.github/CODEOWNERS` يكلّف ملفات `*.md` بنفسك.
2. افتح Pull Request يغيّر ملف Markdown وتأكد أنك تُطلب تلقائيًا كمراجع.
3. أضف قاعدة ثانية أكثر تحديدًا أسفل الأولى وتحقق من سلوك آخر تطابق يفوز.

## المصادر الرسمية (Official References)

- [GitHub Docs: About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)
- [GitHub Docs: About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

---

[⬅ السابق: Code Review](15-code-review.md) · [الفهرس](README.md) · [التالي: Projects ➡](17-projects.md)
