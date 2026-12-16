# الدرس 10: Repository Visibility

[English version](../../en/github/10-repository-visibility.md)

## ما هو؟

**Repository Visibility** يتحكم بمن يستطيع رؤية Repository. الـRepositories **Public** مرئية لكل شخص على الإنترنت، رغم أن من تمنحهم صلاحية فقط يستطيعون الدفع (Push). الـRepositories **Private** مرئية فقط لك وللمتعاونين (Collaborators) أو الفرق التي تدعوها. منظمات GitHub Enterprise لديها أيضًا ظهور **Internal**، مرئي لكل أعضاء الـEnterprise. تختار الظهور عند الإنشاء وتستطيع تغييره لاحقًا في الإعدادات (Settings).

## لماذا تحتاجه؟

- الظهور العام (Public) هو كيف تكسب المشاريع مفتوحة المصدر مستخدمين ومساهمين وسمعة.
- الظهور الخاص (Private) يحمي عمل العملاء والمنتجات غير المنشورة وأي شيء يحتوي مادة حساسة.
- الاختيار المتعمد يمنع الحادث الكلاسيكي: نشر شيء لم يُقصد أبدًا أن يكون عامًا.

## مثال عملي خطوة خطوة (Practical Example)

1. عند إنشاء Repository، اقرأ خيارات الظهور بعناية واختر **Public** أو **Private** قبل ضغط الإنشاء.
2. لتغيير Repository موجود، افتح **Settings**، ومرّر إلى **Danger Zone**، واضغط **Change visibility**.
3. اقرأ تحذير GitHub عن العواقب — مثلًا، تُفقد الـStars والـWatchers عندما يصبح Repository عام خاصًا — ثم أكّد بكتابة اسم الـRepository.
4. بعد التبديل إلى Private، راجع **Settings → Collaborators** لتأكيد من ما زال لديه صلاحية بالضبط.
5. بعد التبديل إلى Public، أعد فحص التاريخ كله بحثًا عن أسرار قبل إعلان الرابط.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Create repositories with explicit visibility (GitHub CLI)
gh repo create my-open-project --public
gh repo create client-work --private

# Change visibility of an existing repository
gh repo edit OWNER/REPO --visibility private --accept-visibility-change-consequences
gh repo edit OWNER/REPO --visibility public --accept-visibility-change-consequences

# Check current visibility
gh repo view OWNER/REPO --json visibility
```

| الظهور (Visibility) | من يستطيع المشاهدة | الاستخدام النموذجي |
|---|---|---|
| Public | أي شخص | Open Source، محافظ أعمال، توثيق |
| Private | متعاونون/فرق مدعوة | عمل عملاء، منتجات غير منشورة |
| Internal (Enterprise) | أعضاء الـEnterprise | مشاركة على مستوى الشركة دون النشر العام |

## جرّبه على GitHub (Try it on GitHub)

Repository هذا الدليل عام (Public) — افتحه في نافذة متصفح خاصة/متخفية (Incognito) وأنت مسجّل الخروج لترى العرض العام: [mubarak-saeed/git-github-guide-ar-en](https://github.com/mubarak-saeed/git-github-guide-ar-en). عناصر التحكم بالظهور لـRepository الخاص بك تعيش في `https://github.com/OWNER/REPO/settings`.

## أخطاء شائعة (Common Mistakes)

- **جعل Repository عامًا مع أسرار في تاريخه:** حذف الملف لاحقًا لا يزيله من التاريخ أو من نسخ عملها آخرون أصلًا؛ غيّر أي سر مكشوف فورًا (Rotate).
- **افتراض أن Private يعني منسوخًا احتياطيًا:** الـRepositories الخاصة ما زالت تحتاج العناية نفسها بالصلاحيات والنسخ الاحتياطية كأي بيانات مهمة.
- **نسيان المتعاونين بعد التحول إلى Private:** المتعاونون السابقون يحتفظون بالصلاحية حتى تزيلهم.
- **فقدان Stars وWatchers دون علم:** تغيير Public إلى Private يزيلهم نهائيًا.
- **الـForks تبقى عامة:** إذا عُمل Fork لـRepository عام، جعل الأصل خاصًا لا يخفي الـForks.

## تمرين (Exercise)

1. أنشئ Repository تمرين خاصًا (Private) وافتح رابطه في نافذة خاصة مسجّلة الخروج لتأكيد أنه غير مرئي.
2. غيّره إلى Public، وأعد تحميل النافذة مسجّلة الخروج، وتأكد أنه يظهر الآن.
3. غيّره مجددًا إلى Private ولاحظ كل تحذير يعرضه GitHub أثناء العملية.

## المصادر الرسمية (Official References)

- [GitHub Docs: About repository visibility](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/about-repository-visibility)
- [GitHub Docs: Setting repository visibility](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility)

---

[⬅ السابق: Release Assets](09-release-assets.md) · [الفهرس](README.md) · [التالي: Archive & Transfer ➡](11-archive-and-transfer.md)
