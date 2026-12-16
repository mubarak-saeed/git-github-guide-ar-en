# الدرس 27: Self-hosted Runners

[English version](../../en/github/27-self-hosted-runners.md)

## ما هو؟

الـSelf-hosted Runner هو جهاز تملكه أنت — خادم (Server) أو جهاز افتراضي (VM) أو حاسوبك الشخصي — تسجّله في GitHub لتنفيذ Jobs الـWorkflows. فبدل `runs-on: ubuntu-latest`، يستهدف الـJob جهازك باستخدام وسم (Label) `self-hosted` إضافة إلى أي وسوم مخصصة تضيفها.

## لماذا تحتاجه؟

- تحتاج عتادًا (Hardware) لا يوفره GitHub، مثل GPU أو معمارية (Architecture) معينة.
- يجب أن تصل الـJobs إلى شبكة خاصة أو قاعدة بيانات أو خدمة داخلية.
- تريد تحكمًا كاملًا في الأدوات والبيئة المثبتة.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: افتح إعدادات الـRunner

في الـRepository، اذهب إلى **Settings → Actions → Runners → New self-hosted runner**.

### الخطوة 2: ثبّت وسجّل

شغّل أوامر التنزيل وأمر `./config.sh` التي يعرضها GitHub؛ فهي تحتوي رمز تسجيل (Registration Token) قصير العمر.

### الخطوة 3: شغّل الـRunner

شغّل `./run.sh` لاختبار سريع، أو ثبّته كخدمة (Service) للاستخدام الدائم.

### الخطوة 4: استهدفه في Workflow

عيّن `runs-on: [self-hosted, linux]` (عدّل الوسوم حسب جهازك).

## أوامر / خطوات الواجهة (Commands / UI Steps)

```text
Repository → Settings → Actions → Runners → New self-hosted runner
```

```yaml
jobs:
  build:
    runs-on: [self-hosted, linux, x64]
    steps:
      - uses: actions/checkout@v4
      - run: ./build.sh
```

حافظ على تحديث الـRunner، وفضّل الـRunners المؤقتة (Ephemeral، لJob واحد) من أجل العزل (Isolation).

## جرّبه على GitHub (Try it on GitHub)

[إعدادات الـRunners في هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/actions/runners)

## أخطاء شائعة (Common Mistakes)

- استخدام Self-hosted Runner في Repository عام مع Pull Requests قادمة من Forks — كود غير موثوق سيعمل على جهازك. GitHub ينصح بشدة ضد ذلك.
- ترك الـRunner يعمل بحساب مدير (Administrator/Root).
- نسيان أن الجهاز يجب أن يبقى متصلًا؛ الـJobs تنتظر في الطابور بصمت عندما يكون مطفأً.

## تمرين (Exercise)

1. سجّل Runner على جهاز احتياطي أو VM وشغّل عليه Job تجريبيًا بسيطًا (Hello World).
2. أضف وسمًا مخصصًا واستهدفه من Workflow.

## المصادر الرسمية (Official References)

- [About self-hosted runners](https://docs.github.com/en/actions/hosting-your-own-runners/managing-self-hosted-runners/about-self-hosted-runners)
- [Adding self-hosted runners](https://docs.github.com/en/actions/hosting-your-own-runners/managing-self-hosted-runners/adding-self-hosted-runners)

---

[⬅ السابق: Actions Cache & Artifacts](26-actions-cache-and-artifacts.md) · [الفهرس](README.md) · [التالي: Environments ➡](28-environments.md)
