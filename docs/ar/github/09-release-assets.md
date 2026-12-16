# الدرس 9: Release Assets

[English version](../../en/github/09-release-assets.md)

## ما هو؟

**Release Assets** هي ملفات ترفقها بـGitHub Release لينزّلها المستخدمون: ملفات تنفيذية مجمّعة (Compiled Binaries)، ومثبّتات (Installers) (`.exe`، `.dmg`، `.deb`)، وحزم جوال، وحزم توثيق، أو ملفات بصمات تحقق (Checksum). تجلس بجانب أرشيفات الكود المصدري التلقائية التي يولّدها GitHub من الـTag. كل Asset يحصل على رابط تنزيل مستقر، ويعرض GitHub كم مرة نُزّل.

## لماذا تحتاجه؟

- معظم المستخدمين يريدون برنامجًا جاهزًا للتشغيل، لا كودًا مصدريًا يجب أن يبنوه.
- رابط مستقر لكل إصدار يتيح للسكربتات والمثبّتات والتوثيق الربط مباشرة بالتنزيلات.
- بصمات التحقق (Checksums) المنشورة مع الـAssets تتيح للمستخدمين التحقق أن التنزيلات لم تتلف أو يُعبث بها.

## مثال عملي خطوة خطوة (Practical Example)

1. ابنِ ملفاتك القابلة للتوزيع محليًا أو في CI، مثل `app-v1.0.0-windows.zip` و`app-v1.0.0-linux.tar.gz`.
2. ولّد ملف بصمات تحقق، مثلًا بـ`sha256sum app-v1.0.0-* > checksums.txt`.
3. اصنع مسودة Release كما في الدرس 8؛ قبل النشر، اسحب الملفات المبنية و`checksums.txt` إلى منطقة **Attach binaries**.
4. اذكر في ملاحظات الإصدار أي Asset يجب أن تنزّله كل منصة (Platform).
5. انشر الـRelease واختبر كل رابط تنزيل.
6. لإضافة Asset أو استبداله لاحقًا، عدّل الـRelease وارفعه مجددًا — لكن فضّل نشر إصدار جديد إذا تغيّر الملف التنفيذي نفسه.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Create a release with assets attached, using the GitHub CLI
gh release create v1.0.0 ./dist/app-v1.0.0-windows.zip ./dist/checksums.txt \
  --title "Version 1.0.0" --notes "First stable release."

# Upload more assets to an existing release
gh release upload v1.0.0 ./dist/app-v1.0.0-linux.tar.gz

# Download assets of a release (for testing or automation)
gh release download v1.0.0 --pattern "*.zip"
```

روابط تنزيل الـAssets تتبع هذا النمط، الذي تستطيع الأتمتة الاعتماد عليه:

```text
https://github.com/OWNER/REPO/releases/download/v1.0.0/app-v1.0.0-windows.zip
https://github.com/OWNER/REPO/releases/latest          newest stable release page
```

## جرّبه على GitHub (Try it on GitHub)

افتح صفحة Releases هذا الدليل وانظر ما يقدّمه كل Release للتنزيل: [Releases](https://github.com/mubarak-saeed/git-github-guide-ar-en/releases). في Repository الخاص بك، الصفحة نفسها هي `https://github.com/OWNER/REPO/releases`.

## أخطاء شائعة (Common Mistakes)

- **رفع مخرجات بناء من جهاز غير مختبَر:** ابنِ Release Assets من الـCommit الموسوم، ويفضل في CI، حتى تطابق المصدر.
- **أسماء ملفات غامضة** مثل `app.zip` أو `final2.exe`: ضمّن المنتج والإصدار والمنصة في اسم كل Asset.
- **استبدال Asset بصمت:** المستخدمون الذين نزّلوا مبكرًا لديهم الآن ملف مختلف تحت الإصدار نفسه؛ انشر Patch Release بدلًا من ذلك.
- **لا بصمات تحقق:** لا وسيلة للمستخدمين للتحقق من السلامة، وهو ما يهم للمثبّتات.
- **Assets ضخمة أو استخدام Releases تخزين ملفات:** الـReleases للتنزيلات ذات الإصدارات، لا مضيف ملفات عام؛ الملفات الكبيرة جدًا تنتمي إلى تخزين مخصص أو تدفقات Git LFS.

## تمرين (Exercise)

1. في Repository للتمرين، أنشئ ملف نص صغيرًا، واضغطه Zip، واحسب بصمة SHA-256 الخاصة به.
2. انشر Release مع إرفاق كل من الـZip وملف بصمة التحقق.
3. نزّل الـZip من صفحة الـRelease وتحقق أن بصمته تطابق.

## المصادر الرسمية (Official References)

- [GitHub Docs: About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
- [GitHub Docs: Managing releases in a repository](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository)
- [GitHub Docs: Linking to releases](https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases)

---

[⬅ السابق: Tags & Releases](08-tags-and-releases.md) · [الفهرس](README.md) · [التالي: Repository Visibility ➡](10-repository-visibility.md)
