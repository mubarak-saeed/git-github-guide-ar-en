# الدرس 57: Git Hooks

[English version](../../en/git/57-git-hooks.md)

## ما هو؟

الـHook هو Script يشغّله Git تلقائيًا في لحظة معينة: قبل إنشاء Commit، أو بعد Commit، أو قبل Push، وهكذا. وإذا خرج Hook من نوع «قبل» (Before) بحالة غير صفرية، يلغي Git العملية.

Hooks جانب العميل (Client-Side) تعيش في `.git/hooks/` في نسختك Clone. ذلك المجلد **لا** يُعمل له Commit ولا Clone، فالـHooks لكل جهاز ما لم تشاركها عمدًا (انظر `core.hooksPath` أدناه). يأتي Git بأمثلة غير مفعّلة هناك، بأسماء مثل `pre-commit.sample`.

```mermaid
flowchart TD
    A["git commit"] --> B["pre-commit hook"]
    B -->|"exit 0"| C["يُفتح المحرّر / تُؤخذ الرسالة"]
    B -->|"exit غير صفري"| X["يُلغى الـCommit"]
    C --> D["commit-msg hook"]
    D -->|"exit 0"| E["يُنشأ الـCommit"]
    D -->|"exit غير صفري"| X
    E --> F["post-commit hook"]
```

## لماذا تحتاجه؟

- **اصطياد الأخطاء مبكرًا:** منع Commit ما زال يحتوي سرًا مؤقتًا (Placeholder Secret) أو كود تصحيح (Debug) متبقيًا أو تنسيقًا فاشلًا.
- **فرض الاتفاقات (Conventions):** اشتراط رسائل Conventional Commits (الدرس 7) في كل Commit، لا في مراجعة الكود (Code Review) فقط.
- **أتمتة الفحوص:** تشغيل Lint أو اختبارات سريعة قبل Push، فتصبح فشلات CI أندر.

الـHooks شبكة أمان لك ولفريقك، لا حدّ أمني (Security Boundary): أي شخص يستطيع تجاوز Hook جانب العميل، فالفرض الحقيقي مكانه الخادم (Server) أو CI.

## مثال عملي خطوة خطوة (Practical Example)

### Hook باسم `pre-commit` يمنع الأسرار المؤقتة

1. أنشئ الملف `.git/hooks/pre-commit`:

   ```sh
   #!/bin/sh
   if git diff --cached | grep -q 'SECRET-PLACEHOLDER'; then
     echo "pre-commit: remove the placeholder secret before committing" >&2
     exit 1
   fi
   exit 0
   ```

2. اجعله قابلًا للتنفيذ (مطلوب على Linux وmacOS):

   ```bash
   chmod +x .git/hooks/pre-commit
   ```

3. حاول عمل Commit لملف يحتوي `SECRET-PLACEHOLDER`. سيشغّل Git الـHook ويطبع الرسالة ويلغي الـCommit. أزل المؤقت، واعمل Stage مجددًا، وسيمر الـCommit.

### Hook باسم `commit-msg` يفرض صيغة الرسالة

أنشئ `.git/hooks/commit-msg` واجعله قابلًا للتنفيذ وأعطه هذا المحتوى:

```sh
#!/bin/sh
grep -Eq '^(feat|fix|docs|chore)(\(.+\))?: .+' "$1" || {
  echo "commit-msg: use Conventional Commits, e.g. feat: add login" >&2
  exit 1
}
```

يتلقى الـHook مسار ملف يحتوي الرسالة المقترحة بوصفه `$1`. الآن يُرفض `git commit -m "updated notes"`، بينما ينجح `git commit -m "docs: update notes"`.

### مشاركة الـHooks مع الفريق

لأن `.git/hooks` لا يُعمل له Clone، ضع الـHooks المشتركة في مجلد يُعمل له Commit ووجّه Git إليه:

```bash
mkdir .githooks
# move pre-commit and commit-msg into .githooks/, commit them
git config core.hooksPath .githooks
```

كل زميل يشغّل أمر الإعداد الواحد ذاك بعد Clone. أطر (Frameworks) مثل Husky (Node.js) أو pre-commit (Python) تؤتمت هذا الإعداد، لكنها مبنية على الآلية نفسها.

