# الدرس 72: Models & MCP

[English version](../../en/github/72-models-and-mcp.md)

## ما هو؟

**GitHub Models** كان كتالوجًا وملعب تجربة (Playground) لتجربة نماذج الذكاء الاصطناعي (AI Models) عبر GitHub؛ وقد أوقفه GitHub في 30 يوليو 2026، لذا لم يعد ملعب التجربة ولا Inference API متاحين — استخدم Copilot للوصول إلى النماذج داخل GitHub، أو مزوّدًا خارجيًا مثل Azure AI Foundry لبناء ميزات الذكاء الاصطناعي الخاصة بك. **MCP (Model Context Protocol)** مختلف وحالي: معيار مفتوح يتيح لأدوات الذكاء الاصطناعي مثل Copilot الاتصال بـ**MCP Servers** خارجية تعرض أدوات وبيانات. فمثلًا GitHub MCP Server يتيح لمساعد ذكاء اصطناعي قراءة Issues وPull Requests أو إنشاء Branches عبر استدعاءات أدوات منظمة (Tool Calls).

## لماذا تحتاجه؟

- فهم لماذا لم تعد الشروحات القديمة التي تذكر GitHub Models تعمل.
- منح مساعد ذكاء اصطناعي وصولًا مضبوطًا إلى GitHub أو أنظمتك عبر MCP.
- إعادة استخدام MCP Server واحد عبر المحررات وعملاء الذكاء الاصطناعي بدل كود ربط مخصص.

## مثال عملي خطوة خطوة (Practical Example)

1. تحقق من صفحة وثائق GitHub Models وتأكد من إشعار الإيقاف قبل اتباع أي شرح قديم.
2. اختر عميلًا يدعم MCP تستخدمه أصلًا، مثل VS Code مع Copilot.
3. أضف GitHub MCP Server باستخدام إعدادات MCP في العميل، مع المصادقة بأقل Token صلاحية أو تسجيل الدخول الذي يطلبه.
4. اسأل المساعد سؤال قراءة فقط أولًا، مثل سرد Issues المفتوحة في هذا Repository، وراجع استدعاء الأداة الذي يقترحه.
5. عندها فقط اسمح بأدوات الكتابة، وأبقِ موافقة بشرية على الإجراءات التي تغيّر الكود أو الإعدادات.

## أوامر / خطوات الواجهة (Commands / UI Steps)

تُعدّ MCP Servers في عميلك (الملف والمفاتيح الدقيقة تعتمد على العميل). إدخال نموذجي يسمّي الخادم وكيفية الوصول إليه:

```json
{
  "servers": {
    "github": { "type": "http", "url": "https://api.githubcopilot.com/mcp/" }
  }
}
```

تعامل مع أي Token في إعدادات MCP كسر: ضيّق نطاقه ولا تضعه في Commit أبدًا.

## جرّبه على GitHub (Try it on GitHub)

اقرأ إشعار الإيقاف في [docs.github.com/en/github-models](https://docs.github.com/en/github-models)، ثم استكشف [GitHub MCP Server Repository الرسمي](https://github.com/github/github-mcp-server) وجرّب استعلام قراءة فقط عن [هذا Repository](https://github.com/mubarak-saeed/git-github-guide-ar-en).

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| البناء على GitHub Models اليوم | لقد أُوقف. خطط للعمل الجديد على Copilot أو مزوّد نماذج خارجي بدلًا من ذلك. |
| منح MCP Server وصول كتابة واسعًا | استدعاءات الأدوات تعمل ببيانات اعتمادك. ابدأ بقراءة فقط ووافق على الكتابات حالة بحالة. |
| الثقة بالمحتوى الذي يقرأه النموذج | قد تحتوي Issues وصفحات الويب على تعليمات موجّهة إلى الذكاء الاصطناعي (Prompt Injection). راجع الإجراءات المقترحة، خاصة أوامر الطرفية (Shell Commands) وعمليات الدمج (Merges). |

## تمرين (Exercise)

عدّ GitHub MCP Server في محررك، واطلب منه تلخيص Issues المفتوحة في هذا Repository، واكتب أي أداة استدعى وما الصلاحية التي احتاجها.

## المصادر الرسمية (Official References)

- [GitHub Docs: GitHub Models (retirement notice)](https://docs.github.com/en/github-models)
- [GitHub Docs: Model Context Protocol (MCP)](https://docs.github.com/en/copilot/concepts/customizations/mcp)
- [GitHub Docs: Configure MCP servers for your repository](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)

---

[⬅ السابق: OAuth Apps](71-oauth-apps.md) · [الفهرس](README.md) · [التالي: Organizations ➡](73-organizations.md)
