# الدرس 58: Commit Signing

[English version](../../en/github/58-commit-signing.md)

## ما هو؟

توقيع الـCommits (Commit signing) يوقّع الـCommits (وTags) عندك تشفيريًا بمفتاح GPG أو SSH أو S/MIME. يتحقق GitHub من التوقيع ويعرض شارة **Verified**، مثبتًا أن الـCommit جاء فعلًا من صاحب المفتاح.

## لماذا تحتاجه؟

- يحمي من الانتحال: يستطيع أي شخص ضبط أي اسم مؤلف وبريد في Git.
- يستطيع المشرفون والمنظمات اشتراط Commits موقعة على Branches محمية.
- توقيع SSH يعيد استخدام مفتاح الدرس السابق، دون أدوات إضافية.

## مثال عملي خطوة خطوة (Practical Example)

1. أضف مفتاحك العام إلى GitHub كمفتاح **توقيع** (Signing key) تحت **Settings → SSH and GPG keys** (يجب إضافة مفتاح مصادقة SSH مجددًا كمفتاح توقيع، أو استخدم مفتاحًا مخصصًا).
2. أخبر Git أن يوقّع به باستخدام الإعداد أدناه.
3. اعمل Commit وادفعه؛ افتح الـCommit في GitHub وابحث عن شارة **Verified**.
4. فعّل اختياريًا الوضع اليقظ (Vigilant mode) في الإعدادات حتى تُعلَّم الـCommits غير الموقعة التي تدّعي هويتك.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Sign commits with your SSH key
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519.pub
git config --global commit.gpgsign true

# Commit (signed automatically) and verify locally
git commit -m "Signed commit"
git log --show-signature -1
```

ولـGPG بدلًا من ذلك، ولّد مفتاحًا بـ`gpg --full-generate-key`، وأضف المفتاح العام إلى GitHub، واضبط `user.signingkey` على معرّف مفتاحه.

## جرّبه على GitHub (Try it on GitHub)

➡ [أدر مفاتيح توقيع SSH وGPG عندك](https://github.com/settings/keys)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| التوقيع ببريد غير موجود في حساب GitHub عندك | يعلّمه GitHub غير موثّق. استخدم مفتاحًا يطابق بريده بريد حساب موثّقًا. |
| إضافة المفتاح كمفتاح مصادقة فقط | توقيع SSH يحتاج تسجيل المفتاح كمفتاح توقيع أيضًا. |
| فقدان المفتاح الخاص دون خطة نسخ احتياطي | احتفظ بنسخة احتياطية مشفرة، أو كن مستعدًا لتوليد مفتاح جديد وتحديث الإعدادات. |

## تمرين (Exercise)

1. اضبط توقيع Commits بـSSH محليًا.
2. ادفع Commit موقّعًا إلى Repository اختباري واعثر على شارة Verified.
3. نفّذ `git log --show-signature -1` واقرأ الناتج.

## المصادر الرسمية (Official References)

- [About commit signature verification](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification)
- [Signing commits](https://docs.github.com/en/authentication/managing-commit-signature-verification/signing-commits)
- [Telling Git about your signing key](https://docs.github.com/en/authentication/managing-commit-signature-verification/telling-git-about-your-signing-key)

---

[⬅ السابق: SSH Keys](57-ssh-keys.md) · [الفهرس](README.md) · [التالي: Two-factor Authentication ➡](59-two-factor-authentication.md)
