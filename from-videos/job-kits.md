<div align="center">

**العربية** &nbsp;·&nbsp; [English](job-kits.en.md)

</div>

<div dir="rtl">

# سكلز جاهزة للمحاسبين والمحامين وأطباء الأسنان

سكلز ذكرتها في فيديوهاتي. صنعها أشخاص آخرون، والروابط تذهب إلى صفحاتهم الأصلية.

> اقرأ ملف <span dir="ltr"><code>SKILL.md</code></span> قبل أن تنصّب أي سكل، ونصّب فقط ما تثق به. Claude Code يحتاج خطة Pro أو أعلى.

## ١. Knowledge Work Plugins

إضافات رسمية للشغل المكتبي: المحاسبة (finance)، القانون (legal)، التسويق (marketing)، والمشاريع الصغيرة (small-business).

**الرابط:** <span dir="ltr">[github.com/anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)</span>، من Anthropic<br>
**النجوم:** ٣٧ ألف<br>
**الرخصة:** Apache-2.0<br>
**يعمل في:** Claude Cowork، و Claude Code

**التنصيب:** اكتب داخل Claude Code:

</div>

```
/plugin marketplace add anthropics/knowledge-work-plugins
/plugin install finance@knowledge-work-plugins
```

<div dir="rtl">

بدّل <span dir="ltr"><code>finance</code></span> بـ <span dir="ltr"><code>legal</code></span> أو <span dir="ltr"><code>marketing</code></span> أو <span dir="ltr"><code>small-business</code></span>.

**في تطبيق كلود:** في Claude Cowork: ثبّتها من <span dir="ltr">claude.com/plugins</span>.

**تحتاج:** خطة كلود مدفوعة.

**جرّب:** «طابق كشف البنك مع دفتر الحسابات لهذا الشهر»

> النتائج مسودات يراجعها مختص قبل اعتمادها.

## ٢. Claude for Legal

إضافات للمحامين: مراجعة العقود بنداً بنداً، والخصوصية، وقانون الشركات.

**الرابط:** <span dir="ltr">[github.com/anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal)</span>، من Anthropic<br>
**النجوم:** ١٠ ألف<br>
**الرخصة:** Apache-2.0<br>
**يعمل في:** Claude Cowork، و Claude Code

**التنصيب:** اكتب داخل Claude Code:

</div>

```
/plugin marketplace add anthropics/claude-for-legal
/plugin install commercial-legal@claude-for-legal
```

<div dir="rtl">

**تحتاج:** خطة كلود مدفوعة.

**جرّب:** «راجع هذا العقد وعلّم البنود الخطرة»

> مبنية على القانون الأمريكي والبريطاني، ولا تعرف قوانين الدول العربية. كل نتيجة يراجعها محامٍ.

## ٣. Dental AI Skills

سكلز لأطباء الأسنان: نقد الأبحاث، مراجعة الأدلة السريرية، وصناعة المحتوى.

**الرابط:** <span dir="ltr">[github.com/Tuminha/dental-ai-skills](https://github.com/Tuminha/dental-ai-skills)</span>، من Tuminha<br>
**النجوم:** ٩<br>
**الرخصة:** MIT<br>
**يعمل في:** Claude Code، وتطبيق كلود

**التنصيب:** اكتب في الطرفية (Terminal):

</div>

```
git clone https://github.com/Tuminha/dental-ai-skills.git
cp -r dental-ai-skills/research-critic ~/.claude/skills/
```

<div dir="rtl">

انسخ أي سكل آخر من المجلد بنفس الطريقة. القائمة في صفحة المستودع.

**في تطبيق كلود:** صاحب السكلز يشرح طريقة تطبيق كلود في صفحته (Option A).

**جرّب:** «انقد هذه الدراسة وقل لي نقاط ضعفها»

> مستودع صغير من شخص واحد (٩ نجوم). وليس نصيحة طبية.

---

عدد النجوم كما كان في ٨ ديسمبر ٢٠٢٦. [ارجع إلى الصفحة الرئيسية](../README.md#سكلز-من-فيديوهاتي)

</div>
