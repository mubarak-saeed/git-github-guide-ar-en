# الدرس 63: Credential Helpers

[English version](../../en/git/63-credential-helpers.md)

## ما هو؟

عندما تعمل Clone أو Push عبر **HTTPS**، يحتاج Git اسم مستخدم وبيان اعتماد (Credential) — لGitHub، ذلك البيان هو Personal Access Token، لا كلمة مرور حسابك. مساعد الاعتماد (Credential Helper) برنامج يناديه Git لتخزين تلك البيانات واسترجاعها، فتكتب الـToken مرة واحدة بدل كل Push.

يتحدث Git مع المساعد بثلاثة أفعال:

```mermaid
flowchart TD
    A["يحتاج Git بيانات اعتماد<br/>لـhttps://github.com"] --> B["helper: get"]
    B -->|"وُجدت"| C["استخدامها"]
    B -->|"لم توجد"| D["مطالبتك"]
    D --> E{"نجح تسجيل الدخول؟"}
    E -->|"نعم"| F["helper: store"]
    E -->|"لا"| G["helper: erase"]
```

مع Remotes SSH (الدرس 62) لا تحتاج مساعدي اعتماد أصلًا؛ هم موجودون لسير عمل HTTPS.

## لماذا تحتاجه؟

- **كتابة الـToken مرة واحدة:** لا لصق متكرر لـPersonal Access Token طويل.
- **تخزين أكثر أمانًا:** المساعدون الجيدون يحفظون بيانات الاعتماد في سلسلة مفاتيح نظام تشغيلك (Keychain) بدل ملف عادي.
- **تحكم لكل مضيف (Host):** بيانات اعتماد مختلفة لGitHub وخادم شركة وهكذا.

## اختيار مساعد (Choosing a Helper)

| المساعد | المنصة | التخزين |
|---|---|---|
| `manager` (Git Credential Manager) | Windows وmacOS وLinux | مخزن اعتماد نظام التشغيل؛ يعالج تسجيل دخول GitHub في المتصفح |
| `osxkeychain` | macOS | macOS Keychain |
| `libsecret` | Linux (GNOME) | GNOME Keyring |
| `cache` | Linux/macOS | الذاكرة فقط، لوقت محدود |
| `store` | أي | **ملف نص عادي** (`~/.git-credentials`) — تجنّبه |

Git Credential Manager (`manager`) هو الافتراضي الموصى به حيث يتوفر؛ يأتي مع Git for Windows وقابل للتثبيت على macOS وLinux.

## مثال عملي خطوة خطوة (Practical Example)

1. اضبط مساعدًا. اختر سطر نظامك:

   ```bash
   # Git Credential Manager (recommended, cross-platform)
   git config --global credential.helper manager

   # macOS Keychain
   git config --global credential.helper osxkeychain

   # Linux: memory cache for one hour
   git config --global credential.helper "cache --timeout=3600"
   ```

2. استخدم Remote HTTPS كالمعتاد:

   ```bash
   git clone https://github.com/owner/repository.git
   ```

   أول مرة، يطالبك Git باسم المستخدم والـToken (أو يفتح Git Credential Manager تسجيل الدخول في المتصفح). عند النجاح ينادي فعل `store` في المساعد؛ وPushes اللاحقة تنادي `get` وتبقى صامتة.

3. تحقق مما هو مضبوط:

   ```bash
   git config --get credential.helper
   ```

4. لنسيان بيان اعتماد مخزّن — مثلًا بعد إلغاء Token — اطلب من Git رفضه، ما ينادي فعل `erase` في المساعد:

   ```bash
   printf 'protocol=https\nhost=github.com\n' | git credential reject
   ```

   عملية HTTPS التالية تطالب مجددًا، وتستطيع إدخال الـToken الجديد.

### مساعدون لكل مضيف (Per-Host Helpers)

تستطيع حصر مساعد في مضيف واحد، وهو مفيد عندما تحتاج خوادم مختلفة معالجة مختلفة:

