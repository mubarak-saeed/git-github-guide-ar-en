# الدرس 37: README.md

[English version](../../en/github/37-readme-file.md)

## ما هو؟

ملف `README.md` هو الصفحة الأولى (Front Page) للـRepository. يعرضه GitHub أسفل قائمة الملفات، وهو عادةً أول ما يقرأه زائر أو صاحب عمل أو أنت في المستقبل. الـREADME الجيد يقول ما المشروع، وكيف يُشغَّل، وإلى أين تذهب بعد ذلك — في الشاشة الأولى.

## لماذا تحتاجه؟

- يقرر الزوار في ثوانٍ إن كان المشروع حيًا ومفيدًا.
- تعليمات الإعداد (Setup) في الـREADME تمنع الأسئلة المتكررة.
- إنه Markdown معروض، فتعمل الروابط والصور والجداول.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: أنشئ الملف

أضف `README.md` في جذر الـRepository (يتعرّف GitHub عليه أيضًا في `docs/` و`.github/`).

### الخطوة 2: اكتب الأساسيات

العنوان، ووصف من سطر واحد، ولقطة شاشة أو رابط عرض تجريبي (Demo)، والتثبيت، والاستخدام، والرخصة (License).

### الخطوة 3: تحقق من العرض

افتح الصفحة الرئيسية للـRepository واقرأه كما يقرأه غريب.

## أوامر / خطوات الواجهة (Commands / UI Steps)

````markdown
# Project Name

جملة واحدة: ماذا يفعل ولمن هو.

## Quick start

```bash
git clone https://github.com/OWNER/REPO.git
cd REPO
npm install && npm start
```

## License

MIT — انظر [LICENSE](../../../LICENSE).
````

## جرّبه على GitHub (Try it on GitHub)

[README هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/blob/main/README.md)

## أخطاء شائعة (Common Mistakes)

- README يكرر اسم المشروع فقط، دون خطوات تثبيت أو استخدام.
- روابط مطلقة إلى الـRepository الخاص بك تنكسر في الـForks؛ فضّل المسارات النسبية.
- تعليمات لم تعد تطابق الكود. حدّث الـREADME في الـPull Request نفسه الذي يغيّر السلوك.

## تمرين (Exercise)

1. اكتب README فيه وصف وقسم بدء سريع (Quick Start) وقسم رخصة.
2. اطلب من شخص لا يعرف المشروع اتّباعه ودوّن أين يتعثر.

## المصادر الرسمية (Official References)

- [About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)

---

[⬅ السابق: Deployments](36-deployments.md) · [الفهرس](README.md) · [التالي: Wiki ➡](38-wiki.md)
