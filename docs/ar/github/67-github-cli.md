# الدرس 67: GitHub CLI

[English version](../../en/github/67-github-cli.md)

## ما هو؟

GitHub CLI هي أداة سطر الأوامر (Command-Line) الرسمية `gh` للعمل مع GitHub من الطرفية (Terminal): Pull Requests وIssues وReleases وتشغيلات Actions وGists واستدعاءات API. هي تكمّل Git — فـGit يدير Repository المحلي، بينما `gh` يتحدث مع GitHub.

## لماذا تحتاجه؟

- إنشاء Pull Requests ومراجعتها دون مغادرة الطرفية (Terminal).
- أتمتة الفحوصات المتكررة بسكربتات (Scripts)، مثل سرد تشغيلات Workflows الفاشلة.
- استخدام تسجيل دخولك الحالي في GitHub بدل التعامل مع Tokens في السكربتات.

## مثال عملي خطوة خطوة (Practical Example)

1. ثبّت `gh` لنظام التشغيل (Operating System) الخاص بك من الموقع الرسمي.
2. نفّذ `gh auth login` وسجّل الدخول عبر المتصفح.
3. استنسخ هذا Repository بـ`gh repo clone mubarak-saeed/git-github-guide-ar-en`، أو نفّذ `gh repo view` داخل نسخة موجودة.
4. اسرد Pull Requests وIssues المفتوحة، ثم افتح واحدًا في المتصفح بـ`--web`.
5. عندما تجري تغييرًا على Branch، ادفعه (Push) وأنشئ Pull Request بـ`gh pr create --fill`.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
gh --version
gh auth login
gh auth status
gh repo view mubarak-saeed/git-github-guide-ar-en
gh pr list --repo mubarak-saeed/git-github-guide-ar-en
gh issue list --repo mubarak-saeed/git-github-guide-ar-en
gh pr create --fill          # from your pushed branch
gh run list --limit 5        # recent Actions runs
```

## جرّبه على GitHub (Try it on GitHub)

ثبّتها من [cli.github.com](https://cli.github.com/)، ثم نفّذ `gh repo view mubarak-saeed/git-github-guide-ar-en` وقارن المخرجات مع [صفحة Repository](https://github.com/mubarak-saeed/git-github-guide-ar-en).

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| الخلط بين `gh` و`git` | `gh` لا يقوم بـCommit أو Push للكود بنفسه؛ استخدم Git لذلك، ثم `gh` لـPull Request. |
| استخدام Personal Token في سكربت بينما `gh` مسجّل الدخول | فضّل `gh auth login`؛ أسرار منسوخة أقل تعني تسريبات أقل. |
| تنفيذ الأوامر في Repository الخاطئ | `gh` يستنتج Repository من مجلدك. تحقق بـ`gh repo view` أو مرّر `--repo OWNER/REPO`. |

## تمرين (Exercise)

سجّل الدخول بـ`gh auth login`، واسرد Issues المفتوحة في هذا Repository، وافتح واحدًا بـ`gh issue view <number> --web`.

## المصادر الرسمية (Official References)

- [GitHub Docs: GitHub CLI quickstart](https://docs.github.com/en/github-cli/github-cli/quickstart)
- [GitHub Docs: GitHub CLI manual](https://cli.github.com/manual/)

---

[⬅ السابق: Gists](66-gists.md) · [الفهرس](README.md) · [التالي: REST API & GraphQL API ➡](68-rest-api-and-graphql-api.md)
