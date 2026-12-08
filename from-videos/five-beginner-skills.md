<div align="center">

**العربية** &nbsp;·&nbsp; [English](five-beginner-skills.en.md)

</div>

<div dir="rtl">

# ٥ سكلز يبدأ بها كل مبتدئ

سكلز ذكرتها في فيديوهاتي. صنعها أشخاص آخرون، والروابط تذهب إلى صفحاتهم الأصلية.

> اقرأ ملف <span dir="ltr"><code>SKILL.md</code></span> قبل أن تنصّب أي سكل، ونصّب فقط ما تثق به. Claude Code يحتاج خطة Pro أو أعلى.

## ١. Humanizer

يعيد كتابة نصّك حتى لا يبدو مكتوباً بالذكاء الاصطناعي.

**الرابط:** <span dir="ltr">[github.com/blader/humanizer](https://github.com/blader/humanizer)</span>، من blader<br>
**النجوم:** ٧٨ ألف<br>
**الرخصة:** MIT<br>
**يعمل في:** Claude Code، وتطبيق كلود

**التنصيب:** اكتب داخل Claude Code:

</div>

```
/plugin marketplace add blader/humanizer
/plugin install humanizer@humanizer
```

<div dir="rtl">

**في تطبيق كلود:** طريقة صاحب السكل: من صفحة المستودع اضغط <span dir="ltr">Code › Download ZIP</span>، ثم ارفع الملف من <span dir="ltr">Customize › Skills</span>.

**جرّب:** <span dir="ltr"><code>/humanizer</code></span> ثم الصق نصّك

> مبني على أنماط الكتابة الإنجليزية، ولم نجرّبه على العربية بعد.

## ٢. Skill Creator

يحوّل أي شغل تكرره إلى سكل جاهز، فلا تشرحه لكلود مرة ثانية.

**الرابط:** <span dir="ltr">[github.com/anthropics/skills](https://github.com/anthropics/skills)</span>، من Anthropic<br>
**النجوم:** ٢٠٥ ألف<br>
**الرخصة:** لكل سكل رخصته داخل مجلده<br>
**يعمل في:** Claude Code، وتطبيق كلود

**التنصيب:** اكتب داخل Claude Code:

</div>

```
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

<div dir="rtl">

**في تطبيق كلود:** موجود في تطبيق كلود. بعد ما تنتهي من شغلة وتعجبك النتيجة، اطلب منه أن يحوّلها إلى سكل.

**جرّب:** «حوّل هذه المحادثة إلى سكل»

## ٣. Excel

أعطه أرقامك، فيرجع لك ملف Excel حقيقي بالجداول والمعادلات.

**الرابط:** <span dir="ltr">[support.claude.com/en/articles/12512180-using-skills-in-claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude)</span>، من Anthropic<br>
**يعمل في:** Claude Code، وتطبيق كلود

**التنصيب:** اكتب داخل Claude Code:

</div>

```
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
```

<div dir="rtl">

**في تطبيق كلود:** موجود في تطبيق كلود. فعّل <span dir="ltr">Code execution and file creation</span> من <span dir="ltr">Settings › Capabilities</span>، ثم اطلب الملف.

**جرّب:** «اصنع لي جدول Excel لمصاريف الشهر مع المعادلات»

## ٤. Caveman

يجعل كلود يجاوب بكلام قليل جداً، فيكفيك استخدامك مدة أطول.

**الرابط:** <span dir="ltr">[github.com/JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)</span>، من Julius Brussee<br>
**النجوم:** ١٢٥ ألف<br>
**الرخصة:** Apache-2.0<br>
**يعمل في:** Claude Code

**التنصيب:** اكتب داخل Claude Code:

</div>

```
/plugin marketplace add JuliusBrussee/caveman
/plugin install caveman@caveman
```

<div dir="rtl">

**جرّب:** <span dir="ltr"><code>/caveman</code></span> ثم اسأل سؤالك

> مصمّم على الجمل الإنجليزية القصيرة.

## ٥. PowerPoint

يصنع عرض PowerPoint كاملاً، ملفاً جاهزاً للتنزيل. ومعه أيضاً Word و PDF.

**الرابط:** <span dir="ltr">[support.claude.com/en/articles/12512180-using-skills-in-claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude)</span>، من Anthropic<br>
**يعمل في:** Claude Code، وتطبيق كلود

**التنصيب:** اكتب داخل Claude Code:

</div>

```
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
```

<div dir="rtl">

هو نفس أمر Excel، فإذا نصّبته مرة يكفي.

**في تطبيق كلود:** موجود في تطبيق كلود، بنفس إعداد Excel.

**جرّب:** «اصنع لي عرضاً من عشر شرائح عن مشروعي»

---

عدد النجوم كما كان في ٨ ديسمبر ٢٠٢٦. [ارجع إلى الصفحة الرئيسية](../README.md#سكلز-من-فيديوهاتي)

</div>
