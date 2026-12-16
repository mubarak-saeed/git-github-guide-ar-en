# الدرس 53: SBOM

[English version](../../en/github/53-sbom.md)

## ما هو؟

قائمة مواد البرمجيات (SBOM — software bill of materials) هي جرد قابل للقراءة آليًا لاعتماديات مشروعك ونسخها. يصدّرها GitHub بصيغة SPDX JSON من رسم الاعتماديات.

## لماذا تحتاجه؟

- العملاء والمدققون يطلبون SBOM بشكل متزايد لتقييم مخاطر سلسلة الإمداد (Supply chain).
- تمنحك لقطة يمكنك مقارنتها (Diff) بين الإصدارات لترى ما تغيّر.
- تستطيع أدوات الأمان استيعابها لمطابقة المكونات مع قواعد بيانات الثغرات.

## مثال عملي خطوة خطوة (Practical Example)

1. افتح **Insights → Dependency graph** في الـRepository عندك.
2. اضغط **Export SBOM** لتنزيل ملف SPDX JSON.
3. أو اجلبها عبر API باستخدام GitHub CLI (أدناه) واحفظها مع ملفات الإصدار (Release artifacts).
4. أعد توليدها لكل إصدار؛ فالـSBOM تصف لقطة واحدة، لا مشروعك إلى الأبد.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Export the SBOM as SPDX JSON using the GitHub CLI
gh api repos/OWNER/REPO/dependency-graph/sbom > sbom.spdx.json

# Quick sanity check: count listed packages
python3 -c "import json; d=json.load(open('sbom.spdx.json')); print(len(d['sbom']['packages']))"
```

## جرّبه على GitHub (Try it on GitHub)

➡ [افتح رسم اعتماديات Repository هذا الدليل للعثور على Export SBOM](https://github.com/mubarak-saeed/git-github-guide-ar-en/network/dependencies)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| معاملة الـSBOM كتقرير ثغرات | هي تدرج المكونات؛ مطابقتها مع الثغرات خطوة منفصلة (Dependabot أو ماسح). |
| التصدير مرة وإعادة الاستخدام لكل إصدار | الاعتماديات تتغير؛ صدّر SBOM جديدة لكل إصدار. |
| توقّع مكونات لا يستطيع الرسم رؤيتها | الكود المضمّن (Vendored code) أو الأنظمة البيئية غير المدعومة لن تظهر؛ اعرف حدود الرسم (الدرس السابق). |

## تمرين (Exercise)

1. صدّر SBOM لـRepository تشرف عليه.
2. افتح الـJSON واعثر على Dependency مباشرة واحدة وأخرى غير مباشرة.
3. أرفق الـSBOM بإصدار مسودة (Draft release) كمرفق (Asset).

## المصادر الرسمية (Official References)

- [Exporting a software bill of materials for your repository](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/exporting-a-software-bill-of-materials-for-your-repository)
- [About the dependency graph](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/about-the-dependency-graph)

---

[⬅ السابق: Dependency Graph](52-dependency-graph.md) · [الفهرس](README.md) · [التالي: Private Vulnerability Reporting ➡](54-private-vulnerability-reporting.md)
