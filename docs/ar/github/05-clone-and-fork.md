# الدرس 5: Clone & Fork

[English version](../../en/github/05-clone-and-fork.md)

## ما هو؟

الـ**Cloning** ينزّل نسخة كاملة من Repository — الملفات والتاريخ — إلى جهازك، مرتبطة بالأصل كـRemote اسمه `origin`. الـ**Forking** ينشئ نسختك الخاصة من Repository شخص آخر تحت حسابك في GitHub، حتى تستطيع تعديلها بحرية واقتراح تعديلاتك لاحقًا بـPull Request. الـClone يتعلق بالحصول على الكود محليًا؛ والـFork يتعلق بامتلاك نسخة على GitHub عندما لا تملك صلاحية كتابة (Write Access) في الأصل.

## لماذا تحتاجه؟

- الـCloning هو كيف تبدأ العمل على أي مشروع محليًا.
- الـForking هو الطريق القياسي للمساهمة في مشاريع مفتوحة المصدر (Open Source) لا تملكها.
- معًا يمكّنان تدفق Fork ← Branch ← Pull Request المستخدم عبر GitHub.

## مثال عملي خطوة خطوة (Practical Example)

1. افتح Repository تريد المساهمة فيه واضغط **Fork** في الأعلى يمينًا؛ أكّد إنشاء الـFork تحت حسابك.
2. في صفحة Fork الخاص بك، اضغط زر **Code** الأخضر وانسخ رابط Clone عبر HTTPS أو SSH.
3. اعمل Clone لـFork الخاص بك محليًا وأضف الـRepository الأصلي كـRemote ثانٍ اسمه `upstream`.
4. أنشئ Branch، واعمل Commit لتعديلك، وادفعه إلى Fork الخاص بك (`origin`).
5. افتح Pull Request من Branch في Fork الخاص بك إلى الـRepository الأصلي.
6. لاحقًا، أبقِ Fork الخاص بك محدّثًا بجلب (Fetch) `upstream` ودمج أو عمل Rebase لـ`main` الخاص به.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Clone over HTTPS (or use the SSH URL git@github.com:OWNER/REPO.git)
git clone https://github.com/YOUR-USERNAME/REPO.git
cd REPO

# Track the original repository as "upstream"
git remote add upstream https://github.com/OWNER/REPO.git
git remote -v

# Sync your fork with the original
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

| الحالة | استخدم |
|---|---|
| تملك الـRepository أو لديك صلاحية كتابة | اعمل Clone مباشرة، وأنشئ Branch، وادفع |
| ليس لديك صلاحية كتابة (Open Source نموذجيًا) | اعمل Fork أولًا، وClone لـFork الخاص بك، واقترح عبر Pull Request |
| تريد فقط قراءة الكود أو تشغيله | اعمل Clone؛ لا حاجة لـFork |

## جرّبه على GitHub (Try it on GitHub)

اعمل Fork لـRepository هذا الدليل إلى حسابك، ثم Clone لـFork الخاص بك: [Fork mubarak-saeed/git-github-guide-ar-en](https://github.com/mubarak-saeed/git-github-guide-ar-en/fork).

## أخطاء شائعة (Common Mistakes)

- **عمل Clone للأصل بينما قصدت المساهمة دون صلاحية كتابة:** لن تستطيع الدفع (Push)؛ اعمل Fork أولًا، ثم Clone للـFork.
- **العمل على `main` في Fork الخاص بك:** أنشئ Branch دائمًا، حتى تبقى المزامنة مع Upstream بلا تعارضات.
- **نسيان Remote الـ`upstream`:** بدونه يتأخر Fork الخاص بك ببطء عن المشروع الأصلي.
- **الخلط بين Fork وBranch:** الـFork هو Repository منفصل تحت حسابك؛ والـBranch يعيش داخل Repository واحد.
- **عمل Fork لـRepository الخاص بك:** غير ضروري — اعمل Clone له واستخدم Branches بدلًا من ذلك.

## تمرين (Exercise)

1. اعمل Fork لـRepository عام صغير (هذا الدليل يصلح) وClone لـFork الخاص بك.
2. أضف الأصل كـ`upstream` وتحقق من كلا الـRemoteين بـ`git remote -v`.
3. أنشئ Branch، واعمل تحسينًا صغيرًا في التوثيق، وادفعه إلى Fork الخاص بك، وافتح — دون أن ترسل بالضرورة — نموذج الـPull Request لترى كيف يُبنى.

## المصادر الرسمية (Official References)

- [GitHub Docs: Cloning a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)
- [GitHub Docs: Fork a repo](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo)
- [GitHub Docs: Syncing a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork)

---

[⬅ السابق: Merge & Rebase](04-merge-and-rebase.md) · [الفهرس](README.md) · [التالي: Pull Requests ➡](06-pull-requests.md)
