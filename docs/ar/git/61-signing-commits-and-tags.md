# الدرس 61: Signing Commits and Tags

[English version](../../en/git/61-signing-commits-and-tags.md)

## ما هو؟

أي شخص يستطيع وضع أي اسم وبريد في `user.name` و`user.email` — Git لا يتحقق منهما. التوقيع (Signing) يُرفق توقيعًا تشفيريًا (Cryptographic Signature)، مصنوعًا بمفتاح خاص (Private Key) تملكه وحدك، بـCommit أو Annotated Tag. يستطيع الآخرون التحقق أن التوقيع يطابق مفتاحك العام (Public Key)، ما يثبت أن الـCommit جاء فعلًا من مالك المفتاح ولم يُعدَّل بعدها.

يدعم Git صيغتي توقيع في الاستخدام اليومي:

- **OpenPGP (GPG)** — الخيار التقليدي.
- **SSH** — التوقيع بنوع المفتاح نفسه الذي تستخدمه لـPush (الدرس 62)؛ أسهل إعدادًا.

على GitHub، تعرض Commits وTags الموقعة صحيحًا شارة **Verified**.

```mermaid
flowchart LR
    A["مفتاحك الخاص (Private Key)"] --> B["توقيع الـCommit"]
    B --> C["يحمل الـCommit<br/>التوقيع"]
    C --> D["أي شخص لديه<br/>مفتاحك العام يستطيع التحقق"]
    D --> E["يعرض GitHub<br/>Verified"]
```

التوقيع ليس تشفيرًا (Encryption): محتوى الـCommit يبقى مقروءًا بالكامل. يثبت المصدر (Origin) والسلامة (Integrity)، لا أكثر.

## لماذا تحتاجه؟

- **الثقة في History:** يستطيع الزملاء والمستخدمون تأكيد أن Release Tag أو Commit حساسًا جاء منك فعلًا.
- **الحماية من انتحال الشخصية (Impersonation):** اسم مؤلف مزوّر تافه؛ وتوقيع مزوّر ليس كذلك.
- **تشترطه بعض المشاريع:** Repositories وأرباب عمل معينون لا يقبلون إلا Commits موقعة، تُفرض بحماية Branches (Branch Protection).

## مثال عملي: التوقيع بمفتاح SSH (Practical Example: Signing with an SSH Key)

1. تحتاج زوج مفاتيح SSH (الدرس 62). وللتوقيع، يحتاج GitHub أيضًا تسجيل المفتاح **العام** كمفتاح *توقيع* (Signing Key): في GitHub اذهب إلى **Settings → SSH and GPG keys → New SSH key**، واختر نوع المفتاح **Signing Key**، والصق محتويات ملف `.pub`. (المفتاح العام نفسه يمكن إضافته مرتين: مرة للمصادقة Authentication ومرة للتوقيع.)

2. أخبر Git أن يوقّع بـSSH وأي مفتاح يستخدم:

   ```bash
   git config --global gpg.format ssh
   git config --global user.signingkey ~/.ssh/id_ed25519.pub
   ```

   الإشارة إلى ملف `.pub` تعمل عندما يكون المفتاح الخاص محمّلًا في SSH Agent؛ والإشارة إلى ملف المفتاح الخاص تعمل أيضًا. لا تشارك المفتاح الخاص ولا تعمل له Commit أبدًا.

3. وقّع Commit واحدًا صراحة، أو فعّل التوقيع لكل شيء:

   ```bash
   git commit -S -m "feat: add signed feature"

   # Or sign every commit and annotated tag automatically
   git config --global commit.gpgsign true
   git config --global tag.gpgsign true
   ```

4. وقّع Release Tag:

   ```bash
   git tag -s v1.0.0 -m "Release 1.0.0"
   ```

   Annotated Tags فقط يمكن توقيعها؛ Lightweight Tags ليس فيها مكان لتخزين توقيع.

5. تحقق محليًا. لتواقيع SSH يحتاج Git ملف *الموقّعين المسموحين* (Allowed Signers) يسرد أي مفتاح يخص أي هوية:

   ```bash
   echo "you@example.com $(cat ~/.ssh/id_ed25519.pub)" > ~/.ssh/allowed_signers
   git config --global gpg.ssh.allowedSignersFile ~/.ssh/allowed_signers

   git log -1 --show-signature
   git verify-commit HEAD
   git verify-tag v1.0.0
   ```

   التوقيع الجيد يطبع سطرًا مثل:

   ```text
   Good "git" signature for you@example.com with ED25519 key SHA256:...
   ```

   لعرض مضغوط عبر History، `git log --format='%h %G? %GS %s'` يعرض `G` لتوقيع جيد، مع هوية الموقّع.

