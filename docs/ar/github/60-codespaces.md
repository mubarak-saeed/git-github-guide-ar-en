# الدرس 60: Codespaces

[English version](../../en/github/60-codespaces.md)

## ما هو؟

مساحة التطوير السحابية (Codespace) هي بيئة تطوير سحابية لـRepository: حاوية (Container) فيها كودك وأدواتك ومحررك (VS Code في المتصفح أو سطح المكتب)، تُبدأ خلال ثوانٍ من GitHub.

## لماذا تحتاجه؟

- لا إعداد محلي: خطوات Clone والتثبيت والإعداد تختفي للمساهمين الجدد.
- يحصل الجميع على البيئة نفسها، المعرفة من الـRepository (الدرس التالي).
- تستطيع البرمجة من أي جهاز فيه متصفح، بما فيه مراجعة Pull Request في محرر كامل.

## مثال عملي خطوة خطوة (Practical Example)

1. افتح Repository، واضغط **Code → Codespaces → Create codespace on main**.
2. انتظر بناء البيئة، ثم حرّر الملفات في محرر المتصفح واستخدم الطرفية المدمجة.
3. اعمل Commit وادفع من الـCodespace تمامًا كما تفعل محليًا.
4. عند الانتهاء، أوقف الـCodespace لإيقاف الفوترة مؤقتًا؛ واحذفه عندما لا تعود بحاجة إلى حالته.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Manage codespaces with the GitHub CLI
gh codespace create -R OWNER/REPO
gh codespace list
gh codespace ssh
gh codespace stop
gh codespace delete
```

استخدام Codespaces (ساعات نواة الحوسبة والتخزين) يُفوتر على الحساب أو المنظمة المالكة له، مع حصص مشمولة في خطط كثيرة — تحقق من استخدامك في الإعدادات.

## جرّبه على GitHub (Try it on GitHub)

➡ [اعرض الـCodespaces عندك، أو أنشئ واحدًا من زر Code في هذا الدليل](https://github.com/codespaces)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| ترك الـCodespaces تعمل | الـCodespaces العاملة تستهلك ساعات نواة. أوقفها عند الانتهاء؛ واحذف ما لن تعيد استخدامه. |
| معاملة Codespace كتخزين دائم | العمل غير المعمول له Commit يعيش هناك فقط. اعمل Commit وادفع، أو أبقِ الملفات المهمة في الـRepository. |
| وضع أسرار في الـRepository من أجل الـCodespace | استخدم أسرار Codespaces في الإعدادات بدل عمل Commit لبيانات اعتماد. |

## تمرين (Exercise)

1. أنشئ Codespace لـRepository صغير.
2. أجرِ تغييرًا بسيطًا في محرر المتصفح وادفعه.
3. أوقف الـCodespace وتحقق من استخدامك في الإعدادات.

## المصادر الرسمية (Official References)

- [GitHub Codespaces overview](https://docs.github.com/en/codespaces/overview)
- [Creating a codespace for a repository](https://docs.github.com/en/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository)
- [Codespaces quickstart](https://docs.github.com/en/codespaces/getting-started/quickstart)

---

[⬅ السابق: Two-factor Authentication](59-two-factor-authentication.md) · [الفهرس](README.md) · [التالي: Dev Containers ➡](61-dev-containers.md)
