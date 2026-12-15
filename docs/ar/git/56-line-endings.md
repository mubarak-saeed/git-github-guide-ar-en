# الدرس 56: Line Endings: LF and CRLF

[English version](../../en/git/56-line-endings.md)

## ما هو؟

كل سطر في ملف نصي ينتهي بأحرف غير مرئية:

- **LF** (`\n`) — يستخدمه Linux وmacOS ومعظم الويب.
- **CRLF** (`\r\n`) — يستخدمه Windows.

يخزّن Git الملفات النصية في الـRepository بـLF، ويمكنه تحويلها إلى CRLF عند Checkout على Windows، ثم إعادتها إلى LF عند Commit. وعندما يُضبط هذا التحويل بلا اتساق، يظهر كل سطر في الملف متغيّرًا رغم أن أحدًا لم يحرّر المحتوى (Content).

```mermaid
flowchart LR
    A["Working Tree<br/>(محرّرك)"] -->|"git add:<br/>CRLF يصبح LF"| B["Repository<br/>(يُخزَّن بـLF)"]
    B -->|"git checkout:<br/>قد يصبح LF إلى CRLF"| A
```

## لماذا تحتاجه؟

- **لا Diffs وهمية (Phantom Diffs):** لا ينبغي أن يظهر ملف كأنه أُعيدت كتابته بالكامل لأنه انتقل بين Windows وLinux.
- **Scripts تعمل فعلًا:** Shell Script محفوظ بـCRLF يفشل على Linux بأخطاء مثل `bash\r: no such file or directory`؛ وملف `.bat` قد يحتاج CRLF على Windows.
- **قاعدة واحدة للفريق كله:** نهايات الأسطر يقررها المشروع، لا محرّر كل مطوّر.

## طبقتا التحكم (The Two Layers of Control)

### 1. إعدادك الشخصي: `core.autocrlf`

| القيمة | عند Commit | عند Checkout | الاستخدام النموذجي |
|---|---|---|---|
| `true` | CRLF → LF | LF → CRLF | Windows |
| `input` | CRLF → LF | لا تحويل | Linux وmacOS |
| `false` | لا تحويل | لا تحويل | فقط إذا كان المشروع يعالج كل شيء بنفسه |

```bash
# Windows
git config --global core.autocrlf true

# Linux / macOS
git config --global core.autocrlf input
```

إعداد ذو صلة، `core.eol` (`lf` أو `crlf` أو `native`)، يتحكم في أي نهاية يكتبها Git عند Checkout عندما يكون التحويل مفعّلًا.

### 2. قاعدة المشروع: `.gitattributes` (موصى بها)

الإعدادات الشخصية تختلف بين الأجهزة؛ والسمات المُسلَّمة بـCommit لا تختلف. إعداد مشروع شائع:

```text
# Default: detect text files, store LF, check out LF everywhere
* text=auto eol=lf

# Windows scripts keep CRLF in the working tree
*.bat text eol=crlf
*.cmd text eol=crlf
*.ps1 text eol=crlf

# Shell scripts must stay LF
*.sh text eol=lf
```

السمات (Attributes) تتجاوز `core.autocrlf` للمسارات التي تغطيها، فيحصل الفريق على ملفات متطابقة مهما كانت الإعدادات الشخصية.

## مثال عملي خطوة خطوة (Practical Example)

1. افحص الحالة الحالية لملفاتك:

   ```bash
   git ls-files --eol
   ```

   ```text
   i/lf    w/crlf  attr/text eol=lf      notes.txt
   i/lf    w/lf    attr/text eol=crlf    run.bat
   i/-text w/-text attr/-text            logo.png
   ```

   اقرأها هكذا: `i/` ما هو مخزّن في الـIndex، و`w/` هو Working Tree، و`attr/` القاعدة السارية. هنا `notes.txt` مخزّن بـLF لكنه حاليًا بـCRLF على القرص؛ وسيطبّعه Git عند Commit التالي.