## نسخة GPG (The GPG Variant)

إذا كان مشروعك يستخدم OpenPGP بدلًا من ذلك:

```bash
# List your secret keys and copy the long key ID
gpg --list-secret-keys --keyid-format=long

git config --global gpg.format openpgp
git config --global user.signingkey <YOUR-KEY-ID>
git config --global commit.gpgsign true
```

أضف المفتاح العام المقابل إلى GitHub تحت **Settings → SSH and GPG keys → New GPG key**. البريد على المفتاح يجب أن يطابق بريد مؤلف الـCommit، وإلا لن يعرض GitHub شارة **Verified**.

## أوامر جاهزة (Commands)

```bash
# Choose the signing format and key
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519.pub

# Sign everything automatically
git config --global commit.gpgsign true
git config --global tag.gpgsign true

# Sign a single commit / annotated tag
git commit -S -m "feat: ..."
git tag -s v1.0.0 -m "Release 1.0.0"

# Verify
git log --show-signature
git verify-commit HEAD
git verify-tag v1.0.0
```

## أخطاء شائعة (Common Mistakes)

- **تسجيل المفتاح للمصادقة فقط:** على GitHub، مفتاح مضاف كـ*Authentication Key* لا يتحقق من التواقيع. أضفه مجددًا كـ*Signing Key* (أو أضف مفتاح GPG العام).
- **عدم تطابق البريد:** هوية المفتاح وبريد مؤلف الـCommit يجب أن يتوافقا، وإلا تحقق التوقيع تشفيريًا لكن GitHub لا يعلمه **Verified**.
- **التوقيع بمفتاح نصفه الخاص غير متاح:** إذا لم يحمل الـAgent المفتاح ولم يستطع Git قراءته، تفشل Commits. حمّله بـ`ssh-add` (الدرس 62) أو أشِر بـ`user.signingkey` إلى ملف المفتاح الخاص.
- **محاولة توقيع Lightweight Tag:** `git tag v1.0.0` لا ينشئ Tag Object لتوقيعه. استخدم `git tag -s` (يُضمّن Annotated) مع `-m`.
- **فقدان المفتاح الخاص:** التواقيع القديمة ما زالت تتحقق مقابل المفتاح العام، لكنك لا تستطيع توقيع Commits جديدة حتى تسجّل مفتاحًا جديدًا. انسخ المفاتيح احتياطيًا بأمان وألغِ المفقودة على GitHub.
- **توقّع أن يخفي التوقيع المحتوى أو يثبت جودة الكود:** يثبت من وقّع وأن شيئًا لم يتغير منذها — لا أن التغيير صحيح أو آمن.

## تمرين (Exercise)

1. باستخدام مفتاح SSH من الدرس 62، اضبط `gpg.format ssh` و`user.signingkey` في مشروع تجريبي (الإعدادات المحلية تكفي).
2. أنشئ Commit موقعًا بـ`git commit -S` وTag موقعًا بـ`git tag -s v0.1.0 -m "first signed release"`.
3. أنشئ ملف Allowed Signers، واضبط `gpg.ssh.allowedSignersFile`، وتحقق من كليهما بـ`git verify-commit HEAD` و`git verify-tag v0.1.0`.
4. شغّل `git log --format='%h %G? %GS %s'` وحدّد عمود حالة التوقيع.
5. إذا كنت تستخدم GitHub، أضف مفتاحك العام كـSigning Key، واعمل Push للـRepository التجريبي، وابحث عن شارة **Verified**.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-commit (`-S`)](https://git-scm.com/docs/git-commit)
- [Git documentation: git-tag (`-s`, `-v`)](https://git-scm.com/docs/git-tag)
- [Git documentation: git-config (`gpg.format`, `user.signingkey`)](https://git-scm.com/docs/git-config)
- [GitHub Docs: Signing commits](https://docs.github.com/en/authentication/managing-commit-signature-verification/signing-commits)
- [GitHub Docs: About commit signature verification](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification)

---

[السابق: Directory-Specific Configuration — Conditional Includes](60-directory-specific-configuration.md) · [فهرس مسار Git](README.md) · [التالي: SSH Keys](62-ssh-keys.md)
