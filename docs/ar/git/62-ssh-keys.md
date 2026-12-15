# الدرس 62: SSH Keys

[English version](../../en/git/62-ssh-keys.md)

## ما هو؟

زوج مفاتيح SSH ملفان متطابقان:

- **مفتاح خاص** (Private Key) (`~/.ssh/id_ed25519`) يبقى على جهازك ولا يُشارك أبدًا.
- **مفتاح عام** (Public Key) (`~/.ssh/id_ed25519.pub`) تعطيه لخدمات مثل GitHub.

عند الاتصال، يتحدى GitHub جهازك أن يثبت أنه يحمل المفتاح الخاص المطابق لمفتاح عام مسجل — لا كلمة مرور تُكتب أو تُرسل. هذه الطريقة القياسية لعمل Clone وFetch وPush عبر SSH، باستخدام روابط مثل `git@github.com:owner/repository.git`.

```mermaid
flowchart LR
    A["ssh-keygen"] --> B["المفتاح الخاص<br/>يبقى على جهازك"]
    A --> C["المفتاح العام<br/>يُضاف إلى GitHub"]
    B --> D["git push عبر SSH"]
    C --> E["يتحقق GitHub<br/>من الإثبات"]
    D --> E
```

## لماذا تحتاجه؟

- **لا مطالبات كلمة مرور:** بعد الإعداد، `git push` و`git pull` يعملان ببساطة.
- **أقوى من كلمات المرور:** GitHub لا يقبل كلمة مرور حسابك لعمليات Git عبر HTTPS على أي حال؛ مفاتيح SSH (أو Tokens، الدرس 63) هي الطريق للدخول.
- **تحكم لكل جهاز:** مفتاح لكل حاسوب، كل واحد قابل للإلغاء وحده إذا فُقد جهاز.
- **التوقيع أيضًا:** نوع المفتاح نفسه يستطيع توقيع Commits وTags (الدرس 61).

## مثال عملي خطوة خطوة (Practical Example)

1. ولّد زوج مفاتيح على جهازك. استخدم بريد GitHub تعليقًا، وضع عبارة مرور (Passphrase) عند المطالبة — فهي تشفّر ملف المفتاح الخاص:

   ```bash
   ssh-keygen -t ed25519 -C "you@example.com"
   ```

   اقبل الموقع الافتراضي (`~/.ssh/id_ed25519`) ما لم يكن لديك مفتاح هناك أصلًا وتحتاج واحدًا منفصلًا.

2. ابدأ SSH Agent وحمّل المفتاح، فتكتب عبارة المرور مرة في الجلسة بدل كل Push:

   ```bash
   eval "$(ssh-agent -s)"
   ssh-add ~/.ssh/id_ed25519
   ssh-add -l
   ```

   على macOS، `ssh-add --apple-use-keychain ~/.ssh/id_ed25519` يخزّن أيضًا عبارة المرور في Keychain. وعلى Windows، استخدم خدمة OpenSSH Authentication Agent المدمجة من Git for Windows / إعدادات Windows.

3. انسخ المفتاح **العام** وأضفه إلى GitHub:

   ```bash
   cat ~/.ssh/id_ed25519.pub
   ```

   في GitHub: **Settings → SSH and GPG keys → New SSH key**، أعطه عنوانًا يسمّي الجهاز، وأبقِ النوع **Authentication Key**، والصق المفتاح العام.

4. اختبر الاتصال:

   ```bash
   ssh -T git@github.com
   ```

   أول مرة، يطلب SSH تأكيد بصمة مفتاح مضيف GitHub (Host Key Fingerprint) — قارنها بالبصمات المنشورة في GitHub Docs قبل القبول. اختبار ناجح يحيّيك باسم المستخدم ويلاحظ أن GitHub لا يوفر وصول Shell.

5. اعمل Clone برابط SSH، أو بدّل Repository موجودًا من HTTPS إلى SSH:

   ```bash
   git clone git@github.com:owner/repository.git

   # Existing repository
   git remote set-url origin git@github.com:owner/repository.git
   git remote -v
   ```

