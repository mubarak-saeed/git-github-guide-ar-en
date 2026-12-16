# الدرس 52: Dependency Graph

[English version](../../en/github/52-dependency-graph.md)

## ما هو؟

رسم الاعتماديات (Dependency graph) يدرج الحزم (Packages) التي يعتمد عليها مشروعك، محلّلة من ملفات بيان وقفل (Manifest and lock files) مدعومة (مثل `package.json` أو `composer.json` أو `requirements.txt`)، بما فيها الاعتماديات غير المباشرة (Transitive dependencies).

## لماذا تحتاجه؟

- هو ما يشغّل تنبيهات Dependabot: يستطيع GitHub تحذيرك عندما تكون في Dependency ثغرة معروفة.
- يعرض المعتمِدين (Dependents) — المشاريع التي تعتمد على مشروعك — للـRepositories العامة.
- وهو مصدر البيانات لتصدير SBOM (الدرس التالي).

## مثال عملي خطوة خطوة (Practical Example)

1. افتح Repository فيه Manifest مدعوم واذهب إلى **Insights → Dependency graph** (أو **Dependency graph** تحت منطقة الشبكة في الـRepository).
2. تصفح **Dependencies** لترى الحزم المباشرة وغير المباشرة، و**Dependents** إن كان الـRepository عامًا.
3. إذا كان الرسم فارغًا، تحقق أن ملف Manifest/Lock مدعومًا قد عُمل له Commit، وفعّل رسم الاعتماديات تحت **Settings → Code security** للـRepositories الخاصة.
4. راجع أي تنبيهات Dependabot يتيحها الرسم تحت **Security**.

## أوامر / خطوات الواجهة (Commands / UI Steps)

1. الـRepository ← **Insights → Dependency graph** ← **Dependencies** / **Dependents**.
2. إعدادات الـRepository **Settings → Code security** ← **Dependency graph** لتفعيله حيث يلزم.
3. **Security → Dependabot** للتصرف بناءً على تنبيهات الثغرات لتلك الاعتماديات.

## جرّبه على GitHub (Try it on GitHub)

➡ [افتح رسم اعتماديات Repository هذا الدليل](https://github.com/mubarak-saeed/git-github-guide-ar-en/network/dependencies)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| عمل Commit لـManifest دون ملف القفل (Lock file) | دون ملف قفل، قد تكون النسخ المحسومة بالضبط غير معروفة؛ اعمل Commit للاثنين حيث يتوقع نظامك البيئي ذلك. |
| افتراض أن الرسم الفارغ يعني لا اعتماديات | قد يعني أن النظام البيئي أو الملف غير مدعوم، أو أن الرسم معطّل. |
| تجاهل الاعتماديات غير المباشرة | معظم الثغرات تختبئ في حزم لم تخترها مباشرة؛ الرسم يجعلها مرئية. |

## تمرين (Exercise)

1. افتح رسم اعتماديات مشروع تشرف عليه.
2. حدّد Dependency غير مباشرة واحدة لم تكن تعرف عنها.
3. تحقق من تنبيهات Dependabot المرتبطة بتلك الاعتماديات.

## المصادر الرسمية (Official References)

- [About the dependency graph](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/about-the-dependency-graph)
- [Exploring the dependencies of a repository](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/exploring-the-dependencies-of-a-repository)
- [Configuring the dependency graph](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/configuring-the-dependency-graph)

---

[⬅ السابق: Push Protection](51-push-protection.md) · [الفهرس](README.md) · [التالي: SBOM ➡](53-sbom.md)
