# الدرس 39: LICENSE

[English version](../../en/github/39-license.md)

## ما هو؟

ملف الرخصة (License) يبيّن ما يجوز للآخرين فعله قانونيًا بالكود: استخدامه، أو تعديله، أو بيعه، أو لا شيء من ذلك. دون رخصة، تنطبق حقوق النشر (Copyright) الافتراضية ولا يملك الآخرون إذنًا بإعادة استخدام عملك — حتى لو كان الـRepository عامًا. يكتشف GitHub الرخص الشائعة ويعرضها في صفحة الـRepository.

## لماذا تحتاجه؟

- يحوّل «مرئي للعامة» إلى «قابل لإعادة الاستخدام قانونيًا» — أو عكس ذلك عمدًا.
- يتحقق المساهمون والشركات من الرخصة قبل تبنّي مشروع.
- اختيار رخصة قياسية يجنّبك كتابة نص قانوني بنفسك.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: اختر رخصة

قارن الخيارات في choosealicense.com: رخصة MIT قصيرة ومتساهلة (Permissive)؛ وApache-2.0 تضيف شروط براءات اختراع (Patent)؛ وGPL تشترط بقاء الأعمال المشتقة مفتوحة.

### الخطوة 2: أضف الملف

أنشئ `LICENSE` (أو `LICENSE.md`) في الجذر بنص الرخصة الكامل واسمك والسنة حيث يلزم.

### الخطوة 3: تحقق من الاكتشاف

يعرض GitHub اسم الرخصة في الصفحة الرئيسية للـRepository عندما يتعرّف على الملف.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```text
Repository → Add file → Create new file → name it LICENSE
→ GitHub offers "Choose a license template"
```

أبقِ نص الرخصة دون تغيير عدا سطر حقوق النشر؛ فنص الرخصة المعدّل قد لا يُكتشف بعد — أو لا يكون صالحًا.

## جرّبه على GitHub (Try it on GitHub)

[LICENSE هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/blob/main/LICENSE)

## أخطاء شائعة (Common Mistakes)

- افتراض أن «عام» يعني حر الاستخدام. دون رخصة، ليس كذلك.
- اختيار رخصة لا تفهم شروطها، خاصة التزامات الحقوق المتروكة (Copyleft) في GPL.
- إضافة رخصة إلى كود لا تملكه، أو يضم عمل آخرين بشروط مختلفة.

## تمرين (Exercise)

1. اقرأ ملخصات MIT وApache-2.0 وGPL-3.0 ودوّن فرقًا واحدًا بين كل زوج.
2. أضف الرخصة المناسبة لمشروعك وتأكد أن GitHub يكتشفها.

## المصادر الرسمية (Official References)

- [Licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
- [Choose an open source license](https://choosealicense.com/)

---

[⬅ السابق: Wiki](38-wiki.md) · [الفهرس](README.md) · [التالي: CONTRIBUTING.md ➡](40-contributing-file.md)
