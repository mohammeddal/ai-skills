#!/usr/bin/env python3
"""Builds the "skills from my videos" pages and the table on both front pages.

    python3 tools/video_pages.py

Writes from-videos/<page>.md (Arabic) and from-videos/<page>.en.md (English), and
replaces the block between <!-- videos:start --> and <!-- videos:end --> in
README.md and README.en.md. Edit the PAGES list below, then run it again.

These are other people's skills: the pages link to their own repos and repeat
their own install commands. Nothing of theirs is copied here.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "from-videos"
STARS_DATE_AR = "٨ ديسمبر ٢٠٢٦"
STARS_DATE_EN = "8 Dec 2026"

AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def ar(n):
    return str(n).translate(AR_DIGITS)


def stars_ar(n):
    if n >= 10000:
        return f"{ar(n // 1000)} ألف"
    if n >= 1000:
        return f"{ar(n // 1000)}٫{ar(n % 1000 // 100)} ألف"
    return ar(n)


def stars_en(n):
    if n >= 10000:
        return f"{n // 1000}k"
    if n >= 1000:
        return f"{n // 1000}.{n % 1000 // 100}k"
    return str(n)


# ---------------------------------------------------------------------------
# Each skill:
#   name, by, repo (owner/name or a full URL), stars (int or None), licence
#   what_ar / what_en        one line: what it does
#   where_ar / where_en      where it works
#   cc        commands typed INSIDE Claude Code (slash commands)
#   term      commands typed in the Terminal
#   cc_after_ar/en           a line shown after the commands (optional)
#   app_ar / app_en          the Claude app route (optional)
#   needs_ar / needs_en      what else it needs (optional)
#   try_ar / try_en          something to ask
#   steps_ar / steps_en      a workflow: its steps in order (tool + prompt each);
#                            repo, stars, licence and install may then be left out
#   note_ar / note_en        a caution (optional)
# ---------------------------------------------------------------------------

CC_ONLY_AR, CC_ONLY_EN = "Claude Code", "Claude Code"
CC_APP_AR, CC_APP_EN = "Claude Code، وتطبيق كلود", "Claude Code and the Claude app"

PAGES = [
  {
    "slug": "five-beginner-skills",
    "title_ar": "٥ سكلز يبدأ بها كل مبتدئ",
    "title_en": "5 skills every beginner should start with",
    "list_ar": "Humanizer، Skill Creator، Excel، Caveman، PowerPoint",
    "list_en": "Humanizer, Skill Creator, Excel, Caveman, PowerPoint",
    "skills": [
      dict(name="Humanizer", by="blader", repo="blader/humanizer", stars=78329, licence="MIT",
           what_ar="يعيد كتابة نصّك حتى لا يبدو مكتوباً بالذكاء الاصطناعي.",
           what_en="Rewrites your text so it doesn't read as AI-written.",
           where_ar=CC_APP_AR, where_en=CC_APP_EN,
           cc=["/plugin marketplace add blader/humanizer", "/plugin install humanizer@humanizer"],
           app_ar="طريقة صاحب السكل: من صفحة المستودع اضغط <span dir=\"ltr\">Code › Download ZIP</span>، ثم ارفع الملف من <span dir=\"ltr\">Customize › Skills</span>.",
           app_en="The maker's way: on the repo page press Code › Download ZIP, then upload the file in Customize › Skills.",
           try_ar="<span dir=\"ltr\"><code>/humanizer</code></span> ثم الصق نصّك",
           try_en="`/humanizer`, then paste your text",
           note_ar="مبني على أنماط الكتابة الإنجليزية، ولم نجرّبه على العربية بعد.",
           note_en="Built on English writing patterns; not tried on Arabic yet."),
      dict(name="Skill Creator", by="Anthropic", repo="anthropics/skills", stars=205819,
           licence="لكل سكل رخصته داخل مجلده|Each skill carries its own licence in its folder",
           what_ar="يحوّل أي شغل تكرره إلى سكل جاهز، فلا تشرحه لكلود مرة ثانية.",
           what_en="Turns any job you repeat into a ready skill, so you never explain it to Claude again.",
           where_ar=CC_APP_AR, where_en=CC_APP_EN,
           cc=["/plugin marketplace add anthropics/skills", "/plugin install example-skills@anthropic-agent-skills"],
           app_ar="موجود في تطبيق كلود. بعد ما تنتهي من شغلة وتعجبك النتيجة، اطلب منه أن يحوّلها إلى سكل.",
           app_en="Already in the Claude app. When you finish a job and like the result, ask Claude to turn it into a skill.",
           try_ar="«حوّل هذه المحادثة إلى سكل»",
           try_en="\"Turn this chat into a skill\""),
      dict(name="Excel", by="Anthropic", repo="https://support.claude.com/en/articles/12512180-using-skills-in-claude", stars=None, licence=None,
           what_ar="أعطه أرقامك، فيرجع لك ملف Excel حقيقي بالجداول والمعادلات.",
           what_en="Give it your numbers and it hands back a real Excel file, with tables and formulas.",
           where_ar=CC_APP_AR, where_en=CC_APP_EN,
           cc=["/plugin marketplace add anthropics/skills", "/plugin install document-skills@anthropic-agent-skills"],
           app_ar="موجود في تطبيق كلود. فعّل <span dir=\"ltr\">Code execution and file creation</span> من <span dir=\"ltr\">Settings › Capabilities</span>، ثم اطلب الملف.",
           app_en="Already in the Claude app. Turn on \"Code execution and file creation\" in Settings › Capabilities, then ask for the file.",
           try_ar="«اصنع لي جدول Excel لمصاريف الشهر مع المعادلات»",
           try_en="\"Make me an Excel sheet of this month's expenses, with formulas\""),
      dict(name="Caveman", by="Julius Brussee", repo="JuliusBrussee/caveman", stars=125592, licence="Apache-2.0",
           what_ar="يجعل كلود يجاوب بكلام قليل جداً، فيكفيك استخدامك مدة أطول.",
           what_en="Makes Claude answer in very few words, so your usage lasts longer.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add JuliusBrussee/caveman", "/plugin install caveman@caveman"],
           try_ar="<span dir=\"ltr\"><code>/caveman</code></span> ثم اسأل سؤالك",
           try_en="`/caveman`, then ask your question",
           note_ar="مصمّم على الجمل الإنجليزية القصيرة.",
           note_en="Designed around short English phrasing."),
      dict(name="PowerPoint", by="Anthropic", repo="https://support.claude.com/en/articles/12512180-using-skills-in-claude", stars=None, licence=None,
           what_ar="يصنع عرض PowerPoint كاملاً، ملفاً جاهزاً للتنزيل. ومعه أيضاً Word و PDF.",
           what_en="Makes a full PowerPoint deck as a ready file to download. Word and PDF come with it too.",
           where_ar=CC_APP_AR, where_en=CC_APP_EN,
           cc=["/plugin marketplace add anthropics/skills", "/plugin install document-skills@anthropic-agent-skills"],
           cc_after_ar="هو نفس أمر Excel، فإذا نصّبته مرة يكفي.",
           cc_after_en="It's the same command as Excel, so once is enough.",
           app_ar="موجود في تطبيق كلود، بنفس إعداد Excel.",
           app_en="Already in the Claude app, with the same setting as Excel.",
           try_ar="«اصنع لي عرضاً من عشر شرائح عن مشروعي»",
           try_en="\"Make me a ten-slide deck about my project\""),
    ],
  },
  {
    "slug": "video-skills",
    "title_ar": "٣ سكلز للمونتاج بكلود",
    "title_en": "3 skills to make videos with Claude",
    "list_ar": "Bang Motion، Vox Explainer، Claude Drawing",
    "list_en": "Bang Motion, Vox Explainer, Claude Drawing",
    "skills": [
      dict(name="Bang Motion", by="Bang Tutorial", repo="bangtutorial/bang-motion", stars=3607, licence="MIT",
           what_ar="يصنع مقدمات وموشن كرافك للفيديو داخل المتصفح.",
           what_en="Makes video openers and motion graphics in the browser.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add bangtutorial/bang-motion", "/plugin install bang-motion@bang-motion"],
           needs_ar="لتصدير الفيديو MP4 تحتاج Node و ffmpeg على جهازك.",
           needs_en="To export an MP4 you need Node and ffmpeg on your computer.",
           try_ar="«اصنع لي مقدمة خمس ثوانٍ لقناتي»",
           try_en="\"Make me a five-second opener for my channel\"",
           note_ar="للكتابة العربية: اطلب أن تتحرك الكلمة كاملة، لا حرفاً حرفاً، حتى تبقى الحروف متصلة.",
           note_en="For Arabic text: ask it to animate whole words, never letter by letter, so the letters stay joined."),
      dict(name="Vox Explainer", by="CK42BB", repo="CK42BB/vox-explainer-skill", stars=416, licence="MIT",
           what_ar="يحوّل أي موضوع إلى فيديو شرح بأسلوب Vox: نص، صوت، صور، حركة، وموسيقى.",
           what_en="Turns any topic into a Vox-style explainer video: script, voice, images, motion and music.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["git clone https://github.com/CK42BB/vox-explainer-skill ~/.claude/skills/vox-explainer"],
           needs_ar="مفتاح من Atlas Cloud، يُدفع حسب الاستعمال. صاحب السكل يقدّر الكلفة بين ٣ و٨ دولارات لكل فيديو مدته دقيقة (أسعار يوليو ٢٠٢٦). وتحتاج ffmpeg على جهازك.",
           needs_en="An Atlas Cloud key, paid per use. The maker estimates $3 to $8 per one-minute film (July 2026 prices). You also need ffmpeg on your computer.",
           try_ar="«اصنع فيديو شرح عن تاريخ القهوة»",
           try_en="\"Make an explainer video about the history of coffee\"",
           note_ar="أمر التنصيب في صفحة السكل فيه كلمة YOURUSER. الأمر الصحيح هو الذي هنا. ولم نتأكد بعد أن صوته يتكلم العربية.",
           note_en="The install line on the skill's page says YOURUSER; the right one is the line here. We haven't checked whether its voice speaks Arabic."),
      dict(name="Claude Drawing", by="cloveric", repo="cloveric/claude-drawing-skill", stars=603, licence="MIT",
           what_ar="يجعل كلود يرسم لوحات بالكود، بـ ٨٣ أسلوباً من الحبر إلى الألوان المائية.",
           what_en="Makes Claude paint pictures with code, in 83 styles from ink wash to watercolour.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["git clone https://github.com/cloveric/claude-drawing-skill.git ~/.claude/skills/claude-drawing",
                 "pip install -r ~/.claude/skills/claude-drawing/requirements.txt"],
           needs_ar="Python على جهازك.", needs_en="Python on your computer.",
           try_ar="«ارسم لي منظر غروب بأسلوب الألوان المائية»",
           try_en="\"Paint me a sunset in watercolour style\""),
    ],
  },
  {
    "slug": "eli5",
    "title_ar": "اشرح لي كأني طفل (ELI5)",
    "title_en": "Explain it like I'm five (ELI5)",
    "list_ar": "ELI5", "list_en": "ELI5",
    "skills": [
      dict(name="ELI5", by="Claude community plugins", repo="anthropics/claude-plugins-community", stars=4999, licence="Apache-2.0",
           what_ar="يشرح أي موضوع في صفحة صور كبيرة وكلام قليل.",
           what_en="Explains any topic as one page of big pictures and few words.",
           where_ar="Claude Code، و Claude Cowork", where_en="Claude Code and Claude Cowork",
           cc=["/plugin marketplace add anthropics/claude-plugins-community", "/plugin install eli5@claude-community"],
           try_ar="<span dir=\"ltr\"><code>/eli5</code></span> كيف يعمل الإنترنت",
           try_en="`/eli5 how the internet works`",
           note_ar="أنثروبيك ستغلق قائمة الإضافات هذه، فقد يتوقف الأمر. إذا توقف، ابحث عن ELI5 في <span dir=\"ltr\">claude.com/plugins</span>. ولم نجرّب الشرح بالعربية بعد.",
           note_en="Anthropic is retiring this plugin list, so these commands may stop working. If they do, look for ELI5 at claude.com/plugins. Not tried in Arabic yet."),
    ],
  },
  {
    "slug": "hairline",
    "title_ar": "رسومات تتبع الماوس (Hairline)",
    "title_en": "Drawings that follow your mouse (Hairline)",
    "list_ar": "Hairline", "list_en": "Hairline",
    "skills": [
      dict(name="Hairline", by="Lucas Markes", repo="lucasmarkes/hairline", stars=4680, licence="MIT",
           what_ar="يرسم شخصيات من خطوط تتحرك مع مؤشر الماوس، في ملف HTML واحد تضيفه لموقعك.",
           what_en="Draws line figures that move with your mouse pointer, as one HTML file you can add to your site.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["npx skills add lucasmarkes/hairline"],
           needs_ar="Node على جهازك.", needs_en="Node on your computer.",
           try_ar="«ارسم لي شخصية Hairline لقطة تلاحق الماوس»",
           try_en="\"Draw me a Hairline figure of a cat chasing the mouse\""),
    ],
  },
  {
    "slug": "watch",
    "title_ar": "كلود يشاهد أي فيديو (/watch)",
    "title_en": "Claude watches any video (/watch)",
    "list_ar": "/watch", "list_en": "/watch",
    "skills": [
      dict(name="/watch (claude-video)", by="bradautomates", repo="bradautomates/claude-video", stars=23099, licence="MIT",
           what_ar="كلود يشاهد فيديو يوتيوب أو محاضرة، ثم يجاوبك عنها.",
           what_en="Claude watches a YouTube video or a lecture, then answers your questions about it.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add bradautomates/claude-video", "/plugin install watch@claude-video"],
           needs_ar="Python 3.10 أو أحدث، و ffmpeg، و yt-dlp. على الماك: <span dir=\"ltr\"><code>brew install python ffmpeg yt-dlp</code></span>",
           needs_en="Python 3.10 or newer, ffmpeg and yt-dlp. On a Mac: `brew install python ffmpeg yt-dlp`",
           try_ar="<span dir=\"ltr\"><code>/watch</code></span> ثم رابط الفيديو، و«لخّص لي أهم النقاط»",
           try_en="`/watch` with the video link, then \"summarise the main points\"",
           note_ar="استعمله مع فيديوهاتك، أو فيديوهات يُسمح بتنزيلها.",
           note_en="Use it on your own videos, or videos you're allowed to download."),
    ],
  },
  {
    "slug": "job-kits",
    "title_ar": "سكلز جاهزة للمحاسبين والمحامين وأطباء الأسنان",
    "title_en": "Ready skills for accountants, lawyers and dentists",
    "list_ar": "إضافات أنثروبيك للشغل، Claude for Legal، Dental AI Skills",
    "list_en": "Anthropic's work plugins, Claude for Legal, Dental AI Skills",
    "skills": [
      dict(name="Knowledge Work Plugins", by="Anthropic", repo="anthropics/knowledge-work-plugins", stars=37739, licence="Apache-2.0",
           what_ar="إضافات رسمية للشغل المكتبي: المحاسبة (finance)، القانون (legal)، التسويق (marketing)، والمشاريع الصغيرة (small-business).",
           what_en="Official plugins for office work: accounting (finance), law (legal), marketing, and small businesses (small-business).",
           where_ar="Claude Cowork، و Claude Code", where_en="Claude Cowork and Claude Code",
           cc=["/plugin marketplace add anthropics/knowledge-work-plugins", "/plugin install finance@knowledge-work-plugins"],
           cc_after_ar="بدّل <span dir=\"ltr\"><code>finance</code></span> بـ <span dir=\"ltr\"><code>legal</code></span> أو <span dir=\"ltr\"><code>marketing</code></span> أو <span dir=\"ltr\"><code>small-business</code></span>.",
           cc_after_en="Swap `finance` for `legal`, `marketing` or `small-business`.",
           app_ar="في Claude Cowork: ثبّتها من <span dir=\"ltr\">claude.com/plugins</span>.",
           app_en="In Claude Cowork: install them from claude.com/plugins.",
           needs_ar="خطة كلود مدفوعة.", needs_en="A paid Claude plan.",
           try_ar="«طابق كشف البنك مع دفتر الحسابات لهذا الشهر»",
           try_en="\"Reconcile this month's bank statement with the ledger\"",
           note_ar="النتائج مسودات يراجعها مختص قبل اعتمادها.",
           note_en="The results are drafts for a professional to review."),
      dict(name="Claude for Legal", by="Anthropic", repo="anthropics/claude-for-legal", stars=10202, licence="Apache-2.0",
           what_ar="إضافات للمحامين: مراجعة العقود بنداً بنداً، والخصوصية، وقانون الشركات.",
           what_en="Plugins for lawyers: contract review clause by clause, privacy and corporate law.",
           where_ar="Claude Cowork، و Claude Code", where_en="Claude Cowork and Claude Code",
           cc=["/plugin marketplace add anthropics/claude-for-legal", "/plugin install commercial-legal@claude-for-legal"],
           needs_ar="خطة كلود مدفوعة.", needs_en="A paid Claude plan.",
           try_ar="«راجع هذا العقد وعلّم البنود الخطرة»",
           try_en="\"Review this contract and flag the risky clauses\"",
           note_ar="مبنية على القانون الأمريكي والبريطاني، ولا تعرف قوانين الدول العربية. كل نتيجة يراجعها محامٍ.",
           note_en="Built around US and UK law; it doesn't know Arab countries' laws. A lawyer reviews every result."),
      dict(name="Dental AI Skills", by="Tuminha", repo="Tuminha/dental-ai-skills", stars=9, licence="MIT",
           what_ar="سكلز لأطباء الأسنان: نقد الأبحاث، مراجعة الأدلة السريرية، وصناعة المحتوى.",
           what_en="Skills for dentists: research critique, clinical evidence review and content creation.",
           where_ar=CC_APP_AR, where_en=CC_APP_EN,
           term=["git clone https://github.com/Tuminha/dental-ai-skills.git",
                 "cp -r dental-ai-skills/research-critic ~/.claude/skills/"],
           cc_after_ar="انسخ أي سكل آخر من المجلد بنفس الطريقة. القائمة في صفحة المستودع.",
           cc_after_en="Copy any other skill from the folder the same way; the list is on the repo page.",
           app_ar="صاحب السكلز يشرح طريقة تطبيق كلود في صفحته (Option A).",
           app_en="The maker explains the Claude app way on the repo page (Option A).",
           try_ar="«انقد هذه الدراسة وقل لي نقاط ضعفها»",
           try_en="\"Critique this study and tell me its weak points\"",
           note_ar="مستودع صغير من شخص واحد (٩ نجوم). وليس نصيحة طبية.",
           note_en="A small repo by one person (9 stars). Not medical advice."),
    ],
  },
  {
    "slug": "older-reels",
    "title_ar": "من فيديوهات سابقة",
    "title_en": "From earlier videos",
    "list_ar": "Roast Room، Claude Code Game Studios، rea-video",
    "list_en": "Roast Room, Claude Code Game Studios, rea-video",
    "skills": [
      dict(name="Roast Room", by="Nate Herk", repo="nateherkai/roast-room", stars=2413,
           licence="لا تذكرها صفحة المستودع|Not stated on the repo page",
           what_ar="مجلس مستشارين بالذكاء الاصطناعي يناقش قرار مشروعك، ثم يعطيك حكماً وتقريراً.",
           what_en="A council of AI advisors argues over your business decision, then gives you a verdict and a report.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["git clone https://github.com/nateherkai/roast-room.git", "cd roast-room", "claude"],
           cc_after_ar="ثم اكتب داخل Claude Code <span dir=\"ltr\"><code>/roast-room</code></span> وبعده قرارك.",
           cc_after_en="Then type `/roast-room` inside Claude Code, followed by your decision.",
           needs_ar="Node 20 أو أحدث.", needs_en="Node 20 or newer.",
           try_ar="<span dir=\"ltr\"><code>/roast-room</code></span> هل أفتح فرعاً ثانياً لمطعمي؟",
           try_en="`/roast-room Should I open a second branch of my restaurant?`",
           note_ar="المستشارون يقلّدون أسلوب أشخاص معروفين، وليسوا هم.",
           note_en="The advisors imitate well-known people's public styles; they are not those people."),
      dict(name="Claude Code Game Studios", by="Donchitos", repo="Donchitos/Claude-Code-Game-Studios", stars=42585, licence="MIT",
           what_ar="يحوّل Claude Code إلى استوديو ألعاب كامل: صف اللعبة التي تريدها ويبدأ العمل.",
           what_en="Turns Claude Code into a full game studio: describe the game you want and it gets to work.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["git clone https://github.com/Donchitos/Claude-Code-Game-Studios.git my-game", "cd my-game", "claude"],
           try_ar="«اصنع لي لعبة بسيطة يقفز فيها قط فوق الصناديق»",
           try_en="\"Make me a simple game where a cat jumps over boxes\""),
      dict(name="rea-video", by="JuneYaooo", repo="JuneYaooo/rea-video", stars=17189, licence="Apache-2.0",
           what_ar="يفكّك أي فيديو لقطة لقطة، ويشرح لك كيف تعيد صنعه.",
           what_en="Breaks any video down shot by shot and explains how to remake it.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add JuneYaooo/rea-video", "/plugin install rea-video@rea-video"],
           try_ar="«فكّك لي هذا الفيديو واشرح كيف أعيد صنعه» مع رابط الفيديو",
           try_en="\"Break this video down and tell me how to remake it\", with the video link",
           note_ar="لا يقرأ الكتابة أو الكلام العربي بنفسه، فاطلب من كلود أن يراجع النتيجة.",
           note_en="It can't read Arabic text or speech by itself, so ask Claude to review the result."),
    ],
  },
  {
    "slug": "more-skills",
    "title_ar": "سكلز أخرى تستحق التجربة",
    "title_en": "More skills worth trying",
    "list_ar": "/court، Taste Skill، Impeccable، Ponytail، Graphify وغيرها",
    "list_en": "/court, Taste Skill, Impeccable, Ponytail, Graphify and more",
    "skills": [
      dict(name="/court", by="Alex Chen (@nocodealex)", repo="alexyc9381/court-skill", stars=505, licence="MIT",
           what_ar="يضع فكرتك أمام هيئة من ١٢ محلّفاً من كلود، ثم يصدر حكماً وشروطاً لقبولها.",
           what_en="Puts your idea on trial before a jury of 12 Claudes, then gives a verdict and the conditions to pass.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add alexyc9381/court-skill", "/plugin install court-skill@court-skill"],
           try_ar="<span dir=\"ltr\"><code>/court</code></span> أريد أن أترك وظيفتي وأفتح مقهى",
           try_en="`/court I want to quit my job and open a café`",
           note_ar="المحاكمة الكاملة تشغّل نحو ١٧ وكيلاً، وكلها من استخدامك. صفحة الحكم بالإنجليزية.",
           note_en="A full trial runs about 17 sub-agents, all from your usage. The verdict page is in English."),
      dict(name="Taste Skill", by="Leonxlnx", repo="Leonxlnx/taste-skill", stars=127084, licence="MIT",
           what_ar="يعطي كلود ذوقاً في التصميم، فتطلع صفحاتك أجمل وأقل شبهاً بصفحات الذكاء الاصطناعي.",
           what_en="Gives Claude design taste, so your pages look better and less AI-made.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add Leonxlnx/taste-skill", "/plugin install taste-skill@taste-skill"],
           try_ar="«صمّم لي صفحة هبوط لمقهى»", try_en="\"Design a landing page for a café\""),
      dict(name="Impeccable", by="Paul Bakaus", repo="pbakaus/impeccable", stars=123986, licence="Apache-2.0",
           what_ar="أوامر تصميم لكلود مثل polish و bolder و critique، لتحسين شكل الصفحة.",
           what_en="Design commands for Claude, such as polish, bolder and critique, to improve a page's look.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["npx impeccable install"],
           needs_ar="Node على جهازك.", needs_en="Node on your computer.",
           try_ar="«اجعل هذه الصفحة أجرأ» (bolder)", try_en="\"Make this page bolder\""),
      dict(name="Ponytail", by="Dietrich Gebert", repo="DietrichGebert/ponytail", stars=207115, licence="MIT",
           what_ar="يجعل Claude Code يكتب كوداً أقل وأبسط، فيوفّر من استخدامك.",
           what_en="Makes Claude Code write less, simpler code, which saves usage.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add DietrichGebert/ponytail", "/plugin install ponytail@ponytail"],
           try_ar="اشتغل كالمعتاد، وهو يعمل وحده", try_en="Work as usual; it works by itself"),
      dict(name="Graphify", by="Graphify Labs", repo="Graphify-Labs/graphify", stars=158500, licence="Apache-2.0",
           what_ar="يحوّل مشروعك إلى خريطة معلومات، فيقرأ كلود أقل ويستهلك أقل.",
           what_en="Turns your project into a knowledge map, so Claude reads less and uses less.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["uv tool install graphifyy", "graphify install"],
           needs_ar="uv أو pipx على جهازك.", needs_en="uv or pipx on your computer.",
           try_ar="<span dir=\"ltr\"><code>/graphify .</code></span> داخل مجلد مشروعك",
           try_en="`/graphify .` inside your project folder",
           note_ar="اسم الحزمة graphifyy بحرفَي y. الحزم الأخرى التي تشبه الاسم ليست منهم.",
           note_en="The package is graphifyy, with two y's. Look-alike packages aren't theirs."),
      dict(name="last30days", by="Matt Van Horn", repo="mvanhorn/last30days-skill", stars=82287, licence="MIT",
           what_ar="يبحث لك عمّا قيل عن أي موضوع في آخر ٣٠ يوماً: ريديت، إكس، يوتيوب، تيك توك وغيرها.",
           what_en="Researches what people said about any topic in the last 30 days: Reddit, X, YouTube, TikTok and more.",
           where_ar=CC_APP_AR, where_en=CC_APP_EN,
           cc=["/plugin marketplace add mvanhorn/last30days-skill", "/plugin install last30days@last30days-skill"],
           app_ar="نزّل ملف <span dir=\"ltr\">last30days.skill</span> من صفحة الإصدارات (Releases) وارفعه من <span dir=\"ltr\">Customize › Skills</span>.",
           app_en="Download last30days.skill from the repo's Releases page and upload it in Customize › Skills.",
           try_ar="«ماذا قال الناس عن Claude Code في آخر ٣٠ يوماً؟»",
           try_en="\"What did people say about Claude Code in the last 30 days?\"",
           note_ar="بعض المصادر تحتاج مفاتيح خاصة بها، والتفاصيل في صفحة المستودع.",
           note_en="Some sources need their own keys; see the repo page."),
      dict(name="Marketing Skills", by="Corey Haines", repo="coreyhaines31/marketingskills", stars=65178, licence="MIT",
           what_ar="سكلز تسويق: كتابة إعلانية، SEO، تحسين التحويل، والنمو.",
           what_en="Marketing skills: copywriting, SEO, conversion and growth.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add coreyhaines31/marketingskills", "/plugin install marketing-skills@marketingskills"],
           try_ar="«اكتب لي صفحة بيع لدورتي»", try_en="\"Write a sales page for my course\""),
      dict(name="Herk Edit Kit", by="Nate Herk", repo="nateherkai/herk-edit-kit", stars=3448,
           licence="لا تذكرها صفحة المستودع|Not stated on the repo page",
           what_ar="عدّة تجعل Claude Code يمنتج فيديوهاتك والريلز والشورتس.",
           what_en="A kit that makes Claude Code edit your videos, Reels and Shorts.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["git clone https://github.com/nateherkai/herk-edit-kit.git", "cd herk-edit-kit", "npm ci", "npm run setup"],
           needs_ar="Node 22 أو أحدث، و Git، و ffmpeg، وكروم. بعض الخدمات الإضافية تحتاج مفاتيح مدفوعة.",
           needs_en="Node 22 or newer, Git, ffmpeg and Chrome. Some optional services need paid keys.",
           try_ar="«منتج لي هذا الفيديو كريل مع كابشن»", try_en="\"Edit this video into a Reel with captions\""),
      dict(name="HyperFrames", by="HeyGen", repo="heygen-com/hyperframes", stars=97452, licence="Apache-2.0",
           what_ar="أداة من HeyGen: كلود يصنع فيديو موشن كرافك بالكود، أو يعدّل فيديوك.",
           what_en="HeyGen's tool: Claude makes motion-graphics video in code, or edits your footage.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add heygen-com/hyperframes", "/plugin install hyperframes@hyperframes"],
           try_ar="«اصنع لي فيديو ١٥ ثانية يعرض أرقام هذا الشهر»", try_en="\"Make a 15-second video showing this month's numbers\""),
      dict(name="Anatomy", by="wheresryan22", repo="wheresryan22/anatomy", stars=30847, licence="MIT",
           what_ar="يرسم أي جهاز أو آلة رسماً ثلاثي الأبعاد تفكّكه قطعة قطعة.",
           what_en="Draws any machine or object in 3D that you can take apart piece by piece.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["npx skills add wheresryan22/anatomy -g -a claude-code"],
           needs_ar="Node على جهازك.", needs_en="Node on your computer.",
           try_ar="«ارسم لي محرك سيارة وفكّكه»", try_en="\"Draw a car engine and take it apart\""),
      dict(name="MedSci Skills", by="Aperivue", repo="Aperivue/medsci-skills", stars=422, licence="MIT",
           what_ar="سكلز للبحث الطبي: تبحث عن المراجع في PubMed وتتأكد منها.",
           what_en="Skills for medical research: look up references in PubMed and check them.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add Aperivue/medsci-skills", "/plugin install medsci-literature@medsci-skills"],
           try_ar="«ابحث عن أحدث الدراسات عن … وتأكد من مراجعها»",
           try_en="\"Find the latest studies on … and check their references\"",
           note_ar="للبحث فقط، وليس للتشخيص أو العلاج.", note_en="For research only, not diagnosis or treatment."),
      dict(name="Scientific Agent Skills", by="K-Dense", repo="K-Dense-AI/scientific-agent-skills", stars=59967, licence="MIT",
           what_ar="مكتبة كبيرة من سكلز البحث العلمي.",
           what_en="A large library of science research skills.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["npx skills add K-Dense-AI/scientific-agent-skills"],
           needs_ar="Node على جهازك.", needs_en="Node on your computer.",
           try_ar="«حلّل لي هذه البيانات واكتب النتائج»", try_en="\"Analyse this data and write up the results\""),
      dict(name="PM Claude Skills", by="mohitagw15856", repo="mohitagw15856/pm-claude-skills", stars=1654, licence="MIT",
           what_ar="أكثر من ألف سكل مهني جاهز: خطط، تقارير، رسائل، وغيرها.",
           what_en="Over a thousand ready professional skills: plans, reports, messages and more.",
           where_ar=CC_APP_AR, where_en=CC_APP_EN,
           term=["npx pm-claude-skills add --agent claude"],
           app_ar="في صفحة كل سكل زر <span dir=\"ltr\">Add to Claude</span>: نزّل الملف وارفعه من <span dir=\"ltr\">Customize › Skills</span>.",
           app_en="Each skill's page has an \"Add to Claude\" button: download the file and upload it in Customize › Skills.",
           try_ar="«اكتب لي خطة مشروع لإطلاق متجر»", try_en="\"Write me a project plan to launch a shop\""),
      dict(name="Matt Pocock's skills (grill-me)", by="Matt Pocock", repo="mattpocock/skills", stars=342719, licence="MIT",
           what_ar="سكلز للمبرمجين، منها grill-me الذي يسألك عن خطتك قبل أن تبدأ.",
           what_en="Skills for developers, including grill-me, which questions your plan before you start.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin install mattpocock-skills@claude-plugins-official"],
           try_ar="«استعمل grill-me على خطتي»", try_en="\"Use grill-me on my plan\""),
      dict(name="Launch Your Agent", by="Anthropic", repo="anthropics/launch-your-agent", stars=1635, licence="Apache-2.0",
           what_ar="يأخذك من فكرة إلى وكيل ذكاء اصطناعي يعمل.",
           what_en="Takes you from an idea to a working AI agent.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["git clone https://github.com/anthropics/launch-your-agent.git", "cd launch-your-agent", "claude"],
           cc_after_ar="ثم اكتب داخل Claude Code <span dir=\"ltr\"><code>/launch-your-agent</code></span>.",
           cc_after_en="Then type `/launch-your-agent` inside Claude Code.",
           needs_ar="مفتاح Claude API من حسابك، يُدفع حسب الاستعمال.",
           needs_en="A Claude API key from your own account, paid per use.",
           try_ar="<span dir=\"ltr\"><code>/launch-your-agent</code></span>", try_en="`/launch-your-agent`",
           note_ar="أنثروبيك لا تحدّث هذا المستودع؛ هو مثال للتعلّم.",
           note_en="Anthropic doesn't maintain this repo; it's a reference to learn from."),
    ],
  },
]

# ---------------------------------------------------------------------------

def url(repo):
    return repo if repo.startswith("http") else f"https://github.com/{repo}"


def short(repo):
    return repo.replace("https://", "") if repo.startswith("http") else f"github.com/{repo}"


def lic(s, lang):
    if s is None:
        return None
    if "|" in s:
        a, e = s.split("|")
        return a if lang == "ar" else e
    return s


def code(lines):
    return "```\n" + "\n".join(lines) + "\n```"


def skill_ar(i, s):
    out = [f"## {ar(i)}. {s['name']}", "", s["what_ar"], ""]
    facts = []
    if s.get("repo"):
        facts.append(f"**الرابط:** <span dir=\"ltr\">[{short(s['repo'])}]({url(s['repo'])})</span>، من {s['by']}")
    if s.get("stars") is not None:
        facts.append(f"**النجوم:** {stars_ar(s['stars'])}")
    if lic(s.get("licence"), "ar"):
        facts.append(f"**الرخصة:** {lic(s['licence'], 'ar')}")
    if s.get("where_ar"):
        facts.append(f"**يعمل في:** {s['where_ar']}")
    if facts:
        out += ["<br>\n".join(facts), ""]
    if s.get("steps_ar"):
        out += ["**الخطوات:**", ""] + [f"{ar(k)}. {t}<br>" for k, t in enumerate(s["steps_ar"], 1)] + [""]
    if s.get("cc"):
        out += ["**التنصيب:** اكتب داخل Claude Code:", "", "</div>", "", code(s["cc"]), "", '<div dir="rtl">', ""]
    if s.get("term"):
        out += ["**التنصيب:** اكتب في الطرفية (Terminal):", "", "</div>", "", code(s["term"]), "", '<div dir="rtl">', ""]
    if s.get("cc_after_ar"):
        out += [s["cc_after_ar"], ""]
    if s.get("app_ar"):
        out += [f"**في تطبيق كلود:** {s['app_ar']}", ""]
    if s.get("needs_ar"):
        out += [f"**تحتاج:** {s['needs_ar']}", ""]
    if s.get("try_ar"):
        out += [f"**جرّب:** {s['try_ar']}", ""]
    if s.get("note_ar"):
        out += [f"> {s['note_ar']}", ""]
    return out


def skill_en(i, s):
    out = [f"## {i}. {s['name']}", "", s["what_en"], ""]
    facts = []
    if s.get("repo"):
        facts.append(f"**Link:** [{short(s['repo'])}]({url(s['repo'])}), by {s['by']}")
    if s.get("stars") is not None:
        facts.append(f"**Stars:** {stars_en(s['stars'])}")
    if lic(s.get("licence"), "en"):
        facts.append(f"**Licence:** {lic(s['licence'], 'en')}")
    if s.get("where_en"):
        facts.append(f"**Works in:** {s['where_en']}")
    if facts:
        out += ["<br>\n".join(facts), ""]
    if s.get("steps_en"):
        out += ["**Steps:**", ""] + [f"{k}. {t}" for k, t in enumerate(s["steps_en"], 1)] + [""]
    if s.get("cc"):
        out += ["**Install:** type inside Claude Code:", "", code(s["cc"]), ""]
    if s.get("term"):
        out += ["**Install:** type in the Terminal:", "", code(s["term"]), ""]
    if s.get("cc_after_en"):
        out += [s["cc_after_en"], ""]
    if s.get("app_en"):
        out += [f"**In the Claude app:** {s['app_en']}", ""]
    if s.get("needs_en"):
        out += [f"**You need:** {s['needs_en']}", ""]
    if s.get("try_en"):
        out += [f"**Try:** {s['try_en']}", ""]
    if s.get("note_en"):
        out += [f"> {s['note_en']}", ""]
    return out


def page_ar(p):
    out = ['<div align="center">', "", f"**العربية** &nbsp;·&nbsp; [English]({p['slug']}.en.md)", "", "</div>", "",
           '<div dir="rtl">', "", f"# {p['title_ar']}", "",
           "سكلز ذكرتها في فيديوهاتي. صنعها أشخاص آخرون، والروابط تذهب إلى صفحاتهم الأصلية.", "",
           "> اقرأ ملف <span dir=\"ltr\"><code>SKILL.md</code></span> قبل أن تنصّب أي سكل، ونصّب فقط ما تثق به. "
           "Claude Code يحتاج خطة Pro أو أعلى.", ""]
    for i, s in enumerate(p["skills"], 1):
        out += skill_ar(i, s)
    out += ["---", "", f"عدد النجوم كما كان في {STARS_DATE_AR}. [ارجع إلى الصفحة الرئيسية](../README.md#سكلز-من-فيديوهاتي)", "", "</div>", ""]
    return "\n".join(out)


def page_en(p):
    out = ['<div align="center">', "", f"[العربية]({p['slug']}.md) &nbsp;·&nbsp; **English**", "", "</div>", "",
           f"# {p['title_en']}", "",
           "Skills I mentioned in my videos. Other people made them; the links go to their own pages.", "",
           "> Read a skill's `SKILL.md` before you install it, and install only what you trust. "
           "Claude Code needs the Pro plan or higher.", ""]
    for i, s in enumerate(p["skills"], 1):
        out += skill_en(i, s)
    out += ["---", "", f"Star counts as of {STARS_DATE_EN}. [Back to the front page](../README.en.md#skills-from-my-videos)", ""]
    return "\n".join(out)


def table(lang):
    if lang == "ar":
        rows = ["| الفيديو | السكلز |", "|---|---|"]
        rows += [f"| [{p['title_ar']}](from-videos/{p['slug']}.md) | {p['list_ar']} |" for p in PAGES]
    else:
        rows = ["| Video | Skills |", "|---|---|"]
        rows += [f"| [{p['title_en']}](from-videos/{p['slug']}.en.md) | {p['list_en']} |" for p in PAGES]
    return "\n".join(rows)


def replace_block(path, block):
    s = path.read_text(encoding="utf-8")
    a, b = "<!-- videos:start -->", "<!-- videos:end -->"
    i, j = s.index(a) + len(a), s.index(b)
    path.write_text(s[:i] + "\n" + block + "\n" + s[j:], encoding="utf-8")


def site_data():
    """The same list, shaped for a website page."""
    import re
    def html(s):  # English fields use `code`; Arabic fields already hold <span>/<code>
        return re.sub(r"`([^`]+)`", r"<code>\1</code>", s) if s else s
    pages = []
    for p in PAGES:
        items = []
        for s in p["skills"]:
            d = {k: s.get(k) for k in ("name", "by", "stars", "cc", "term")}
            d["url"] = url(s["repo"]) if s.get("repo") else None
            d["short"] = short(s["repo"]) if s.get("repo") else None
            d["app"] = bool(s.get("app_ar"))
            d["code"] = bool(s.get("cc") or s.get("term"))
            for lang in ("ar", "en"):
                d[lang] = {k: html(s.get(f"{k}_{lang}")) for k in
                           ("what", "where", "cc_after", "app", "needs", "try", "note", "steps")}
                d[lang]["licence"] = lic(s.get("licence"), lang)
                d[lang]["stars"] = (stars_ar if lang == "ar" else stars_en)(s["stars"]) if s.get("stars") else None
            items.append(d)
        pages.append({"slug": p["slug"], "title_ar": p["title_ar"], "title_en": p["title_en"],
                      "list_ar": p["list_ar"], "list_en": p["list_en"], "skills": items})
    return {"stars_date_ar": STARS_DATE_AR, "stars_date_en": STARS_DATE_EN,
            "repo": "https://github.com/mohammeddal/ai-skills", "pages": pages}


def main():
    import sys, json
    if "--js" in sys.argv:  # python3 tools/video_pages.py --js <file>: window.SKILLS = {...}
        out = Path(sys.argv[sys.argv.index("--js") + 1])
        out.write_text("window.SKILLS = " + json.dumps(site_data(), ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
        print(f"wrote {out}")
        return
    OUT.mkdir(exist_ok=True)
    for p in PAGES:
        (OUT / f"{p['slug']}.md").write_text(page_ar(p), encoding="utf-8")
        (OUT / f"{p['slug']}.en.md").write_text(page_en(p), encoding="utf-8")
    replace_block(ROOT / "README.md", table("ar"))
    replace_block(ROOT / "README.en.md", table("en"))
    n = sum(len(p["skills"]) for p in PAGES)
    print(f"{len(PAGES)} pages, {n} skills")


if __name__ == "__main__":
    main()