### حسابات أو مفاتيح متعددة: `~/.ssh/config`

عندما يكون لديك مفاتيح منفصلة (مثلًا حسابا GitHub شخصي وعمل)، صِفها في `~/.ssh/config`:

```text
Host github.com
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519
  IdentitiesOnly yes

Host github-work
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_work
  IdentitiesOnly yes
```

ثم اعمل Clone لـRepositories العمل بـ`git@github-work:owner/repository.git`، وسيختار SSH المفتاح الصحيح. تستطيع فحص ما حلّه SSH دون اتصال: `ssh -G github-work`.

## أوامر جاهزة (Commands)

```bash
# Generate a key pair (run on your own machine)
ssh-keygen -t ed25519 -C "you@example.com"

# Load the key into the agent and list loaded keys
ssh-add ~/.ssh/id_ed25519
ssh-add -l

# Show the public key to paste into GitHub
cat ~/.ssh/id_ed25519.pub

# Show the key fingerprint
ssh-keygen -lf ~/.ssh/id_ed25519.pub

# Test the GitHub connection
ssh -T git@github.com

# Switch a repository remote to SSH
git remote set-url origin git@github.com:owner/repository.git
```

## أخطاء شائعة (Common Mistakes)

- **مشاركة المفتاح الخاص:** ملف `.pub` فقط يغادر جهازك أبدًا. إذا تسرّب المفتاح الخاص، احذف ذلك المفتاح من GitHub فورًا وولّد زوجًا جديدًا.
- **لصق المفتاح الخاص في GitHub:** يرفضه GitHub، لكن عامل الحادثة بجدية — ولّد زوجًا جديدًا على أي حال.
- **أذونات ملف مرتخية:** يرفض SSH مفاتيح يستطيع مستخدمون آخرون قراءتها. على Linux/macOS: `chmod 700 ~/.ssh` و`chmod 600 ~/.ssh/id_ed25519`.
- **ما زلت تستخدم Remote HTTPS:** المفتاح سليم، لكن رابط الـRepository يقرر البروتوكول. تحقق بـ`git remote -v` وبدّل بـ`git remote set-url`.
- **تخطي عبارة المرور:** دونها، أي شخص ينسخ الملف يملك وصولك. ومع الـAgent، تكلّفك عبارة المرور مطالبة واحدة في الجلسة.
- **مفتاح واحد منسوخ إلى كل جهاز:** ولّد مفتاحًا منفصلًا لكل جهاز فيعني فقدان حاسوب محمول واحد إلغاء مفتاح واحد، لا كلها.
- **قبول مطالبات مفتاح المضيف عمياءً:** فحص البصمة عند أول اتصال هو ما يوقف وسيطًا مهاجمًا (Man-in-the-Middle). تحقق منها مقابل بصمات GitHub المنشورة.

## تمرين (Exercise)

1. ولّد زوج مفاتيح Ed25519 على جهازك بعبارة مرور، وانظر إلى الملفين في `~/.ssh` — لاحظ أيهما آمن للمشاركة.
2. حمّل المفتاح في الـAgent وتأكد بـ`ssh-add -l`.
3. أضف المفتاح العام إلى حساب GitHub كـAuthentication Key، ثم شغّل `ssh -T git@github.com`.
4. اعمل Clone لأحد Repositories الخاصة بك برابط SSH، أو بدّل Remote نسخة موجودة إلى SSH وشغّل `git fetch` لإثبات عمله.
5. اطبع بصمة مفتاحك بـ`ssh-keygen -lf` واعثر على البصمة نفسها في إعدادات مفاتيح SSH في GitHub.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [GitHub Docs: Generating a new SSH key and adding it to the ssh-agent](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent)
- [GitHub Docs: Adding a new SSH key to your GitHub account](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account)
- [GitHub Docs: Testing your SSH connection](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection)
- [Git documentation: git-config (`core.sshCommand`)](https://git-scm.com/docs/git-config)

---

[السابق: Signing Commits and Tags](61-signing-commits-and-tags.md) · [فهرس مسار Git](README.md) · [التالي: Credential Helpers](63-credential-helpers.md)
