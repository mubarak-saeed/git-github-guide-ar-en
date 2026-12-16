# الدرس 38: Wiki

[English version](../../en/github/38-wiki.md)

## ما هو؟

الـWiki مجموعة صفحات Markdown ملحقة بـRepository، منفصلة عن الكود. يناسب التوثيق الذي يتغير كثيرًا ولا يحتاج مراجعة كود (Code Review): الأدلة، والأسئلة الشائعة (FAQs)، وملاحظات الاجتماعات، ونقاشات التصميم. وفي العمق هو Repository Git خاص به: `OWNER/REPO.wiki.git`.

## لماذا تحتاجه؟

- يستطيع غير المطوّرين تحرير الصفحات في المتصفح دون لمس الكود.
- ترتبط الصفحات ببعضها، مكوّنة موقع توثيق صغيرًا.
- لأنه Git، تستطيع أيضًا عمل Clone وتحريره ودفعه محليًا.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: فعّل الـWiki

في **Settings → General → Features**، تأكد أن **Wikis** مفعّلة (مفعّلة افتراضيًا في كثير من الـRepositories).

### الخطوة 2: أنشئ الصفحة الأولى

افتح تبويب **Wiki** وأنشئ الصفحة الرئيسية (Home Page).

### الخطوة 3: أضف بنية

أنشئ صفحات أخرى وشريطًا جانبيًا مخصصًا (Sidebar) بصفحة اسمها `_Sidebar`.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```text
Repository → Wiki → Create the first page
```

```bash
# حرّر الـWiki محليًا كأي Repository
git clone https://github.com/OWNER/REPO.wiki.git
```

في Repository خاص، يتبع وصول الـWiki صلاحيات الـRepository.

## جرّبه على GitHub (Try it on GitHub)

[Wiki هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/wiki)

## أخطاء شائعة (Common Mistakes)

- وضع توثيق في الـWiki يجب أن يطابق إصدارًا معينًا — التوثيق المُصدَّر (Versioned Docs) مكانه الـRepository نفسه.
- Wiki بصفحة يتيمة واحدة دون روابط؛ أضف شريطًا جانبيًا حتى تُوجَد الصفحات.
- نسيان أن الـWiki Repository منفصل، فطلبات دمج الكود لا تحدّثه أبدًا.

## تمرين (Exercise)

1. أنشئ صفحة Wiki رئيسية ترتبط بصفحتين أخريين.
2. اعمل Clone لRepository الـWiki وادفع تعديلًا من حاسوبك.

## المصادر الرسمية (Official References)

- [About wikis](https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis)
- [Adding or editing wiki pages](https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages)

---

[⬅ السابق: README.md](37-readme-file.md) · [الفهرس](README.md) · [التالي: LICENSE ➡](39-license.md)
