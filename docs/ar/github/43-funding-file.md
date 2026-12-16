# الدرس 43: FUNDING.yml

[English version](../../en/github/43-funding-file.md)

## ما هو؟

ملف `FUNDING.yml` يضيف زر **Sponsor** إلى الـRepository، يربط إلى طرق دعم المشروع ماليًا: GitHub Sponsors وPatreon وOpen Collective وKo-fi ومنصات أخرى، إضافة إلى أربعة روابط مخصصة كحد أقصى. يعيش الملف في مجلد `.github/`.

## لماذا تحتاجه؟

- يستطيع المستخدمون المستفيدون من عملك دعمه بنقرة واحدة.
- تُعلَن كل روابط التمويل في ملف صغير واحد قابل للمراجعة.
- يظهر الزر في صفحة الـRepository وفي قوائم الرعاة (Sponsor Listings).

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: انضم إلى منصة تمويل

لـGitHub Sponsors، سجّل حسابك أولًا؛ المنصات الأخرى تحتاج فقط اسم المستخدم أو الرابط.

### الخطوة 2: أنشئ الملف

أضف `.github/FUNDING.yml` بمفتاح واحد لكل منصة تستخدمها.

### الخطوة 3: تحقق من الزر

افتح صفحة الـRepository وتأكد أن زر **Sponsor** ظهر.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```yaml
# .github/FUNDING.yml
github: [OWNER]
patreon: your-username
ko_fi: your-username
custom: ["https://example.com/donate"]
```

ضمّن فقط المنصات التي لديك حساب فيها فعلًا؛ واحذف المفاتيح التي لا تستخدمها.

## جرّبه على GitHub (Try it on GitHub)

[موقع FUNDING.yml المتوقع في هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/blob/main/.github/FUNDING.yml)

## أخطاء شائعة (Common Mistakes)

- وضع الملف في جذر الـRepository بدل `.github/`، فلا يظهر زر.
- إدراج اسم مستخدم GitHub Sponsors غير مسجّل في البرنامج.
- الربط إلى صفحات تمويل فارغة أو مهجورة.

## تمرين (Exercise)

1. أنشئ `.github/FUNDING.yml` برابط تمويل حقيقي واحد على الأقل.
2. أعد تحميل صفحة الـRepository واعثر على زر Sponsor.

## المصادر الرسمية (Official References)

- [Displaying a sponsor button in your repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository)
- [About GitHub Sponsors](https://docs.github.com/en/sponsors/getting-started-with-github-sponsors/about-github-sponsors)

---

[⬅ السابق: SECURITY.md](42-security-policy.md) · [الفهرس](README.md) · [التالي: Stars & Watch ➡](44-stars-and-watch.md)
