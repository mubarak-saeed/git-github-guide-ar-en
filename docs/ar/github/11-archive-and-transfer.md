# الدرس 11: Archive & Transfer

[English version](../../en/github/11-archive-and-transfer.md)

## ما هو؟

**أرشفة (Archiving)** Repository تجعله للقراءة فقط (Read-only): الكود والـIssues والـPull Requests تبقى مرئية وقابلة للبحث، لكن لا أحد يستطيع الدفع أو فتح Issues أو التعليق. إنها حالة نهاية العمر الصادقة لمشروع منتهٍ أو مهجور. **النقل (Transferring)** ينقل Repository إلى مالك مختلف — مستخدم آخر أو منظمة — حافظًا تاريخه وIssues وPull Requests وStars وWatchers، مع تحويلات (Redirects) من الرابط القديم.

## لماذا تحتاجه؟

- الأرشفة تخبر الزوار "هذا المشروع لم يعد يُصان" بدل تركهم يخمّنون.
- النقل هو كيف يصبح مشروع شخصي مشروع منظمة، أو كيف يُسلَّم عمل عميل.
- كلاهما أكثر أمانًا من الحذف، الذي يدمر التاريخ ويكسر كل رابط نهائيًا.

## مثال عملي خطوة خطوة (Practical Example)

1. قبل الأرشفة، حدّث README بملاحظة قصيرة: المشروع مؤرشف، ولماذا، وما الذي يُستخدم بدلًا منه.
2. أغلق الـIssues والـPull Requests المفتوحة أو علّق عليها حتى لا يُترك المساهمون معلّقين.
3. افتح **Settings**، ومرّر إلى **Danger Zone**، واضغط **Archive this repository**، وأكّد. شريط الآن يعلّم الـRepository كمؤرشف؛ تستطيع إلغاء الأرشفة لاحقًا من المكان نفسه.
4. للنقل بدلًا من ذلك، اضغط **Transfer** في Danger Zone، واكتب اسم الـRepository، وأدخل اسم مستخدم المالك الجديد أو منظمته.
5. يقبل المالك الجديد النقل (لعمليات نقل من مستخدم إلى مستخدم)، ويحوّل GitHub رابط `OWNER/REPO` القديم إلى الموقع الجديد.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Archive or unarchive with the GitHub CLI
gh repo archive OWNER/REPO
gh repo unarchive OWNER/REPO

# After a transfer, update your local clone's remote
git remote set-url origin https://github.com/NEW-OWNER/REPO.git
git remote -v
```

| الإجراء | الأثر | قابل للعكس؟ |
|---|---|---|
| Archive | يصبح الـRepository للقراءة فقط، يبقى مرئيًا | نعم، إلغاء الأرشفة في أي وقت |
| Transfer | تنتقل الملكية، الرابط يحوّل إلى المالك الجديد | فقط بالنقل مجددًا |
| Delete | يختفي الـRepository والتاريخ | قابل للاستعادة لفترة قصيرة، ثم نهائي |

## جرّبه على GitHub (Try it on GitHub)

عناصر التحكم بالأرشفة والنقل تعيش في Danger Zone في إعدادات الـRepository — لـRepository هذا الدليل هي [Settings](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings) (مرئية للمالك فقط). في Repository الخاص بك، استخدم `https://github.com/OWNER/REPO/settings` ومرّر إلى الأسفل. لا تؤرشف Repository تستخدمه بنشاط لمجرد التجربة؛ استخدم Repository تمرين قابلًا للرمي.

## أخطاء شائعة (Common Mistakes)

- **الحذف بدل الأرشفة:** الحذف يكسر الروابط ومراجع الحزم والتاريخ الذي كانت الأرشفة ستحفظه.
- **الأرشفة دون ملاحظة README:** يستحق الزوار معرفة أن المشروع انتهى وإلى أين يذهبون بدلًا منه.
- **النقل إلى حساب خاطئ:** تحقق مرتين من اسم مستخدم المالك الجديد بالضبط؛ استعادة Repository منقول تتطلب تعاونه.
- **نسيان الـClones المحلية بعد النقل:** التحويلات تساعد، لكن حدّث Remotes الخاصة بك إلى الرابط الجديد لتجنب المفاجآت.
- **افتراض أن النقل ينقل كل شيء:** بعض الإعدادات، مثل Webhooks والأسرار ومفاتيح النشر (Deploy Keys)، تحتاج مراجعة تحت المالك الجديد.

## تمرين (Exercise)

1. أنشئ Repository تمرين قابلًا للرمي، وأضف ملاحظة README تقول إنه مؤرشف، ثم أرشفه.
2. حاول فتح Issue فيه وتأكد أن GitHub يرفض؛ ثم ألغِ أرشفته.
3. اقرأ حوار النقل (دون تأكيد) واذكر ما يقول GitHub إنه سينتقل وما لن ينتقل.

## المصادر الرسمية (Official References)

- [GitHub Docs: Archiving repositories](https://docs.github.com/en/repositories/archiving-a-github-repository/archiving-repositories)
- [GitHub Docs: Transferring a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository)
- [GitHub Docs: Deleting a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/deleting-a-repository)

---

[⬅ السابق: Repository Visibility](10-repository-visibility.md) · [الفهرس](README.md) · [التالي: Issues ➡](12-issues.md)
