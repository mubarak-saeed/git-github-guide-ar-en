# الدرس 57: SSH Keys

[English version](../../en/github/57-ssh-keys.md)

## ما هو؟

زوج مفاتيح SSH (SSH key pair) يتيح لك المصادقة إلى GitHub عبر SSH دون كلمة مرور أو رمز: تحتفظ بالمفتاح الخاص (Private key) على جهازك وتضيف المفتاح العام (Public key) إلى حساب GitHub عندك.

## لماذا تحتاجه؟

- لا كتابة لكلمة مرور عند `git clone` و`fetch` و`push` عبر SSH.
- يمكن أن يكون لكل جهاز مفتاحه الخاص، الذي تستطيع إلغاءه منفردًا إن فُقد جهاز.
- المفتاح الخاص لا يغادر جهازك أبدًا.

## مثال عملي خطوة خطوة (Practical Example)

1. ولّد زوج مفاتيح بالأمر أدناه، مستخدمًا بريد GitHub عندك، واضبط عبارة مرور (Passphrase).
2. انسخ المفتاح **العام** (ملف `.pub`) وأضفه تحت **Settings → SSH and GPG keys → New SSH key**.
3. اختبر الاتصال، ثم اعمل Clone لـRepository باستخدام رابط SSH الخاص به.
4. ولـClone موجود، بدّل الـRemote من HTTPS إلى SSH باستخدام `git remote set-url`.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Generate an Ed25519 key pair
ssh-keygen -t ed25519 -C "you@example.com"

# Show the public key to copy into GitHub settings
cat ~/.ssh/id_ed25519.pub

# Test the connection
ssh -T git@github.com

# Clone this guide over SSH
git clone git@github.com:mubarak-saeed/git-github-guide-ar-en.git

# Or switch an existing clone's remote
git remote set-url origin git@github.com:OWNER/REPO.git
```

## جرّبه على GitHub (Try it on GitHub)

➡ [أضف مفتاح SSH جديدًا إلى حسابك](https://github.com/settings/ssh/new)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| مشاركة المفتاح الخاص أو عمل Commit له | المفتاح العام `.pub` فقط يذهب إلى GitHub. عامل المفتاح الخاص ككلمة مرور. |
| استخدام مفتاح واحد على كل جهاز | ولّد مفتاحًا منفصلًا لكل جهاز حتى تستطيع إلغاء المفقود فقط. |
| تخطي عبارة المرور | عبارة المرور تحمي المفتاح إن نُسخ قرصك؛ استخدم وكيل SSH (SSH agent) حتى تكتبها مرة واحدة في الجلسة. |

## تمرين (Exercise)

1. ولّد زوج مفاتيح Ed25519 مع عبارة مرور.
2. أضف المفتاح العام إلى GitHub ونفّذ `ssh -T git@github.com`.
3. اعمل Clone لـRepository هذا الدليل عبر SSH.

## المصادر الرسمية (Official References)

- [About SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/about-ssh)
- [Generating a new SSH key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent)
- [Adding a new SSH key to your GitHub account](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account)
- [Testing your SSH connection](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection)

---

[⬅ السابق: Fine-grained Tokens](56-fine-grained-tokens.md) · [الفهرس](README.md) · [التالي: Commit Signing ➡](58-commit-signing.md)