```bash
git config --global credential.https://github.com.helper manager
```

ضبط `credential.helper` على قيمة فارغة يصفّر قائمة المساعدين، وهو مهم عندما تعرّف إعدادات على مستوى النظام واحدًا تريد استبداله لا الإضافة إليه:

```bash
git config --global credential.helper ""
git config --global --add credential.helper manager
```

## أوامر جاهزة (Commands)

```bash
# Configure a helper
git config --global credential.helper manager
git config --global credential.helper osxkeychain
git config --global credential.helper "cache --timeout=3600"

# Scope a helper to one host
git config --global credential.https://github.com.helper manager

# Inspect the current setting
git config --get credential.helper

# Forget stored credentials for a host
printf 'protocol=https\nhost=github.com\n' | git credential reject

# See what Git would use, without changing anything
printf 'protocol=https\nhost=github.com\n' | git credential fill
```

لاحظ أن `git credential fill` يطبع بيان الاعتماد الذي وجده، الـToken ضمنًا — لا تشغّله على شاشة مشتركة ولا تلصق ناتجه في أي مكان.

## أخطاء شائعة (Common Mistakes)

- **استخدام مساعد `store`:** يكتب بيانات الاعتماد بنص عادي في `~/.git-credentials`. أي شخص أو برنامج يقرأ ذلك الملف يملك Token الخاص بك. فضّل `manager` أو `osxkeychain` أو `libsecret` أو `cache`.
- **تضمين الـToken في رابط الـRemote:** `https://user:TOKEN@github.com/...` يترك السر في `.git/config` وفي تاريخ الـShell. دع مساعدًا يخزّنه بدلًا من ذلك.
- **كتابة كلمة مرور GitHub:** يشترط GitHub Personal Access Token (أو تسجيل دخول متصفح عبر Git Credential Manager) لعمليات Git عبر HTTPS؛ كلمة مرور الحساب تُرفض.
- **لوم المساعد على Token منتهٍ:** عندما تبدأ Pushes فجأة بالفشل بأخطاء مصادقة، فالـToken على الأرجح انتهى أو أُلغي. ارفض بيان الاعتماد المخزّن وأدخل Token جديدًا.
- **تكديس مساعدين دون قصد:** قيم `credential.helper` المتعددة تتراكم؛ يسأل Git كل واحد بدوره. استخدم قيمة فارغة أولًا عندما تقصد الاستبدال لا الإضافة.
- **مشاركة ناتج `git credential fill`:** يحتوي السر الفعلي. عامله كالـToken نفسه.

## تمرين (Exercise)

1. تحقق هل لديك مساعد أصلًا: `git config --get credential.helper`.
2. اضبط المساعد الموصى به لنظام تشغيلك.
3. اعمل Clone أو Fetch لأحد Repositories الخاصة بك عبر HTTPS، وأدخل Token عند المطالبة، ثم شغّل `git fetch` مجددًا وتأكد أنك لا تُطالب مرة ثانية.
4. انسَ بيان الاعتماد المخزّن بـ`git credential reject` لـ`github.com`، واعمل Fetch مجددًا، ولاحظ عودة المطالبة.
5. قرّر لجهازك الرئيسي: مفاتيح SSH (الدرس 62) أم HTTPS بمساعد — ودوّن لماذا.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: gitcredentials](https://git-scm.com/docs/gitcredentials)
- [Git documentation: git-credential](https://git-scm.com/docs/git-credential)
- [Git documentation: git-credential-cache](https://git-scm.com/docs/git-credential-cache)
- [Git documentation: git-credential-store](https://git-scm.com/docs/git-credential-store)
- [GitHub Docs: Caching your GitHub credentials in Git](https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git)

---

[السابق: SSH Keys](62-ssh-keys.md) · [فهرس مسار Git](README.md) · [التالي في الخطة: فهرس مسار Git — الدرس 64 قادم](README.md)
