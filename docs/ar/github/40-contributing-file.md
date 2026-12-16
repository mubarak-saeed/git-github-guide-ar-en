# الدرس 40: CONTRIBUTING.md

[English version](../../en/github/40-contributing-file.md)

## ما هو؟

ملف `CONTRIBUTING.md` يخبر الناس كيف يساعدون: كيف يهيّئون المشروع، ويشغّلون الاختبارات، ويسمّون الـBranches، وينسّقون الـCommits، ويفتحون Pull Request. يربط GitHub إليه تلقائيًا عندما يفتح شخص Issue أو Pull Request، فتظهر الإرشادات بالضبط عندما تُحتاج.

## لماذا تحتاجه؟

- ينجح المساهمون الجدد دون طرح أسئلة أساسية.
- تصبح المراجعات أسرع لأن المساهمات تصل بالشكل المتوقع.
- يشير إلى أن المشروع يرحّب بالمساعدة — وكيف.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: أنشئ الملف

أضف `CONTRIBUTING.md` في الجذر (يتعرّف GitHub عليه أيضًا في `docs/` و`.github/`).

### الخطوة 2: غطِّ المسار

أوامر الإعداد (Setup)، وأمر الاختبار، واتفاقيات الـBranch والـCommit، وما يحتويه وصف Pull Request جيد.

### الخطوة 3: اربط الملفات ذات الصلة

أشِر إلى مدونة السلوك (Code of Conduct) وقوالب الـIssues.

## أوامر / خطوات الواجهة (Commands / UI Steps)

````markdown
# Contributing

## Setup
```bash
npm install
npm test
```

## Pull requests
- اعمل Branch من `main`: ‏`feat/short-description`
- اجعل كل Pull Request مركّزًا على تغيير واحد
- صِف ما تغيّر وكيف اختبرته
````

## جرّبه على GitHub (Try it on GitHub)

[CONTRIBUTING هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/blob/main/CONTRIBUTING.md)

## أخطاء شائعة (Common Mistakes)

- كتابة قواعد لا يستطيع أحد اتّباعها لأن خطوات الإعداد مفقودة أو قديمة.
- وثيقة طويلة بأسلوب قانوني تُخيف المساهمين لأول مرة؛ اجعلها عملية.
- نسيان ذكر كيفية تشغيل الاختبارات، الخطوة التي تهم المراجعين أكثر من غيرها.

## تمرين (Exercise)

1. اكتب دليل مساهمة فيه أقسام الإعداد والاختبار والـPull Request.
2. افتح Pull Request جديدًا وتأكد أن GitHub يربط إلى الدليل.

## المصادر الرسمية (Official References)

- [Setting guidelines for repository contributors](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors)

---

[⬅ السابق: LICENSE](39-license.md) · [الفهرس](README.md) · [التالي: CODE_OF_CONDUCT.md ➡](41-code-of-conduct.md)
