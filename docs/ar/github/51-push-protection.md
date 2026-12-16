# الدرس 51: Push Protection

[English version](../../en/github/51-push-protection.md)

## ما هو؟

حماية الدفع (Push protection) هي فحص الأسرار مطبقًا وقت الدفع (Push): عندما يحتوي دفع على سر مكتشف، يحظره GitHub ويخبرك بمكان السر، قبل أن يدخل الـRepository.

## لماذا تحتاجه؟

- منع التسريب أرخص بكثير من تبديل بيانات الاعتماد وإعادة كتابة التاريخ.
- رسالة الحظر تشير إلى الملف والسطر بالضبط لإصلاحهما.
- وهي تحمي كل مساهم، بمن فيهم المساهمون لأول مرة.

## مثال عملي خطوة خطوة (Practical Example)

1. فعّلها تحت **Settings → Code security → Push protection** (لـRepositories العامة هي متاحة افتراضيًا للأسرار المدعومة).
2. جرّب دفع Commit يحتوي سرًا تجريبيًا وهميًا في Repository مؤقت واقرأ رسالة الحظر.
3. أزل السر من الـCommit — عدّله (Amend) أو أعد أساسه (Rebase) حتى لا يكون في أي Commit يُدفع — وادفع مجددًا.
4. لا تتجاوز الحظر، مع سبب مكتوب، إلا عندما تتأكد أن القيمة ليست سرًا حقيقيًا، إن كانت إعداداتك تسمح بالتجاوز.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Fix the file, then fold the fix into the offending commit
git add path/to/file
git commit --amend --no-edit
git push
```

إذا كان السر في Commit أقدم، استخدم إعادة الأساس التفاعلية (Interactive rebase) لتحرير ذلك الـCommit، أو أعد الضبط (Reset) وأعد عمل Commit نظيف. لا تدفع قسرًا (Force-push) أبدًا فوق تاريخ مشترك دون تنسيق مع فريقك.

## جرّبه على GitHub (Try it on GitHub)

➡ [افتح منطقة إعدادات أمان الكود في Repository هذا الدليل عبر تبويب Security](https://github.com/mubarak-saeed/git-github-guide-ar-en/security)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| تجاوز الحظر لسر حقيقي | يصبح السر تاريخًا عامًا. أزله وبدّله إن كان قد غادر جهازك أصلًا. |
| إصلاح أحدث Commit فقط | حماية الدفع تفحص كل Commit في الدفع؛ نظّف كل واحد يحتوي السر. |
| إطفاء حماية الدفع بعد إيجابي كاذب واحد | استخدم مسار التجاوز مع ذكر السبب لتلك الحالة بدل تعطيل الحماية عن الجميع. |

## تمرين (Exercise)

1. تأكد أن حماية الدفع مفعّلة في Repository تملكه.
2. في Repository اختباري، ادفع سرًا وهميًا واضحًا ولاحظ الحظر.
3. أزله بالتعديل (Amend) وادفع بنجاح.

## المصادر الرسمية (Official References)

- [About push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection)
- [Enabling push protection for your repository](https://docs.github.com/en/code-security/secret-scanning/enabling-secret-scanning-features/enabling-push-protection-for-your-repository)
- [Working with push protection from the command line](https://docs.github.com/en/code-security/secret-scanning/using-advanced-secret-scanning-and-push-protection-features/working-with-push-protection-from-the-command-line)

---

[⬅ السابق: Secret Scanning](50-secret-scanning.md) · [الفهرس](README.md) · [التالي: Dependency Graph ➡](52-dependency-graph.md)
