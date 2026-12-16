# الدرس 30: Secrets & Variables

[English version](../../en/github/30-secrets-and-variables.md)

## ما هو؟

الـSecrets والمتغيرات (Variables) تحفظ الإعدادات (Configuration) خارج الكود. الـ**Secret** حسّاس (مفتاح API أو كلمة مرور): يُشفَّر، ويُحجب (Masked) في السجلات، ولا يُعرض أبدًا بعد الحفظ. أما الـ**Variable** فهو إعداد عادي (منطقة Region أو مفتاح ميزة Feature Flag) تستطيع قراءته لاحقًا. وكلاهما يمكن أن يعيش على مستوى المنظمة (Organization) أو الـRepository أو الـEnvironment.

## لماذا تحتاجه؟

- بيانات الاعتماد (Credentials) لا تدخل سجل Git أبدًا، حيث كانت ستُنسخ إلى الأبد.
- تُدوّر (Rotate) مفتاحًا في مكان واحد بدل تحرير ملفات كثيرة.
- تحصل الـEnvironments المختلفة على قيم مختلفة عبر الـWorkflow نفسه.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: أضف Secret

اذهب إلى **Settings → Secrets and variables → Actions → New repository secret**.

### الخطوة 2: أضف Variable

استخدم تبويب **Variables** في الصفحة نفسها للقيم غير الحساسة.

### الخطوة 3: استخدمهما في Workflow

اقرأ الـSecrets من سياق (Context) `secrets` والمتغيرات من سياق `vars`، عادةً عبر `env:`.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```text
Repository → Settings → Secrets and variables → Actions
```

```yaml
steps:
  - name: Deploy
    env:
      API_KEY: ${{ secrets.API_KEY }}
      REGION: ${{ vars.REGION }}
    run: ./deploy.sh
```

الـSecret التلقائي `GITHUB_TOKEN` يُنشأ لكل تشغيل؛ حدّد نطاقه بمفتاح `permissions:`.

## جرّبه على GitHub (Try it on GitHub)

[إعدادات الـSecrets في هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/secrets/actions)

## أخطاء شائعة (Common Mistakes)

- طباعة Secret بأمر `echo` للتصحيح (Debug) — الحجب يساعد، لكن القيم المحوّلة قد تتسرب رغم ذلك.
- حفظ قيمة غير حساسة كـSecret، مما يجعل فحصها لاحقًا مستحيلًا.
- عمل Commit لملف `.env` فيه مفاتيح حقيقية. إن دخل مفتاح في Commit يومًا ما، دوّره؛ حذف الملف لا يكفي.
- توقّع أن يقرأ Dependabot أو Codespaces أسرار Actions — لكل منهما مخزن أسرار خاص.

## تمرين (Exercise)

1. أضف Secret واحدًا وVariable واحدًا، ثم استخدمهما في خطوة Workflow.
2. تحقق من سجل التشغيل وتأكد أن قيمة الـSecret محجوبة.

## المصادر الرسمية (Official References)

- [Using secrets in GitHub Actions](https://docs.github.com/en/actions/security-guides/using-secrets-in-github-actions)
- [Variables](https://docs.github.com/en/actions/learn-github-actions/variables)

---

[⬅ السابق: Deployment Protection](29-deployment-protection.md) · [الفهرس](README.md) · [التالي: Dependabot ➡](31-dependabot.md)