## Hooks شائعة (Common Hooks)

| الـHook | متى يعمل | هل يستطيع الإلغاء؟ | الاستخدام النموذجي |
|---|---|---|---|
| `pre-commit` | قبل إنشاء الـCommit | نعم | Lint، فحص التنسيق، مسح الأسرار |
| `prepare-commit-msg` | قبل فتح المحرّر | نعم | تعبئة الرسالة مسبقًا |
| `commit-msg` | بعد كتابة الرسالة | نعم | فرض صيغة الرسالة |
| `post-commit` | بعد وجود الـCommit | لا | إشعارات، مسك دفاتر |
| `pre-push` | قبل Push | نعم | تشغيل الاختبارات، منع Push إلى `main` |
| `post-merge` | بعد اكتمال Merge | لا | إعادة تثبيت الاعتماديات (Dependencies) |
| `pre-rebase` | قبل بدء Rebase | نعم | حماية Branches المنشورة |

Hooks جانب الخادم (`pre-receive` و`update` و`post-receive`) تعمل على خادم الاستضافة؛ وعلى GitHub تستخدم قواعد حماية Branches (Branch Protection Rules) وActions بدل تثبيتها بنفسك.

## أوامر جاهزة (Commands)

```bash
# See the sample hooks Git provides
ls .git/hooks

# Activate a hook: create it without the .sample suffix, then
chmod +x .git/hooks/pre-commit

# Use a shared, committed hooks folder instead
git config core.hooksPath .githooks

# Bypass hooks for one commit (use sparingly, and know why)
git commit --no-verify -m "docs: urgent fix"

# Bypass the pre-push hook for one push
git push --no-verify
```

## أخطاء شائعة (Common Mistakes)

- **نسيان بت التنفيذ (Executable Bit):** Hook بلا `chmod +x` يُتجاهل بصمت على Linux وmacOS. إذا كان Hook «لا يعمل أبدًا»، تحقق من هذا أولًا.
- **ترك لاحقة `.sample`:** `pre-commit.sample` توثيق، لا Hook مفعّل. الاسم المفعّل هو `pre-commit` بالضبط.
- **افتراض أن الـHooks يُعمل لها Clone:** لا يحدث. زميل لم يضبط `core.hooksPath` قط ليس لديه Hooks أصلًا.
- **جعل `pre-commit` بطيئًا:** Hook يشغّل مجموعة الاختبارات كاملة يدرّب الجميع على استخدام `--no-verify`. أبقِه سريعًا؛ وضع الفحوص الثقيلة في `pre-push` أو CI.
- **معاملة الـHooks كأمن:** `--no-verify` يتجاوزها، وهي لا تعمل على الخادم أبدًا. مسح الأسرار في الـHooks تذكير، لا ضمان.
- **نهايات أسطر Windows في Hook Scripts:** Hook محفوظ بـCRLF قد يفشل بخطأ مفسّر (Interpreter) غريب. أبقِ الـHooks بـLF (الدرس 56) وابدأها بـ`#!/bin/sh`.

## تمرين (Exercise)

1. في مشروع تجريبي، أنشئ Hook `pre-commit` للسر المؤقت أعلاه، واجعله قابلًا للتنفيذ، وأثبت أنه يمنع Commit سيئًا ويسمح بنظيف.
2. أضف Hook `commit-msg` واختبره برسالة غير صالحة وأخرى صالحة.
3. انقل الـHookين إلى مجلد `.githooks/` يُعمل له Commit، واضبط `core.hooksPath`، وتأكد أنهما ما زالا يعملان.
4. اعمل Commit واحدًا بـ`--no-verify` لترى التجاوز، ثم قرّر متى (إن كان أصلًا) ينبغي أن يسمح به فريقك.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: githooks](https://git-scm.com/docs/githooks)
- [Git documentation: git-config (`core.hooksPath`)](https://git-scm.com/docs/git-config)

---

[السابق: Line Endings: LF and CRLF](56-line-endings.md) · [فهرس مسار Git](README.md) · [التالي: Commit Message Templates](58-commit-message-templates.md)