2. عندما يحذّرك Git، فهو يقول لك هذا بالضبط:

   ```text
   warning: in the working copy of 'notes.txt', CRLF will be replaced by LF the next time Git touches it
   ```

   هذا التحذير غير ضار متى ضُبطت قواعدك؛ ويختفي بعد إعادة تطبيع الملف وعمل Commit له.

3. أصلح Repository يحتوي أصلًا ملفات CRLF. أضف أولًا قواعد `.gitattributes` أعلاه، ثم:

   ```bash
   git add --renormalize .
   git status
   git diff --cached --stat
   ```

   الملفات التي تتغير نهاياتها المخزنة تظهر معدّلة (Modified). اعمل Commit لهذا وحده ليبقى History مقروءًا:

   ```bash
   git commit -m "chore: normalize line endings to LF"
   ```

4. اجعل محرّرك يطابق: ضع نهاية السطر الافتراضية LF في محرّرك (مثلًا `"files.eol": "\n"` في VS Code)، فتولد الملفات الجديدة صحيحة.

## أوامر جاهزة (Commands)

```bash
# Personal conversion behavior
git config --global core.autocrlf true    # Windows
git config --global core.autocrlf input   # Linux / macOS

# Which ending checkout writes when conversion is on
git config --global core.eol lf

# Inspect stored vs working-tree endings
git ls-files --eol

# Which rule applies to one file
git check-attr text eol -- script.sh

# Re-apply ending rules to tracked files
git add --renormalize .
```

## أخطاء شائعة (Common Mistakes)

- **تغيير `core.autocrlf` وتوقّع أن يصلح History نفسه:** الإعداد يؤثر فقط في التحويلات المستقبلية. ملفات CRLF المُسلَّمة أصلًا تحتاج `.gitattributes` زائد `git add --renormalize .`.
- **ضبط `core.autocrlf false` على Windows في فريق مختلط:** عندها يدخل CRLF الـRepository، ويرى زملاء Linux Diffs للملف كله.
- **فرض `eol=lf` على كل شيء بما فيه `.bat`:** ملفات Batch بـLF قد تسيء التصرف في بعض سياقات Windows؛ أعطِ `*.bat` و`*.cmd` و`*.ps1` القيمة `eol=crlf`.
- **ترك المحرّر يقاتل Git:** إذا حفظ المحرّر CRLF بينما تطالب السمات بـLF، فكل حفظ ينتج تحذيرًا وحالة (Status) صاخبة. وائِم إعداد المحرّر.
- **عمل Commit لإعادة التطبيع مع عمل ميزة (Feature):** Diff المسافات الضخم يدفن التغيير الحقيقي. اعمل له Commit منفصلًا دائمًا.
- **معاملة الملفات الثنائية (Binary) كنصية:** التحويل يفسد الثنائيات. علّمها `binary` في `.gitattributes` (الدرس السابق) أو اعتمد على كشف `text=auto`.

## تمرين (Exercise)

1. في مشروع تجريبي، أنشئ ملفًا بنهايات CRLF (على Linux/macOS: `printf 'a\r\nb\r\n' > legacy.txt`) واعمل له Commit قبل إضافة أي قواعد. تحقق بـ`git ls-files --eol`.
2. أضف `.gitattributes` فيه `*.txt text eol=lf`، وشغّل `git add --renormalize .`، ولاحظ `legacy.txt` يصبح معدّلًا.
3. اعمل Commit لإعادة التطبيع منفصلًا وشغّل `git ls-files --eol` مجددًا؛ يجب أن يقرأ عمود الـIndex الآن `i/lf`.
4. تحقق من قيمة `core.autocrlf` على جهازك واضبطها على القيمة الموصى بها لنظام تشغيلك.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-config (`core.autocrlf`, `core.eol`)](https://git-scm.com/docs/git-config)
- [Git documentation: gitattributes (`text`, `eol`)](https://git-scm.com/docs/gitattributes)
- [GitHub Docs: Configuring Git to handle line endings](https://docs.github.com/en/get-started/git-basics/configuring-git-to-handle-line-endings)

---

[السابق: File Attributes — `.gitattributes`](55-file-attributes.md) · [فهرس مسار Git](README.md) · [التالي: Git Hooks](57-git-hooks.md)
