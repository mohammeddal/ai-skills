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
#   reel, tiles              for the website: see REELS and TILES below
# ---------------------------------------------------------------------------

CC_ONLY_AR, CC_ONLY_EN = "Claude Code", "Claude Code"
CC_APP_AR, CC_APP_EN = "Claude Code، وتطبيق كلود", "Claude Code and the Claude app"

# ---------------------------------------------------------------------------
# The website's /learn pages are built from this file.
#
#   REELS   every reel of mine the site links to: short code -> reel(...) (see reel() below).
#           The code is the part after instagram.com/reel/. Add a reel here when it is posted,
#           with its steps, prompts and links from the posted caption and pinned comment:
#           each one gets its own page, <site>/learn/reel/<slug>, to share with askers.
#   skill   reel="<code>"   the reel where I explain this skill. Only skills with a reel
#                           appear on the website (8 Dec 2026: nothing I haven't talked about).
#           tiles=[...]     the website tiles it sits under (ids from TILES below).
#   TILES   the "what do you want to do" tiles; GROUPS are their labelled rows.
#
# python3 tools/video_pages.py          writes the pages, the README tables and site/skills.json
# python3 tools/video_pages.py --check  fails if a rule is broken or site/skills.json is stale
# python3 tools/video_pages.py --links  prints each reel's page link, to give in comment replies
# ---------------------------------------------------------------------------

def reel(slug, title_ar, intro_ar="", steps_ar=(), prompts=(), links=(), note_ar="", also=(), kind="reel", piece=""):
    """One reel or post. Its page on the website is <site>/learn/reel/<slug>.

    intro_ar   one or two lines under the title (from the posted caption)
    steps_ar   the numbered steps, in the words of the posted caption
    prompts    sentences people copy: (label_ar, text)
    links      links that are not a skill on this page: (label, https url)
    note_ar    a warning or tip shown after the steps
    also       names of skills explained in this reel whose own reel= is another reel
    kind       "reel", or "post" for a photo/carousel post (instagram.com/p/<code>/)
    piece      the workspace piece name (YYYY-MM-DD-slug), so a pending entry can tell when it is posted
    Write what the reel and its pinned comment say, nothing new (8 Dec 2026).
    """
    return dict(slug=slug, title_ar=title_ar, intro_ar=intro_ar, steps_ar=list(steps_ar),
                prompts=[dict(label_ar=l, text=t) for l, t in prompts],
                links=[dict(label=l, url=u) for l, u in links], note_ar=note_ar, also=list(also),
                kind=kind, piece=piece)


REELS = {
    "DhIsEbpTPM5": reel(
        "astra-photo-to-game", "حوّلت صورة باندا إلى لعبة لبنتي مع ChatGPT",
        piece="2026-12-18-panda-bloom",
        intro_ar="صوّرت لعبة بنتي بالموبايل وطلبت من أسترا يسوي لها لعبة تتحكم بيها بأسهم الكيبورد. طلعت Panda Bloom: تجمع الورد وتفتح البوابة.",
        steps_ar=["صوّر لعبة أو أي شي بالموبايل",
                  "افتح Codex من ChatGPT واختار Astra",
                  "ارفع الصورة واكتبله الطلب اللي جوّه",
                  "افتح اللعبة بالمتصفح وجرّبها، وقلّه شنو تريد يتغيّر"],
        prompts=[("اكتبله 👇", "حسب الصورة المرفقة، سوّيلي لعبة تفاعلية لبنتي ألعبها بأسهم الكيبورد. أريدها حلوة ومرتبة وتناسب أي عمر فوق ١٠ سنوات. فكّر بيها زين وسوّيها.")],
        links=[("ChatGPT", "https://chatgpt.com"), ("Codex", "https://chatgpt.com/codex")],
        note_ar="بنتي حسّتها مملة شوي وتريد بيها قفز. قلّه من البداية شنو نوع اللعب اللي يحبه ابنك أو بنتك."),
    "DhHggduijey": reel(
        "astra-uncrumples-picture", "طويت صورة و… ChatGPT يقدر يرجّعها؟",
        piece="2026-12-18-ai-uncrumples-the-picture",
        intro_ar="أخذت صفحة من قصة أطفال، طويتها، وصوّرتها من كل الجهات. ونطيت الفيديو لـ شات جي بي تي أسترا وقلتله يرجّع الصورة الرئيسية.",
        steps_ar=["خلّي صورة أو صفحة، واطويها",
                  "صوّرها فيديو من كل الجهات",
                  "افتح ChatGPT واختار Astra",
                  "ارفع الفيديو وقلّه يرجّع الصورة الرئيسية، وبعدين افتح الورقة وقارن"],
        prompts=[("اكتبله 👇", "حاول ترجّع الصورة الرئيسية")],
        links=[("ChatGPT", "https://chatgpt.com")],
        note_ar="النص اللي ينطوي للداخل ما يبيّن منه شي، فلا تتوقع يرجّع الصورة كلها."),
    "DhGyZIbhOqy": reel(
        "anatomy-mirror", "درس التشريح بكاميرا اللابتوب | Anatomy Mirror",
        piece="2026-12-18-anatomy-mirror-reel",
        intro_ar="واحد سألني إذا أگدر أسوّيها، فبنيت مرآة التشريح للمدرّسين والطلّاب. حرّك إيدك وشوف شلون تتحرّك العظام وياك.",
        steps_ar=["نصّب Python 3 على جهازك، وعلى ويندوز فعّل خيار Add python.exe to PATH",
                  "نزّل ملف ZIP من GitHub وفكّ الضغط",
                  "ويندوز: اضغط مرتين على Open on Windows. ماك: افتح Terminal داخل المجلد واكتب الأمر اللي جوّه",
                  "خلّي النافذة السوداء مفتوحة، ومن تشتغل الكاميرا اختار «نصف الصورة»",
                  "اختار المفاصل واضغط «اشرح»"],
        prompts=[("أمر التشغيل على الماك 👇", "python3 serve.py --open")],
        links=[("المشروع على GitHub", "https://github.com/mohammeddal/anatomy-mirror"),
               ("نزّل ملف ZIP", "https://github.com/mohammeddal/anatomy-mirror/archive/refs/heads/main.zip"),
               ("مصادر النماذج والرخص", "https://mohammeddal.github.io/anatomy-mirror/credits/")],
        note_ar="هاي محاكاة تعليمية تقريبية، مو أشعّة حقيقية."),
    "DhGGIhkurew": reel(
        "chatgpt-kittl-ads", "شلون تسوّي إعلان بهوية مشروعك بـ ChatGPT؟",
        piece="2026-12-13-your-ad-looks-like-others",
        intro_ar="عندك محل وكل إعلان تسوّيه يشبه إعلانات غيرك؟",
        steps_ar=["من إضافات شات جي بي تي، دوّر على Kittl واربطه.",
                  "انطيه رابط موقعك وخلّيه يطلّع الشعار والألوان والخطوط.",
                  "ارفع صورة وحدة للمنتج واطلب ستوري ومنشور وإعلان بنفس الهوية."],
        prompts=[("جرّب هالطلب بعد ما تربط كيتل 👇", "هذا رابط موقعي [الرابط]. طلّع الشعار والألوان والخطوط وورّيني الهوية حتى أراجعها. من أوافق عليها، استخدم صورة المنتج المرفقة وسوّيلي ستوري ومنشور وإعلان بنفس الهوية. حافظ على شكل المنتج ولونه، واكتب النص بالعربي.")],
        links=[("اربط كيتل من هنا", "https://www.kittl.com/mcp")],
        note_ar="راجع الحروف بالعربي قبل ما تنشر."),
    "DhE7C2QIFE6": reel(
        "astra-guesses-box-by-sound", "تقدر تعرف شنو بالصندوق من الصوت قبل ChatGPT؟",
        piece="2026-12-17-ai-guesses-box-by-sound",
        intro_ar="خلّيت شغلة وحدة بصندوق مسكّر، هزّيته وصوّرته، ونطيت الفيديو لـ شات جي بي تي أسترا. من الصوت بس عرف المفاتيح والكرة والعملات والتمن.",
        steps_ar=["خلّي شغلة وحدة بصندوق وسكّره",
                  "هزّ الصندوق وصوّر فيديو، وخلّي الصوت واضح",
                  "افتح ChatGPT واختار Astra",
                  "ارفع الفيديو واسأله يخمّن شنو بداخل الصندوق من الصوت"],
        prompts=[("اكتبله 👇", "Can you predict what is in the box relying on the sound?")],
        links=[("ChatGPT", "https://chatgpt.com")],
        note_ar="نفس الفكرة لصوت غريب بالسيارة أو الغسالة: صوّر الصوت ووقت ما يطلع، والتشخيص الأخير عند المختص."),
    "DhCMt_5uKl4": reel(
        "astra-rebuilds-cut-page", "قصّيت صفحة ٤٨ قطعة… ChatGPT رجّعها؟",
        piece="2026-12-16-ai-rebuilds-cut-up-lego-page",
        intro_ar="قصّيت صفحة من كتيّب ليغو، وصوّرت القطع ونطيتها لـ شات جي بي تي أسترا. عرف إنها ليغو، ولقى الصفحة الأصلية، ورتّب القطع حسب الحافات.",
        steps_ar=["قصّ صورة أو صفحة، وصوّر القطع",
                  "افتح ChatGPT واختار Astra",
                  "ارفع الصور واكتبله: حاول تعرف شنو هاي الصورة وارسمها من جديد",
                  "انطيه وقت، وياي أخذ ٢٨ دقيقة"],
        prompts=[("اكتبله 👇", "حاول تعرف شنو هاي الصورة وارسمها من جديد")],
        links=[("ChatGPT", "https://chatgpt.com")],
        note_ar="والقطع الناقصة؟ غطّاها من صفحة ليغو الأصلية."),
    "DhCAYjzhmBx": reel(
        "astra-reads-arabic-lips", "ChatGPT يقرأ شفايفك بالعربي… بدون صوت؟",
        piece="2026-12-16-astra-reads-arabic-lips",
        intro_ar="صوّرت نفسي بالسيارة أحكي بدون صوت، ونطيت الفيديو لـ GPT-6.3 Astra. رجّعلي فيديو يرسم شفايفي كلمة بكلمة، وعرف ١٩ كلمة من ٢١.",
        steps_ar=["صوّر وجهك وإنت تحكي جملة بدون صوت",
                  "شيل الصوت، وسمّي الملف اسم عادي",
                  "افتح ChatGPT، اختار Work، واختار GPT-6.3 Astra",
                  "ارفع الفيديو واطلب منه يقرأ شفايفك ويسويلك فيديو يوضّح كل كلمة"],
        prompts=[("جرّب هالطلب 👇", "اقرأ شفايفي بهالفيديو: شنو دا أقول؟ وسوّيلي فيديو يوضّح كل كلمة ويا حركة الشفايف.")],
        links=[("ChatGPT", "https://chatgpt.com"),
               ("شرح OpenAI: شلون يحلل الفيديو", "https://help.openai.com/en/articles/20001708")],
        note_ar="باشتراك Plus وفوق. شيل الصوت من الفيديو، حتى تتأكد إنه يقرأ الشفايف مو يسمع."),
    "DhB6QfPBtaF": reel(
        "astra-reads-phone-typing", "ChatGPT يعرف شنو تكتب من حركة أصابعك؟",
        piece="2026-12-16-astra-reads-phone-typing",
        intro_ar="كتبت جملة بالموبايل والشاشة ما تبيّن، ونطيت الفيديو لـ GPT-6.3 Astra. تتبّع إبهاماتي وخمّن جملة قريبة… بس اعترف إنه ما شاف الحروف، خمّنها من السياق، حتى من اسم الملف.",
        steps_ar=["صوّر إيدك وإنت تكتب، والشاشة ما تبين",
                  "شيل الصوت، وسمّي الملف اسم عادي (أسترا خمّن من اسم الملف!)",
                  "افتح ChatGPT، اختار Work، واختار GPT-6.3 Astra",
                  "ارفع الفيديو وقلّه: Can you guess what I was typing in Arabic?"],
        prompts=[("السؤال اللي سألته لأسترا", "Can you guess what I was typing in Arabic?")],
        links=[("ChatGPT", "https://chatgpt.com"),
               ("شرح OpenAI: شلون يحلل الفيديو", "https://help.openai.com/en/articles/20001708")],
        note_ar="باشتراك Plus وفوق."),
    "DhA9jiUB8GT": reel(
        "chatgpt-coach-from-your-video", "تتمرن غلط؟ ChatGPT يشوف فيديو تمرينك ويصحّحلك",
        piece="2026-12-15-chatgpt-coach-from-your-video",
        intro_ar="تشات جي بي تي صار المدرب الشخصي مالتك: يشوف الغلط، ويعلمك شنو الصح، وشلون تطوّر نفسك.",
        steps_ar=["صوّر تمرينك: رياضة، بيانو، أو إنجليزي",
                  "افتح ChatGPT، اختار Work، واختار GPT-6.3 Astra",
                  "ارفع الفيديو وقلّه: شوف الغلط مالتي، وعلّمني شلون أتطوّر"],
        prompts=[("التمرين", "شوف الغلط مالتي، وعلّمني شلون أتطوّر"),
                 ("البيانو", "شنو الصح؟ وارسملي خريطة لأصابعي، وشلون أحرّكها بالوقت الصحيح")],
        links=[("ChatGPT", "https://chatgpt.com"),
               ("شرح OpenAI: شلون يحلل الفيديو", "https://help.openai.com/en/articles/20001708")],
        note_ar="باشتراك Plus وفوق. الفيديو MP4 لو WebM، لحد 512 ميغا. وصوّر على مهلك، الحركة السريعة تفوته."),
    "Dg_6CVgRl_w": reel(
        "your-own-ai-agent", "شلون تسوي وكيل (AI Agent) خاص بيك بـ Claude أو ChatGPT",
        piece="2026-11-26-ai-agents-explained",
        intro_ar="إذا تستخدم كلود أو شات جي بي تي للدردشة بس، هذا إلك.",
        steps_ar=["سوّي سكِل: تعلّمه المهمة مرة وحدة، وهو يعيدها كل ما تحتاج",
                  "خلّيه يشتغل وحده، أو ويا مجموعة وكلاء يشتغلون سوية (Cowork بكلود، Work بشات جي بي تي)",
                  "انطيه أدوات: بلگنز أو MCP. مثلاً Playwright حتى يتصفح المواقع، وGoogle Drive حتى يحفظ النتائج"],
        links=[("Claude", "https://claude.ai"), ("ChatGPT", "https://chatgpt.com")]),
    "Dg-oHu1BL0V": reel(
        "claude-company-files", "شلون تخلي Claude يجاوبك من ملفات شركتك؟",
        piece="2026-12-13-claude-does-not-know-your-company",
        intro_ar="شوكت يخلص عقد الإيجار مالتي؟ كلود ما يعرف الجواب من عنده. بالـ RAG يدوّر بالملفات اللي تختارها قبل ما يجاوبك.",
        steps_ar=["جرّب بملف تجريبي ما بيه معلومات حساسة. نزّل AnythingLLM واربطه بكلود بمفتاح API.",
                  "من الإعدادات اختار Multilingual للبحث بالعربي.",
                  "ضيف الملف واسأله عن التاريخ. اطلب منه يطلعلك الفقرة وراجعها بنفسك."],
        prompts=[("جرّب هالسؤال على عقد تجريبي 👇", "حسب العقد المرفق، شوكت ينتهي الإيجار؟ انقل لي الفقرة اللي تذكر التاريخ واذكر رقم الصفحة. إذا التاريخ مو مذكور، قلّي ما لقيته ولا تخمّن.")]),
    "Dg9OYL_N48Y": reel(
        "make-a-claude-skill", "شلون تسوي Skill بـ Claude لشغلة تكررها كل يوم؟",
        piece="2026-12-13-make-a-skill",
        intro_ar="كل مرة تشرح لكلود شلون يكتبلك السكريبت، وبالأخير ترجع تعدّل نفس الغلط؟",
        steps_ar=["اختار شغلة تعيدها كل يوم أو كل أسبوع.",
                  "قلّه «ساعدني أحوّل هالشغلة إلى سكيل»، وجاوب على أسئلته.",
                  "حدّد شنو يعني «تم». مثلاً، السكريبت صفحة وحدة وبأسلوبك.",
                  "إذا غلط، خلّيه يعدّل السكيل نفسها حتى يتغيّر الشغل الجاي."],
        prompts=[("انسخ هالجملة وبدّل المثال بشغلك 👇", "ساعدني أحوّل كتابة السكريبت إلى سكيل. اسألني عن أسلوبي وعن مثال يعجبني. أريد السكريبت صفحة وحدة وبأسلوبي. قبل ما تسلّمه، راجعه على هالشرطين.")]),
    "Dg7BkstMg-o": reel(
        "lesson-into-a-game", "شلون تحوّل درسك الممل إلى لعبة بـ Claude؟",
        piece="2026-12-13-lesson-becomes-a-game",
        intro_ar="باللعبة إنت صاحب محل. بعت الراديو بـ٨٤ وكلفته ٩١، يعني خسرت ٧. لو ترجع لنفس اللحظة، شنو أكبر خصم تقدر تنطيه بدون ما تخسر؟",
        steps_ar=["اطلب من Claude Code ينصّب سكيل Game-Anything من HKUDS.",
                  "انطيه الدرس واختار منو تصير باللعبة.",
                  "من تخسر، اسأله «يا قرار أنا أخذته وخلّاني أخسر؟» وجرّب مرة ثانية."],
        prompts=[("انسخ الرابط وانطيه لكلود كود ويّه هالجملة 👇", "https://github.com/HKUDS/Game-Anything نصّبلي هاي السكيل. حوّل درسي إلى لعبة، وخلّيني أرجع للحظة اللي غلطت بيها وأجرّب قرار ثاني.")],
        links=[("رابط السكيل", "https://github.com/HKUDS/Game-Anything")],
        note_ar="راجع المعلومات ويا كتابك واحفظ الخطوات."),
    "Dg5eq20P4MB": reel(
        "mall-knows-where-you-stopped", "المول والسوبرماركت يعرفون وين وقفت: AI Heat Map",
        piece="2026-12-12-mall-knows-where-you-stopped",
        intro_ar="بعضهم، ومن مشيتك: كاميرا السقف تشوفك نقطة إلها رقم، مو اسم. تعدّ ثوانيك، وتسوي خريطة حرارية. عندك محل؟ سوّيها بورقة وقلم:",
        steps_ar=["خطط المحل",
                  "راقبه ساعة، وحط نقطة وين ما وقف واحد",
                  "أكثر مكان بي نقاط، خلّي بي البضاعة اللي تريد تبيعها أكثر شي"],
        links=[("الخبر: ويستفيلد تتابع رحلة الزائر بالمول", "https://srnnews.com/mall-operator-westfield-to-use-cctv-data-on-shoppers-to-drive-growth/"),
               ("شلون كاميرا السقف تسوي خريطة حرارية (Seeed Studio)", "https://wiki.seeedstudio.com/solutions/retail-heatmap-grafana/")],
        note_ar="ويستفيلد، ٦٥ مول بأوروبا وأمريكا: البداية بأوروبا، ومديرهم يقول: بدون بصمة وجه."),
    "Dg23EysBq-3": reel(
        "cartoon-with-claude", "شلون تسوي كارتون بـ Claude بثلاث خطوات",
        piece="2026-12-11-cartoon-with-claude",
        intro_ar="للمعلم، للأهل، ولكل واحد عنده قصة يريد يشوفها كارتون:",
        steps_ar=["انسخ رابط سكل Papercraft، واطلب من كلود ينصّبها كسكل",
                  "احكيله القصة: كتاب يفتح على مدينة ورق، أو سمكة موظفة بأول يوم دوام",
                  "خلّيها تصير فيلم: الكاميرا تمشي جوّا الكتاب"],
        prompts=[("تنصيب السكل", "نصّبلي هذا السكل https://github.com/xikhar/papercraft"),
                 ("القصة", "سوّيلي كارتون ورق، كتاب يفتح على مدينة، وبيها سمكة موظفة بأول يوم دوام"),
                 ("الفيلم", "خلّيها فيلم، والكاميرا تمشي جوّا الكتاب")],
        links=[("Claude Code", "https://claude.com/product/claude-code")],
        note_ar="أول نسخة مو النهائية، عدّل عليها لحد ما تقتنع. وتحتاج كلود كود، يعني اشتراك. وحتى يطلع ملف فيديو يحتاج Chrome و Python و ffmpeg، اطلب من كلود ينصّبها."),
    "Dg14AMARbKE": reel(
        "second-opinion", "شلون تختبر فكرتك إذا ChatGPT يجاملك؟",
        piece="2026-12-11-the-second-opinion",
        intro_ar="قبل ما تبدأ مشروع، اكتب نفس الفكرة لشات جي بي تي وكلود وجيميني، واسأل كل واحد منهم 👇",
        steps_ar=["انسخ هذا السؤال وجرّبه بمحادثة جديدة بكل أداة 👇",
                  "قارن اعتراضاتهم، وجرّب تختبر واحد منها اليوم."],
        prompts=[("انطيني أقوى رأي ضد فكرتي", "فكرتي هي [اكتب فكرتك]. انطيني أقوى رأي ضد فكرتي. على أي افتراض بنيت اعتراضك؟ وشنو أبسط تجربة أقدر أسويها اليوم حتى أتأكد؟")],
        links=[("ChatGPT", "https://chatgpt.com"), ("Claude", "https://claude.ai"),
               ("Gemini", "https://gemini.google.com")],
        note_ar="مثلاً، إذا فكرتك تسوي دورة عن الذكاء الاصطناعي، جرّب تعطي درس واحد وشوف كم شخص يطبّق اللي تعلّمه قبل ما تسجّل دورة كاملة."),
    "Dg0NLB3Rdav": reel(
        "world-in-2500-dots", "تحس إنك متأخر بالذكاء الاصطناعي؟ العالم بـ٢٥٠٠ نقطة",
        piece="2026-12-10-world-in-2500-dots",
        intro_ar="لو العالم ٢٥٠٠ نقطة، كل نقطة ٣٫٣ مليون إنسان: تقريباً ١٠٠٠ نقطة تستخدم أدوات الذكاء الاصطناعي كل شهر، بس ١٥ نقطة تدفع اشتراك ChatGPT. يعني عندك مجال تبدي اليوم:",
        steps_ar=["اختار شغلة وحدة تسويها كل يوم، مثل كتابة إيميل أو مراجعة درس",
                  "جرّب أداة وحدة: شات جي بي تي أو Claude، وابدي بيها",
                  "أول خطوة ممكن تكون سؤال واحد",
                  "بعدين شوف فيديوهات وتعلّم، وجرّب الخطوة الوراها، والوراها"],
        links=[("ChatGPT", "https://chatgpt.com"),
               ("Claude", "https://claude.ai"),
               ("أرقام الاستخدام: DataReportal", "https://datareportal.com")],
        note_ar="الأرقام تقريبية: ٢٥٠٠ × ٣٫٣ مليون ≈ سكان العالم. الألف نقطة حسب تقديرات DataReportal (أكتوبر ٢٠٢٦)، والـ١٥ من إعلان OpenAI بفبراير ٢٠٢٦ عن ٥٠ مليون مشترك مدفوع."),
    "DgzU8evuv-I": reel(
        "claude-does-your-marketing", "Claude يسوّي تسويقك بـ٣ سكلز، بدل شركة تسويق",
        piece="2026-12-09-claude-does-your-marketing",
        intro_ar="لكل صاحب محل، مطعم أو مشروع: ثلاث سكلز من مجموعة Marketing Skills (٥٣ سكل تسويق).",
        steps_ar=["product-marketing: سكل يتعلّم شغلك: منتجك، زبونك، وشنو يميزك، ويحفظه بملف، وكل السكلز الباقية تقرا منه",
                  "cro: سكل يفحص صفحتك: يقلك ليش الزائر يطلع بدون ما يشتري، وشنو تغيّر",
                  "ads: سكل يخطط إعلاناتك، ويقلك أي إعلان توقفه قبل ما ياكل فلوسك"],
        links=[("Claude Code", "https://claude.com/product/claude-code"),
               ("أسعار كلود (كلود كود ضمن برو)", "https://claude.com/pricing")],
        note_ar="ما ينشر شي بدون موافقتك، وما يوصل لحساباتك إلا إذا ربطتها. ويحتاج كلود كود، يعني اشتراك كلود برو."),
    "Dgy5P65tPS2": reel(
        "chatgpt-knows-your-shop", "٤ خطوات تكبّر فرصة ChatGPT يدلّ الزبون على محلك",
        piece="2026-12-09-chatgpt-knows-your-shop",
        intro_ar="لكل مطعم، عيادة، مكتب أو محل:",
        steps_ar=["افتح ChatGPT واسأله ثلاث مرات: «منو أحسن مطعم بمنطقتي؟» وبدّل المطعم بشغلتك",
                  "صفحتك بخرائط جوجل (Google Business Profile): الاسم، الرقم، الدوام، الصور، وشنو تسوي بالضبط",
                  "اطلب تقييم من كل زبون، مو بس المرتاح، ورد على كل وحدة، حتى الزعلانة",
                  "بموقعك: صفحة أسئلة وأجوبة، بكم؟ وين؟ شوكت تفتحون؟"],
        prompts=[("اسأله بنفسك", "منو أحسن مطعم بمنطقتي؟")],
        links=[("ChatGPT", "https://chatgpt.com"),
               ("صفحتك بخرائط جوجل (Google Business Profile)", "https://www.google.com/business/")],
        note_ar="ما أحد يضمن الترتيب، بس هاي تكبّر فرصتك. لا تشتري جوائز أو تقييمات وهمية: تخسر ثقة الناس."),
    "DgxllGEPqhl": reel(
        "claude-keeps-shop-books", "Claude يقلّك وين تروح فلوس محلك، بـ٣ خطوات",
        piece="2026-12-09-claude-keeps-shop-books",
        intro_ar="لكل محل، مطعم أو مكتب:",
        steps_ar=["صوّر كل وصل وفاتورة بتلفونك، عدل مو مايل ولا معتم، وخلّيهم بفولدر واحد للشهر",
                  "انطيها لكلود، ٢٠ صورة بالمرة (هذا الحد بالمحادثة)، واطلب جدول الدخل والمصاريف، وقارنه بالشهر اللي فات",
                  "بكوورك (Claude Cowork) سوّيها مهمة مجدولة كل يوم الصبح: يقرا الفولدر ويطلّعلك صفحة بمبيعات البارحة، المصاريف، وشنو لازم تدفع اليوم"],
        prompts=[("اطلب من كلود", "سوّيلي جدول: الدخل الوارد والمصاريف، وين راحت المصاريف وعلى شنو، وقارنها بالشهر اللي فات"),
                 ("المهمة اليومية بكوورك", "كل يوم الصبح اقرا فولدر الوصولات، وطلّعلي صفحة وحدة: مبيعات البارحة، المصاريف، وشنو لازم أدفع اليوم")],
        links=[("Claude", "https://claude.ai"),
               ("رفع الصور لكلود (٢٠ ملف بالمرة)", "https://support.claude.com/en/articles/8241126-upload-files-to-claude"),
               ("المهام المجدولة بكوورك", "https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork")],
        note_ar="كوورك يحتاج اشتراك مدفوع، والمهمة تشتغل بس والحاسبة شغّالة وتطبيق كلود مفتوح. راجع الأرقام بإيدك قبل ما تدفع أي شي: هو يرتّب، وانت تقرر."),
    "Dg74WoVCUi6": reel(
        "first-claude-project", "شلون تتعلّم Claude بأول مشروع إلك؟",
        piece="2026-12-13-claude-as-a-beginner",
        intro_ar="شفت عشرين فيديو عن كلود ولحد الآن ما جرّبت شي؟ اختار مشروع من شغلك، مثل تقرير شهري أو جرد للمحل.",
        steps_ar=["ساعة تحچي وياه. إلمن المشروع وشنو الهدف؟ خلّيه يسألك عن الناقص.",
                  "ساعة ترسمون الخطة سوا قبل ما تبدون.",
                  "٦ ساعات تشتغل بإيدك، خطوة خطوة، وتراجع النتيجة وياه."],
        prompts=[("جرّب تبدي بهالجملة 👇", "أريد أسوي [المشروع] حتى [الهدف]. قبل ما نبدأ، اسألني سؤال واحد كل مرة عن المعلومات الناقصة. من نكمّل، خلّينا نرسم الخطة ونحدد شلون نعرف إنّ المشروع تمّ.")]),
    "Dg1mdkXBZnn": reel(
        "astra-night-run", "تجربتي ويّا GPT-6.3 Astra",
        intro_ar="شلون سويت لقطة السباق؟ خطّطت حركة الكاميرا ويّا أسترا وولّدت المشهد بـ Google Flow.",
        steps_ar=["أول ثانيتين نشوف نصب الشهيد وانعكاسه بالمي.",
                  "بعدين تنزل الكاميرا يم التاير ونشوف رذاذ المطر.",
                  "آخر ٣ ثواني نثبت ورا السيارة ونسمع تبديلة الغيار."],
        links=[("إعلان OpenAI الأصلي", "https://www.youtube.com/watch?v=DqJv5m-Tr6s&t=107s"),
               ("Google Flow", "https://flow.google.com/")],
        note_ar="المشهد متخيّل بالذكاء الاصطناعي. لقطات المقارنة من إعلان OpenAI."),
    "DgnseFhS9nl": reel(
        "handy", "Handy يكتب بدالك",
        intro_ar="احجي ويا ChatGPT و Claude بدل ما تكتب.",
        steps_ar=["نزّل Handy من GitHub.",
                  "اختار موديل Whisper لأنه يفتهم عربي: من Settings ثم Models اختار Whisper Large v3 Turbo.",
                  "اكبس Option + Space واحجي، وكلامك ينكتب وحده. فلّت لما تخلص."],
        links=[("Handy على GitHub", "https://github.com/cjpais/Handy")],
        note_ar="ليش مو مايك شات جي بي تي؟ يشتغل بأي برنامج، وصوتك يبقى بجهازك."),
    "Dgl_IPpNPju": reel(
        "five-skills", "٥ سكلز يبدأ بها كل مبتدئ",
        intro_ar="Claude للمبتدئ: ٥ سكلز تبدأ بيها.",
        steps_ar=["Humanizer: كتابتك ما تبيّن إنها من الذكاء الاصطناعي.",
                  "Skill Creator من Anthropic: الشغل اللي تعيده كل يوم يصير سكل.",
                  "Excel: انطيه أرقامك، يرجعلك جدول بالمعادلات.",
                  "Caveman: جوابه يقصر، ورسائلك تكفّي أكثر.",
                  "PowerPoint: عرض بعشر شرايح، ملف جاهز."],
        note_ar="Excel و PowerPoint جاهزة بكلود. التفعيل: Settings › Capabilities › Code execution and file creation، وبعدين Customize › Skills."),
    "Dgkl2hfNdGR": reel(
        "anatomy", "درسك يصير آلة تتحرك",
        intro_ar="Claude يحوّل درسك لآلة تتحرك، للأستاذ والطالب اللي يريد يفهم مو يحفظ.",
        steps_ar=["بكلود كود نزّل مهارة Anatomy.",
                  "اكتب /anatomy وفكرة درسك.",
                  "افتح الملف، غيّر رقم، وشوف الآلة تتغير."],
        note_ar="قلّه يكتب الأسماء بالعربي، وإلا يكتبها بالإنكليزي. القلب اللي بالفيديو أخذ ٣٢ دقيقة."),
    "Dgjhcznzd7k": reel(
        "lecture", "كلود يتفرج على محاضرتك",
        intro_ar="Claude يتفرج على محاضرتك، ويطلعلك ملخص وأسئلة امتحان. بكلود كود، مو بالشات.",
        steps_ar=["نزّل مهارة claude-video من GitHub.",
                  "اكتب /watch، الصق رابط المحاضرة، واطلب ملخص و١٠ أسئلة.",
                  "اسأله شنو كان مكتوب بأي سلايد."],
        note_ar="المحاضرة ساعة وأكثر؟ قطّعها، أو استخدم NotebookLM، أو مفتاح Gemini.",
        also=["/watch (claude-video)"]),
    "Dgg0cGUulhA": reel(
        "check-github", "افحص رابط GitHub",
        intro_ar="رابط GitHub تحت كل فيديو ذكاء اصطناعي؟ افحصه بـ Claude. ٣ حركات قبل ما تنصّب أي أداة:",
        steps_ar=["النجوم: ٢٠ ألف وفوق يعني ناس كثير جرّبوها قبلك.",
                  "آخر تحديث: إذا صار له سنة، صاحبه نساه. اتركه.",
                  "انسخ الرابط ودزّه لكلود واسأله."],
        prompts=[("السؤال اللي تدزّه لكلود ويا الرابط",
                  "هل هذا رسمي؟ بيه مشكلة؟ شنو يسوي؟ يفيدني لو ما يفيدني؟ قبل ما أنصّبه")]),
    "DgeVuVdKlcc": reel(
        "video-skills", "٣ سكلز للمونتاج بكلود",
        intro_ar="Claude لكل مونتير: ٣ سكلز، كل فيديو بشكل غير. كلها لـ Claude Code.",
        steps_ar=["Bang Motion: مقدمة فيديو والكاميرا تتحرك.",
                  "Vox Explainer: موضوع واحد يصير فيديو شرح بالصوت والموسيقى (يصرف رصيد، ٣–٨ دولار للفيلم).",
                  "Claude Drawing: يرسم بالكود، بدون موديل صور، ٨٣ ستايل."]),
    "Dgb9ZLxtTHU": reel(
        "dentists", "مساعد عيادة الأسنان",
        intro_ar="ابنِ مساعد لعيادة الأسنان بـ Gemini و Claude.",
        steps_ar=["الأدوات: Gemini Live (الكاميرا على النشرة)، و Claude مع Small Business plugin لردود التقييمات.",
                  "السكلز: شرح الخطة وعرض سعر، تعليمات بعد العلاج، منشورات.",
                  "الريبوهات: DentalSegmentator و Weasis و Easy!Appointments."],
        links=[("SlicerDentalSegmentator", "https://github.com/gaudot/SlicerDentalSegmentator"),
               ("Weasis", "https://github.com/nroduit/Weasis"),
               ("Easy!Appointments", "https://github.com/alextselegidis/easyappointments"),
               ("Anthropic skills: docx, pdf, xlsx", "https://github.com/anthropics/skills")],
        note_ar="لا تحط أشعة أو اسم مريض بأي أداة عامة. أدوات مساعدة، والتشخيص قرارك."),
    "DgbsWeZAhv-": reel(
        "lawyers", "مساعد المحامي",
        intro_ar="ابنِ مساعد محامي ذكي بـ Claude. نفس العدة بثلاث خطوات:",
        steps_ar=["الأدوات: Claude Cowork وClaude بالـ Word وGemini Notebook لملفات القضية.",
                  "السكلز: claude-for-legal من Anthropic، وثلاث سكلز لشغلك.",
                  "ريبوهات مفتوحة: docassemble وPython-Redlines وStirling-PDF."],
        links=[("Legal plugin لـ Claude Cowork", "https://claude.com/marketplace/plugins/legal"),
               ("Claude بالـ Word", "https://claude.com/docs/office-agents/word"),
               ("docassemble", "https://github.com/jhpyle/docassemble"),
               ("Python-Redlines", "https://github.com/JSv4/Python-Redlines"),
               ("Stirling-PDF", "https://github.com/Stirling-Tools/Stirling-PDF")],
        note_ar="اللي يطلع مسودة، والمحامي يراجعها ويعتمدها. Cowork وClaude بالـ Word يحتاجن اشتراك Claude مدفوع."),
    "DgW29wbJWD_": reel(
        "accountants", "مساعد المحاسب",
        intro_ar="ابنِ مساعد محاسب ذكي بـ Claude Cowork، يطابق المعاملات ويجهز التقارير المالية.",
        steps_ar=["نزّل Finance plugin من Anthropic.",
                  "خصّصه حسب نظام دولتك وشركتك وشغلك.",
                  "اربطه بملفات Excel، أو بالنظام المحاسبي عن طريق MCP."],
        links=[("Finance plugin من Anthropic", "https://claude.com/marketplace/plugins/finance")],
        note_ar="وإنت تراجع النتائج وتعتمدها. يحتاج اشتراك Claude مدفوع."),
    "DgEfaodxnCA": reel(
        "learn-editing", "تعلّم المونتاج من أنجح الناس",
        intro_ar="تعلّم المونتاج من أنجح الناس مع Claude. ثلاث حركات من فيديو ناجح:",
        steps_ar=["بدأ بالمشاكل، وخلّى الرقم للآخر.",
                  "كل مشكلة بثلاث خطوات: المشكلة، السبب، الحل.",
                  "كل كلمة يقولها تصير شي بالشاشة."],
        note_ar="أي فيديو تحب تتعلم منه؟ اكتبلي بالتعليقات، وأرد عليك برابط الأداة."),
    "Df1Mx_1P8By": reel(
        "video-notes", "علّم كلود من أي فيديو",
        intro_ar="أي فيديو تعليمي بالإنجليزي، كلود يحوله لملاحظات تقراها. للطلاب وكل واحد يتعلم من يوتيوب.",
        note_ar="بدل ما تعيد الفيديو عشر مرات، كلود يطلعلك الأفكار المهمة مرتبة تراجعها بدقايق."),
    "Dfvvee6xIAb": reel(
        "eli5", "اشرح لي كأني طفل",
        intro_ar="جملة وحدة تخلّي كلود يشرحلك أي شي بالصور.",
        steps_ar=["شنو تسوّي: بدل ما كلود يرد بثلاث فقرات ما تقراها، يسوّيلك صفحة وحدة، رسومات كبيرة وكلام قليل.",
                  "جرّبها على ملف ما تفهمه: عقد شغل طويل، ارفعه واسأله «شنو حقوقي؟»",
                  "شلون تحصّلها: انسخ الجملة بأي محادثة ويا كلود، ووراها سؤالك. وبكلود كود، سطرين ويصير عندك أمر جاهز."],
        prompts=[("الجملة: انسخها بأي محادثة ويا كلود، ووراها سؤالك",
                  "اشرحلي كأني ما أعرف أي شي عن الموضوع، بصفحة ويب بيها صور كبيرة، وكلام قليل"),
                 ("نفس الجملة بالإنكليزي، مثل ما هي بملف الأداة",
                  "Explain like I'm someone who knows nothing about this topic, using a HTML artifact with big pictures and few words.")]),
    "DfphlQYSk_X": reel(
        "roast-room", "مجلس المستشارين",
        intro_ar="سبع مستشارين بحاسبتك يتناقشون على قرارك قبل لا تصرف فلس.",
        steps_ar=["كل واحد يعطي كل خيار درجة من عشرة.",
                  "بعدين يتناقشون ويصوتون.",
                  "وإذا واحد بس شاف خطر يدمرك، الحكم ما يطلع «سوّيها»."],
        note_ar="تشتغل بكلود كود بس تاكل من حدود اشتراكك. وتذكر هذولا مو الناس الحقيقيين، نسخ مبنية على كلامهم المنشور."),
    "Dfm81adS3W5": reel(
        "hairline", "رسومات تتبع الماوس",
        intro_ar="رسمة تلحق الماوس، وما رسمها ولا مصمم، كلود رسمها. الأداة اسمها هيرلاين، سكل تنضاف لكلود كود بثلاث خطوات:",
        steps_ar=["انسخ رابط GitHub (تحت، ببطاقة السكل).",
                  "افتح كلود كود، الصق الرابط، واطلب منه يثبّتها.",
                  "اكتب الأمر وبعدين فكرتك، مثلاً استكان جاي."],
        note_ar="كلود يقترح عليك ثلاث أفكار، تختار وحدة ويرسمها، يفحصها على عشر قواعد تصميم، ويجربها بمتصفح حقيقي. وبالأخير يسلمك ملف واحد بس، تفتحه وتشتغل."),
    "DgUI8G5Jkyc": reel(
        "restaurant-orders", "مطعمك يستلم الطلبات ٢٤ ساعة على واتساب بـ ChatGPT", piece="2026-11-28-restaurant-ai-orders",
        intro_ar="مطعم Rusty's بكاليفورنيا عنده مساعد ذكي يرد على مكالمات الزبائن ويستلم الطلبات. نفس الفكرة لمطعمك بثلاث أدوات:",
        steps_ar=["واتساب: الزبون يكتب طلبه.",
                  "شات جي بي تي: يفهم الطلب ويرتّبه.",
                  "n8n: يربطهم ويوصل الطلب لمطعمك."],
        note_ar="وما تحتاج أقوى موديل: موديل رخيص من جيميناي أو كلود (هايكو) أو شات جي بي تي يكفي."),
    "Dgtv2QMtn9E": reel(
        "ergo-with-claude", "ويبسايت كامل بـ٣ سنتات: Amazon Ergo ويا Claude", piece="2026-12-07-ergo-five-model-test",
        intro_ar="نفس الطلب، نفس الويبسايت: Ergo بـ٣ سنتات و٤٧ ثانية، Claude Opus بـ٣٥ سنت ودقيقتين، Claude Fable بدولار وتلت دقايق ونص. "
                 "تبني كود كثير ويهمك السعر والسرعة؟ خلّي Claude هو المستشار، و Ergo يطبّق، بمفتاح API من OpenRouter.",
        steps_ar=["سوّي أكاونت بـ OpenRouter، وخذ API key من openrouter.ai/keys",
                  "انطي المفتاح لـ Claude، وخلّيه هو المستشار",
                  "قلّه مثلاً: «استخدم الـ API key مال Ergo وطبّقلي الشغل»"],
        prompts=[("قلّه مثلاً", "استخدم الـ API key مال Ergo وطبّقلي الشغل")],
        links=[("OpenRouter: الـ API key", "https://openrouter.ai/keys"),
               ("Amazon Ergo على OpenRouter (amazon/ergo-1.0)", "https://openrouter.ai/amazon/ergo-1.0")],
        note_ar="للمبرمجين: Ergo موجود على Amazon Bedrock. لا تنشر المفتاح لأحد، وحط حد للصرف عليه بـ OpenRouter."),
    "DgscPwwRldc": reel(
        "claude-tidies-your-phone", "Claude يرتّب تلفونك بثلاث خطوات", piece="2026-12-06-claude-tidies-your-phone",
        steps_ar=["بتطبيق Claude على الكمبيوتر: من الإعدادات شغّل استخدام الكمبيوتر (Enable computer use)",
                  "افتح iPhone Mirroring للآيفون (على الماك)، أو Phone Link للأندرويد (على ويندوز)",
                  "قلّه شنو تريد: يرتّب المجلدات، يفتح تطبيق، وغيرها. قلّه المهمة بالضبط، وقلّه شنو ما يفتح"],
        links=[("صفحة أنثروبيك عن استخدام الكمبيوتر", "https://support.claude.com/en/articles/14128542")],
        note_ar="انتبه: رح يشوف كل شي بتلفونك. قلّه يسوّي الشغلة بس، وأبعده عن الرسائل والبنك. يحتاج اشتراك Pro."),
    "DgpyB-MhTFZ": reel(
        "scroll-website", "ويبسايت يتفكك وأنت تسوي سكرول", piece="2026-12-06-burger-scroll",
        intro_ar="Claude أو ChatGPT: ويبسايت يتفكك وأنت تسوي سكرول 🍔 بثلاث خطوات:",
        steps_ar=["اطلب صورتين من ChatGPT: الشي كامل، والشي مفكك",
                  "انطي الصورتين لأداة فيديو (Veo، Runway، Higgsfield): الأولى بداية والثانية نهاية",
                  "انطي الفيديو لـ Claude أو ChatGPT، وخلّي الفيديو يتحرك ويه السكرول",
                  "وبونص: خلّي Claude يتعلم من تصاميم uberdesigner.ai: اختار تصميم، انسخ البرومبت مالته، والصقه بـ Claude Code"],
        prompts=[("١. الصورة الأولى (ChatGPT): بدّل البرغر بمنتجك",
                  "سوّيلي صورة لبرغر كامل من الجنب، على خلفية سادة فاتحة، بإضاءة ستوديو ناعمة، والصورة عرضية 16:9. بدون نص وبدون أيادي."),
                 ("٢. الصورة الثانية: بنفس المحادثة",
                  "نفس الصورة بالضبط، نفس الزاوية والإضاءة والخلفية، بس البرغر مفكك: كل طبقة طايرة فوق اللي تحتها بمسافة، وبنفس الترتيب."),
                 ("٣. الفيديو: ارفع الصورتين، الكاملة بداية والمفككة نهاية",
                  "الصورة الأولى بداية والثانية نهاية: الطبقات ترتفع بهدوء وتتفكك وحدة وحدة. الكاميرا ثابتة، بدون نص، بدون أيادي، وبدون أشياء زيادة."),
                 ("٤. الويبسايت (Claude أو ChatGPT): ارفع الفيديو ويا هالرسالة",
                  "سوّيلي صفحة ويب وحدة (ملف HTML واحد) بيها هذا الفيديو: الفيديو يملي الشاشة وثابت بمكانه، ومع السكرول ينزل يتقدم، ولما أصعد يرجع لورا. بدون صوت وما يشتغل لوحده. حط بجنبه أسماء الطبقات، تطلع وحدة وحدة ويا الفيديو. والصفحة بالعربي. وإذا الفيديو يحتاج تجهيز حتى يمشي ناعم ويا السكرول، جهّزه أو قلّي شلون."),
                 ("البونص: الصق برومبت التصميم من uberdesigner.ai بـ Claude Code، ووراه",
                  "ابنيلي هذا التصميم لمشروعي (اكتب شنو مشروعك)، وحط بيه فيديو البرغر اللي يتفكك ويا السكرول.")],
        links=[("البونص: uberdesigner.ai", "https://uberdesigner.ai"),
               ("Veo داخل Gemini", "https://gemini.google.com"),
               ("Runway", "https://runwayml.com"),
               ("Higgsfield", "https://higgsfield.ai")],
        note_ar="الفيديو اللي بالريل سوّاه Gemini من صورتين. إذا السكرول يقطّع، قلّه: «الفيديو يقطّع ويا السكرول، جهّزه حتى يمشي ناعم». "
                "uberdesigner يحتاج حساب: ٣ برومبتات باليوم بدون اشتراك، والباقي باشتراك."),
    "Dgu8dAPhW5p": reel(
        "claude-in-chrome", "٣ شغلات مملة يسويها Claude بمتصفحك", piece="2026-12-06-claude-in-chrome-3-jobs",
        intro_ar="لكل واحد شغله على المتصفح، مع «كلود في كروم»:",
        steps_ar=["البحث الطويل. قلّه: دوّرلي على عشر محلات بمدينتي، وخلّيها بجدول بالأسماء والأرقام",
                  "الاستمارة المملة. انطيه ملاحظاتك وقلّه: عبّيها، بس وقّف قبل الإرسال",
                  "عندك موقع؟ قلّه: جرّبه كأنك زبون، وطلّعلي أي خلل"],
        prompts=[("البحث الطويل", "دوّرلي على عشر محلات بمدينتي، وخلّيها بجدول بالأسماء والأرقام"),
                 ("الاستمارة المملة", "عبّيها، بس وقّف قبل الإرسال"),
                 ("عندك موقع؟", "جرّبه كأنك زبون، وطلّعلي أي خلل")],
        links=[("«كلود في كروم»: إضافة لمتصفح كروم", "https://claude.com/chrome")],
        note_ar="يحتاج اشتراك مدفوع بكلود."),
    "DgvKwuOi_hI": reel(
        "flashcards", "ChatGPT يحوّل أغلاطك بالامتحان لبطاقات مراجعة",
        piece="2026-12-03-university-ai-workflows/05-chatgpt-mistakes-to-flashcards",
        steps_ar=["الصق الأسئلة اللي غلطت بيها واطلب بطاقة لكل غلطة: سؤال بوجه، وجواب قصير بالوجه الثاني",
                  "قلّه يحطها بجدول بعمودين، السؤال والجواب، وينزّلها كملف",
                  "استورد الملف بـ Anki، ويرجعلك كل بطاقة بالوقت اللي تقرب تنساها"],
        prompts=[("البرومبت ١: الصق الأسئلة وأجوبتك مكان القوسين",
                  "هاي أسئلة غلطت بيها بالامتحان التجريبي: (الصق الأسئلة وأجوبتك) سويلي بطاقة لكل غلطة، سؤال بوجه، وجواب قصير بالوجه الثاني."),
                 ("البرومبت ٢", "حطها بجدول بعمودين، السؤال والجواب، ونزّلها كملف CSV.")],
        links=[("ChatGPT", "https://chatgpt.com"), ("Anki بالحاسبة", "https://apps.ankiweb.net")],
        note_ar="تنزيل الملف يحتاج تسجيل دخول. Anki بالحاسبة: File ← Import، وعلى الآيفون: AnkiMobile."),
    "Dgvc49ghd5q": reel(
        "craft-anything", "انسخ تصميم أي موقع يعجبك مع Claude", piece="2026-12-08-craft-anything-your-own-website",
        intro_ar="جربت Craft Anything على موقع Salis بإذن صاحبه: نسخة شبه الأصلي ٧٩٪ بـ٤٢ دقيقة، والبرتقالي بدل البنفسجي. "
                 "الشكل والألوان والخطوط طلعت صح، والأقسام اللي تظهر مع النزول طلعت فاضية.",
        steps_ar=["نزّل Craft Anything من GitHub (ماك وويندوز)",
                  "لازم Claude Code يكون مسجّل دخول على جهازك",
                  "اختار A website، حط رابط الموقع، وقلّه شنو تريد مثله وشنو تغيّر",
                  "اضغط Start: يدرس الموقع، يبني، ويقارن لحد ما يقرب"],
        links=[("Craft Anything على GitHub", "https://github.com/storytold/craft-anything"),
               ("موقع Salis اللي جربت عليه", "https://salis-iq.com")],
        note_ar="جربه بس على موقعك، أو موقع عندك إذن صاحبه. لكل موقع حقوق: خلّيه يلهمك، لا تنسخه."),
    "DgwUt5_RImP": reel(
        "lecture-video-skill", "حوّل محاضرتك لفيديو تعليمي بالرسم مع Claude", piece="2026-12-08-lecture-to-video-skill",
        intro_ar="الخطوات ويا سكل arabic-lecture-video. الملف بالرابط تحت.",
        steps_ar=["نزّل ملف السكل arabic-lecture-video (ZIP)",
                  "بكلود شغّل Code execution من Settings ← Capabilities",
                  "Customize ← Skills ← Upload a skill، واختار الملف",
                  "ارفع محاضرتك PDF أو سلايدات، وقلّه: حوّلها إلى فيديو تعليمي",
                  "الصوت: سجّل صوتك ويا المحاضرة، أو خلّي Gemini يسجّلها بصوت إي آي"],
        prompts=[("بعد ما ترفع المحاضرة", "حوّلها إلى فيديو تعليمي")],
        links=[("تنزيل السكل arabic-lecture-video (ZIP)",
                "https://github.com/mohammeddal/ai-skills/raw/main/downloads/arabic-lecture-video.zip"),
               ("Gemini", "https://gemini.google.com")],
        note_ar="راجع كل شي قبل ما تشاركه ويا طلابك."),
    "Dg4X_R4o7DU": reel(
        "gemini-sees-your-screen", "Gemini يشوف شاشتك ويقول لك وين تدوس",
        piece="2026-12-11-gemini-live-sees-your-screen",
        intro_ar="لأهلك، للطالب، ولأي واحد فتح تطبيق جديد وما عرف يستخدمه:",
        steps_ar=["افتح جيميناي واختار لايف (Live)",
                  "اضغط + وبعدين مشاركة الشاشة (Screen share)، ووافق",
                  "افتح التطبيق اللي تريده واسأله بالعربي: وين أدوس؟",
                  "ولمّا تخلّص، دوس الزر الأحمر حتى ما يشوف شاشتك"],
        prompts=[("يعلّمك على تطبيق", "علّمني على هذا التطبيق خطوة خطوة، وانتظرني بعد كل خطوة"),
                 ("يترجم لك الصفحة", "ترجم لي هاي الصفحة للعربي"),
                 ("يدلّك على الزر", "أريد أزيل خلفية الفيديو، وين أدوس؟")],
        links=[("Gemini", "https://gemini.google.com")],
        note_ar="جيميناي يشوف كل شي على شاشتك، حتى الإشعارات. شغّل عدم الإزعاج قبل ما تبدأ، ولا تفتح شي خاص. والترجمة يقولها بصوته، ما يغيّر الكتابة اللي على الصفحة."),
    "DheBs7wMyhB": reel(
        "five-names", "خمس خطوات تاخذ بيها جواب أحسن من ChatGPT",
        piece="2026-12-27-names-behind-ai",
        intro_ar="خمس خطوات من فيلم «خمس أسماء»، كل وحدة وراها اسم وقصة. وهذا الكلام اللي تكتبه 👇",
        steps_ar=["قسّم طلبك خطوات، لا تطلب كلشي مرة وحدة",
                  "وضّح شتريد، ولمنو، وشگد",
                  "اختبره، واسأله عن المصدر",
                  "صحّحله، وگله وين غلط وليش",
                  "انطيه أمثلة تعجبك"],
        prompts=[("١ قسّم", "علّمني إنگليزي على ثلاث خطوات: كلمات، بعدها جمل، بعدها محادثة. ابدأ بالخطوة الأولى بس، وانتظرني."),
                 ("٢ وضّح", "اكتبلي رسالة شكر للمدير، خمس أسطر."),
                 ("٣ اختبر", "شنو مصدرك؟"),
                 ("٤ صحّح", "الرسالة طويلة، خلّيها سطرين."),
                 ("٥ انطي أمثلة", "هذني مثالين يعجبوني: [الصق المثالين هنا]. سوّيلي واحد مثلهم.")],
        links=[("شات جي بي تي", "https://chatgpt.com")],
        note_ar="حتى لو انطاك مصدر، افتحه وتأكد منه بنفسك."),
}

# PENDING: reels and posts that are in Buffer but not posted yet: slug -> reel(..., piece="<piece>").
# Write the entry when the piece goes into Buffer (same time as the caption), and give its skills
# reel="<slug>". Nothing here shows on the website. Once it is posted, move the entry into REELS under
# its Instagram code (the skills keep reel="<slug>"; it still resolves). --check says when it is posted.
PENDING = {
    "same-name": reel(
        "same-name", "Claude يعطيك نفس الاسم اللي عطاه لغيرك؟",
        piece="2026-12-28-claude-same-name-for-everyone",
        intro_ar="الحل: مهارة اسمها antialgorithm، تخلّي كلود يهرب من أول جواب يجي بباله.",
        steps_ar=["نزّل المهارة من GitHub: Code ثم Download ZIP. فكّ الضغط، سمّي الفولدر antialgorithm، واضغطه ZIP من جديد",
                  "بموقع كلود: Plugins ثم Add ثم Upload plugin، وارفع الملف. إذا القائمة عندك Customize: Skills ثم + ثم Upload a skill",
                  "كل سيشن تفتحه وتطلب بيه فكرة جديدة، اكتب بآخر طلبك «استخدم مهارة antialgorithm»",
                  "لا تكتب «اقترح لي أسماء» وبس. انطيه قصة، وزوّدها بمعلومات عن مشروعك"],
        prompts=[("بدّل القصة بقصتك", "اقترح خمس أسماء لكوفي شوب صغير، فتحه أبوي بعد التقاعد، كان سائق قطار، والمحل ضيق وطويل. استخدم مهارة antialgorithm")],
        links=[("مهارة antialgorithm", "https://github.com/mankidev/antialgorithm"),
               ("كلود (Claude)", "https://claude.ai")],
        note_ar="شغّل Code execution and file creation من إعدادات كلود حتى تشتغل المهارات. جرّبنا المهارة بـClaude Code، وخطوات الرفع من صفحة مساعدة كلود. ومو كل اسم يطلع حلو: اختار إنت، وتأكد محد مسجّله قبلك."),
    "calorie-notebook": reel(
        "calorie-notebook", "Claude يحسب سعرات أكلك من صورة، ويسجّلها",
        piece="2026-12-28-calorie-sheet-artifact",
        intro_ar="صوّر وجبتك، وكلود يحسب سعراتها ويكتبها بدفتر خاص إلك.",
        steps_ar=["افتح «دفتر السعرات» من الرابط هنا بالمتصفح، واضغط Duplicate، وتصير نسخة إلك",
                  "افتح نسختك من Artifacts بكلود، وصوّر صحنك قبل ما تاكل",
                  "آخر اليوم اضغط «اسأل كلود»، ويقلّك شنو رفع الرقم",
                  "افتح Chat وقول لكلود شنو تضيف لنسختك، على ذوقك"],
        prompts=[("تضيف لنسختك", "ضيف عدّاد لكلاصات الماي")],
        links=[("دفتر السعرات", "https://claude.ai/artifact/TNxRfTfH9LnUeQ7B75fovd"),
               ("كلود (Claude)", "https://claude.ai")],
        note_ar="الرقم تقريبي، مو نصيحة طبية. عندك حالة صحية؟ اسأل طبيبك. الحفظ بحسابك يحتاج الاشتراك المدفوع."),
    "living-book": reel(
        "living-book", "صوّر الفصل، وClaude يسوي منه كتاب تفاعلي",
        piece="2026-12-28-living-book",
        intro_ar="للمدرسين: صوّر الفصل أو ارفع PDF، ويطلع لك كتاب بيه شرح ورسوم وأسئلة.",
        steps_ar=["شوف Explore داخل كلود: أدوات وألعاب جاهزة سوّوها ناس. إذا تعجبك وحدة اضغط Make your own، وتصير نسخة إلك",
                  "افتح أداة «الكتاب الحي» من الرابط هنا، واضغط Duplicate، وتصير نسخة إلك",
                  "صوّر الفصل، أو ارفع PDF وهذا أفضل، واختار المرحلة، ويطلع لك كتاب",
                  "راجع دائماً ورا كلود، لأنه يغلط",
                  "طوّر نسختك بالستايل والألوان اللي تعجبك: افتح Chat وقول لكلود شنو تضيف"],
        prompts=[("تضيف لعبة لنسختك", "ضيف لعبة مراجعة بنهاية كل كتاب")],
        links=[("الكتاب الحي", "https://claude.ai/artifact/Qbjy35WRBYUdPzG7otbMKa"),
               ("كلود (Claude)", "https://claude.ai")],
        note_ar="راجع كل صفحة قبل ما تعطيها لطلابك."),
    "ai-moves-your-camera": reel(
        "ai-moves-your-camera", "شلون تخلّي Google Flow يحرّك كاميرتك",
        piece="2026-12-26-ai-moves-your-camera",
        intro_ar="صوّر فيديو عادي والكاميرا ثابتة، وخلّي فلو يحرّكها أو يبدّل المكان وراك.",
        steps_ar=["صوّر فيديو قصير، والكاميرا ثابتة بمكانها",
                  "افتح Google Flow، وارفع الفيديو",
                  "انسخ وحدة من الجمل اللي جوّه، واكتبها ويا الفيديو",
                  "اضغط السهم، وانتظر النتيجة"],
        prompts=[("ارجع بالكاميرا، والملعب", "الباب اللي وراي ينفتح، ويطلع وراه ملعب كرة قدم ضخم بالليل مليان ناس وأضوية. ارجع بالكاميرا لورا"),
                 ("لفّ بالكاميرا، وسطح البرج", "غيّر بس الخلفية: أنا واقف فوق سطح برج عالي وقت الغروب، والمدينة تحتي وأضويتها تشتغل. لفّ بالكاميرا حولي بهدوء"),
                 ("من الشباك مثل الدرون", "اطلع بالكاميرا من الشباك، وارتفع مثل الدرون")],
        links=[("Google Flow", "https://flow.google.com/")],
        note_ar="بس انتبه: فلو يرسم الفيديو من جديد، حتى وجهك. آني رجّعت وجهي الحقيقي بالمونتاج. وتعديل فيديوهاتك مو متوفر بأوروبا وبريطانيا."),
    "huda-kattan": reel(
        "huda-kattan", "شلون تسوي فيديو سينمائي مثل هذا بـ Claude؟",
        piece="2026-12-25-say-her-name",
        intro_ar="قصة هدى قطان بصوتها هي، ومشاهد الأكشن بنيناها بـ Blender وHiggsfield. هاي الأدوات والخطوات 👇",
        steps_ar=["اكتب القصة ويا Claude، وخلّيه يدوّر مصدر لكل معلومة.",
                  "سوّي صورة لكل مشهد بـ ImageGen من ChatGPT، حتى تشوف الألوان والستايل قبل الحركة.",
                  "خلّي Claude Code أو Codex يبني حركة الكاميرا بـ Blender، بمجسّمات رمادية بسيطة.",
                  "ارفع الفيديو الرمادي والصور على Higgsfield، واختار Motion Control. هو يحوّلها لمشهد سينمائي.",
                  "ركّب المشاهد ويا الصوت الحقيقي والترجمة والموسيقى. هذا الفيلم تركّب بـ Codex."],
        prompts=[("لـ Higgsfield، ويا الفيديو الرمادي والصور", "Match the supplied VIDEO's camera motion, action, screen direction, cut points and speed ramps exactly. The IMAGES define the final photographic look in chronological order. Rebuild every surface from the images. Real live-action 35mm look, natural motion blur and shallow focus.")],
        links=[("كلود كود (Claude Code)", "https://claude.ai/download"),
               ("كودكس (Codex) من ChatGPT", "https://chatgpt.com/codex"),
               ("بلندر (Blender)", "https://www.blender.org/download/"),
               ("Higgsfield", "https://higgsfield.ai")],
        note_ar="صوت هدى ومقابلتها وصور طفولتها حقيقية، من فيلم سيفورا عن قصتها. مشاهد الأكشن خيالية ومصنوعة بالذكاء الاصطناعي."),
    "one-man-company": reel(
        "one-man-company", "شلون تسوي فريق موظفين من Claude وإنت المدير",
        piece="2026-12-24-one-man-company",
        intro_ar="شايل شغلك وحدك؟ واحد يكتب الإعلان، واحد يحسب الكلفة، وواحد يراجع وراهم.",
        steps_ar=["نزّل تطبيق Agency Agents",
                  "اختار الوظيفة، أكثر من ٢٠٠",
                  "اضغط Install",
                  "اختار Claude Code",
                  "اكتب لكلود كود شغلتك، وقلّه منو يكتب، ومنو يحسب، ومنو يراجع وراهم"],
        prompts=[("مثال: محل قهوة", "أريد أفتح محل قهوة صغير الشهر الجاي. الميزانية كلها ١٥٬٠٠٠ دولار. الإيجار ٩٠٠ دولار بالشهر، وأشتغل لوحدي ويا عامل واحد راتبه ٦٠٠ دولار. سعر الكوب ٣ دولار، وكلفة المواد بيه ٨٠ سنت. ماكينة القهوة ٤٬٥٠٠ دولار، والديكور والأثاث ٥٬٠٠٠ دولار. شغّل ثلاثة موظفين: ١) Ad Creative Strategist يكتب إعلان الافتتاح. ٢) Financial Analyst يحسب كم كوب لازم أبيع باليوم حتى ما أخسر، وهل الميزانية تكفي. ٣) Bookkeeper & Controller يراجع شغل الاثنين، ويدوّر على الغلط. وبعدين اجمعلي النتيجة بصفحة وحدة بالعربي.")],
        links=[("تطبيق Agency Agents", "https://agencyagents.app"),
               ("كلود كود (Claude Code)", "https://claude.ai/download")],
        note_ar="بس انتبه: هذولا مو ناس حقيقيين، هذا كلود يلبس قبعات مختلفة. ويحتاج اشتراك مدفوع، وللأسئلة البسيطة كلود وحده يكفي."),
    "files-become-a-map": reel(
        "files-become-a-map", "شلون تحوّل ملفاتك المخربطة لخريطة بـClaude وChatGPT",
        piece="2026-12-20-setup-series/08-files-become-a-map/reel",
        intro_ar="ملفات حاسبتك مخربطة؟ كلود يرتبها ويحولها إلى خريطة. بس ثلاث خطوات:",
        steps_ar=["نزّل أوبسيديان (Obsidian)، وافتح بيه فولدر ملفاتك: Open folder as vault",
                  "افتح كلود كود (Claude Code) على نفس الفولدر، واكتبله الطلب الأول اللي جوّه",
                  "افتح كودكس (Codex) من ChatGPT على نفس الفولدر، وقله: ابدي من الخريطة"],
        prompts=[("لكلود", "سويلي لكل ملف ملاحظة، واربطلي اللي يشابهون مع بعض، وسوّي ملاحظة اسمها الخريطة، توصلني لكل شي"),
                 ("لكودكس", "ابدي من الخريطة")],
        links=[("أوبسيديان (Obsidian)", "https://obsidian.md/download"),
               ("كلود كود (Claude Code)", "https://claude.ai/download"),
               ("كودكس (Codex) من ChatGPT", "https://chatgpt.com/codex")],
        note_ar="بس انتبه: كلود يحتاج اشتراك مدفوع. ولا تحط بهذا الفولدر شغلات حساسة ولا باسوردات."),
    "expert-in-anything": reel(
        "expert-in-anything", "شلون تصير خبير بأي مجال بـClaude",
        piece="2026-12-22-expert-in-anything",
        intro_ar="كلود يتعلم من خمس خبراء، ويسويلك من كلامهم مهارة.",
        steps_ar=["اختار أقل شي خمس فيديوهات يوتيوب، لناس خبراء بموضوعك",
                  "نصّب بكلود سكل Gemini NotebookLM، وانطيه اللينكات",
                  "قوله: جيب السكريبت مال هاي الفيديوهات، اتعلم من عندهم، وسويلي مهارة",
                  "اسأله، أو اطلب منه شغل"],
        prompts=[("الخطوة الثالثة", "جيب السكريبت مال هاي الفيديوهات، اتعلم من عندهم، وسويلي مهارة")],
        links=[("كلود", "https://claude.ai"), ("Gemini Notebook (نوتبوك إل إم)", "https://notebook.google.com"),
               ("السكلز بكلود، من صفحة المساعدة", "https://support.claude.com/en/articles/12512180-use-skills-in-claude")],
        note_ar="تريد لفل أعلى؟ نفس الطريقة ويا كورس إنت مشتريه."),
    "share-your-skill": reel(
        "share-your-skill", "شلون توصّل خبرتك بـClaude لزميلك، برابط واحد",
        piece="2026-12-20-setup-series/20-share-your-skill/reel",
        intro_ar="كلود يعرف شغلك، بس كلود زميلك أول يوم دوام. ثلاث خطوات، وتوصّل له خبرتك برابط:",
        steps_ar=["قول لكلود كود: حوّل هاي المهارة لإضافة جاهزة لجيت هاب. والمهارة هي ورقة بيها طريقة شغلك",
                  "ارفعها على جيت هاب. مثل خزانة، ومفتاحها هو رابط",
                  "زميلك يفتح الإضافات بكلود، يحط الرابط، ويضغط إضافة"],
        prompts=[("المهارة", "هذا تقرير عجب المدير واعتمده. سوّيلي من عنده مهارة تكتب التقرير بنفس الطريقة، كل مرة أطلب من عندك هذا الشي."),
                 ("الفحص قبل المشاركة", "افحص هالمجلد قبل ما أرفعه، وسوّي له إكسبورت. تأكد: بيه باسورد؟ بيه اسم زبون؟ بيه أرقام لازم أغيّرها؟"),
                 ("الإضافة", "حوّل هاي المهارة لإضافة جاهزة لجيت هاب، حتى زميلي يضيفها برابط."),
                 ("تأكد منها", "افحص الإضافة، وتأكد إنها سليمة وصحيحة."),
                 ("الرفع", "ارفعها على جيت هاب، مستودع جديد، وانطيني الرابط.")],
        links=[("كلود", "https://claude.ai"), ("جيت هاب (GitHub)", "https://github.com"),
               ("الإضافات بكلود، من صفحة المساعدة", "https://support.claude.com/en/articles/13837440-use-plugins-in-claude")],
        note_ar="بس انتبه: الرابط العام يفتحه الكل، فلا باسورد ولا أسماء زبائن."),
    "claude-3d-car": reel(
        "claude-3d-car", "سيارة ثري دي ببرومت، سوّاها Claude Opus 5.6",
        piece="2026-12-21-claude-opus-5-6",
        intro_ar="كلود ديزاين يبني السيارة قدامك، وبعدين تقدر تغيّر اللون، وتشغّل الأضوية، وتفتح الأبواب.",
        steps_ar=["افتح كلود، وروح للآرتيفاكتس",
                  "اختار ديزاين",
                  "اكتب شنو تريد، وشوف التصميم قدامك",
                  "غيّر الألوان، شغّل الأضوية، وافتح الأبواب"],
        prompts=[("برومت السيارة", 'صمّم لي سيارة رياضية ثلاثية الأبعاد تبين حقيقية، كأنها صورة من إعلان سيارات، مو لعبة ومو كارتون.\n\nالتصميم: سيارة كوبيه ببابين، شكل أصلي من عندك، بدون أي شعار أو اسم شركة. نسب سيارة حقيقية: الطول حوالي 4.5 متر، العرض 1.9، الارتفاع 1.25، والعجلات كبيرة وتملي مكانها.\nالهيكل: سطوح منحنية وناعمة ومتصلة، مو مكعبات مدوّرة. خط كتف واضح، رفارف عريضة، وفواصل رفيعة حول الأبواب وغطاء المحرك.\nالمواد: صبغ أحمر غامق معدني فوقه طبقة لمّاعة، زجاج غامق تشوف منه المقاعد والمقود، إطارات مطاط بنقشة، جنوط معدن وراها أقراص الفرامل، وأضوية بيها عدسات وتفاصيل من جوّا.\nالإضاءة: استوديو تصوير غامق، لوحات ضوء طويلة فوق السيارة وعلى الجوانب تنعكس خطوط على الصبغ، ظل ناعم تحت العجلات، وأرضية تعكس السيارة شوي.\nاللوحة: عمودية 720 في 1280. الكاميرا واطية ومن زاوية الأمام، والسيارة تملي عرض اللوحة وما ينقطع منها شي.\nالحركة: تبدي بالظلام، تشتغل الأضوية الأمامية، بعدها تنوّر الاستوديو والكاميرا تدور حواليها ببطء.\nالتحكم: أسحب حتى أدوّرها. أزرار بالعربي: الأبواب، الأضوية، اللون. وشريط يفكك السيارة قطعة قطعة ويرجع يركبها.\n\nابنيها قدامي على مراحل، وكل مرحلة تظهر على اللوحة: الاستوديو، العجلات، الهيكل، الزجاج والمقصورة، الأضوية، وبعدها الحركة.\nقبل ما تخلص، صوّرها من الأمام والجنب والخلف ومن زاوية الأمام، وقارنها بسيارة حقيقية: النسب، الانعكاسات، الفراغات، والعجلات. صلّح أي شي يبين لعبة. خذ وقتك، الجودة أهم من السرعة.'),
                 ("إذا طلعت تبين لعبة", 'لسه تبين لعبة. خلي الهيكل سطح واحد منحني، كبّر العجلات، نزّل السقف، وخلي لوحات الضوء تنعكس خطوط طويلة على الصبغ. صوّرها من الجنب وقارنها بسيارة حقيقية قبل ما ترجع لي.')],
        links=[("كلود", "https://claude.ai")],
        note_ar="السيارة اللي بالفيديو أخذت كم جولة تصليح، والنتيجة تختلف من مرة لمرة."),
    "claude-editing-tools": reel(
        "claude-editing-tools", "Claude يمنتج فيديوهاتك، وهاي كل الأدوات اللي تحتاجها",
        piece="2026-12-20-setup-series/01-how-i-edit/reel-3-cart",
        intro_ar="أول شي المدير، كلود كود (Claude Code): إنت تحچي وياه، وهو يشغّل كل أداة.",
        steps_ar=["ما تنصّب الأدوات إنت: اكتب لكلود ينصّبها",
                  "الترجمة: الأوقات من ويسبر (Whisper)، والكلمات من نصك",
                  "بطاقة متحركة: كلود يرسمها بصفحة ويب، ويصوّرها ببلاي رايت (Playwright)",
                  "مشهد كامل، مو بطاقة؟ هنا تستخدم بلندر (Blender)، وبعدها تنحط فوق الفيديو",
                  "وبالأخير خلّيها كلها مهارة وحدة، تعيد هاي كل مرة"],
        prompts=[("التنصيب", "نصّبلي إف إف إم بيك وويسبر"),
                 ("الترجمة", "الأوقات من ويسبر، والكلمات من النص مالتي"),
                 ("البطاقة", "سوّيلي بطاقة متحركة، ارسمها بصفحة ويب، وصوّرها ببلاي رايت، بعيدة عن وجهي"),
                 ("المشهد", "ابنيلي عربانة تسوق ببلندر، بضوء ناعم وظل، وبخلفية شفافة")],
        links=[("كلود كود (Claude Code): المدير، يشغّل كل الأدوات", "https://claude.ai/download"),
               ("إف إف إم بيك (FFmpeg): يقص ويلزق ويطلّع الفيديو النهائي", "https://github.com/FFmpeg/FFmpeg"),
               ("ويسبر (Whisper): يسمع الفيديو ويكتب كل كلمة بوقتها", "https://github.com/openai/whisper"),
               ("بلاي رايت (Playwright): يصوّر صفحة الويب صورة صورة", "https://github.com/microsoft/playwright-python"),
               ("بلندر (Blender): مشاهد ثلاثية الأبعاد بضوء وظل", "https://github.com/blender/blender")],
        note_ar="كل خطوة من التنصيب تلقاها بفيديو قناتي على اليوتيوب."),
    "ai-engineer-five-questions": reel(
        "ai-engineer-five-questions", "قبل ما تبني تطبيق بـClaude أو ChatGPT، اسأل هاي الخمسة",
        piece="2026-12-14-ai-brain-and-body",
        intro_ar="بهاي الطريقة يفكر مهندس الذكاء الاصطناعي بأي مشروع:",
        steps_ar=["شنو قدرات الدماغ؟",
                  "منين يحس بالعالم؟",
                  "شنو لازم يتذكر؟",
                  "شنو يسوي بإيده؟",
                  "على أي مشكلة تركّبها؟"],
        note_ar="كمثال، تكسي بدون سايق: عيونه الكاميرات والرادار، ذاكرته الخريطة، وإيده الستيرنگ والبريك. الصور: سيارة Waymo تصوير 9yz (CC BY 4.0)، ونموذج الدماغ من BodyParts3D © DBCLS (CC BY 4.0)."),
    "astra-pixelated-face": reel(
        "astra-pixelated-face", "يقدر ChatGPT يرجّع وجهك المبكسل؟",
        piece="2026-12-19-ai-unblurs-your-face",
        intro_ar="يقولون بالفيديوهات إي. جرّبتها بنفسي على شات جي بي تي أسترا: عرف السماعات من فيديو مبكسل، بس ما رجّع الوجه. وإذا تريد ترتاح، هيج تغطّي الوجه:",
        steps_ar=["لا تسوّي الوجه بيكسلز",
                  "غطّيه كله بإيموجي أو بمربع أسود",
                  "إذا فيديو، خلّي الغطاء على الوجه بكل فريم",
                  "راجع الصورة أو الفيديو بعد الحفظ، قبل ما تنشر"],
        links=[("ChatGPT", "https://chatgpt.com")],
        note_ar="إذا نفس الصورة أو الفيديو موجود بالإنترنت بدون بكسلة، البحث العكسي يلقاه. والـ١٠٪ تقديري للتشابه بعيني، مو قياس دقّة أسترا."),
    "claude-home-widgets": reel(
        "claude-home-widgets", "تنسى؟ خلّي Claude يذكّرك من شاشة موبايلك",
        piece="2026-12-19-claude-home-screen-widgets",
        intro_ar="طالب، صاحب محل، موظف، مدرّس، أو عندك صديق ناسي السلفة: كل واحد إله شاشة غير. اكتب لكلود شنو تريده يذكّرك بيه، وبعدها حطّه على شاشتك:",
        steps_ar=["افتح تطبيق Claude بالموبايل واكتبله الطلب اللي جوّه",
                  "ضغطة طويلة على الشاشة، وبعدها «تعديل» (Edit)",
                  "«إضافة أداة» (Add Widget)، واختار Claude",
                  "اسحب إلى Widgets واضغط «إضافة أداة» (Add Widget)",
                  "اضغط Choose واختار الويدجت مالتك"],
        prompts=[("اكتبله 👇", "سوّيلي ويدجت لشاشتي يعدّ الأيام من يوم السلفة، ٨ تشرين الثاني ٢٠٢٦، وبعد سنة يكتب «كل عام والسلفة بألف خير»")],
        links=[("الويدجت من Claude", "https://claude.com/resources/articles/make-widgets"),
               ("الخطوات من Claude", "https://support.claude.com/en/articles/18999074-make-your-own-home-screen-widgets-with-claude-for-ios")],
        note_ar="بدّل التاريخ بتاريخ السلفة مالتك. بعده تجريبي وبالاشتراك المدفوع (Pro أو Max أو Ultra)، ويحتاج iOS 26.4 أو أحدث وآخر تحديث لتطبيق Claude. كلود ما يحزر: إنت تزوده بالكلمات والأرقام."),
    "chatgpt-brings-company-orders": reel(
        "chatgpt-brings-company-orders", "٣ جمل بـChatGPT تجيب لمطعمك طلبات شركات",
        piece="2026-12-09-chatgpt-brings-company-orders",
        intro_ar="بتشات جي بي تي اختار Work من فوق (من اشتراك بلس وفوق)، وقلّه هاي الجمل الثلاث، وحدة ورا وحدة:",
        steps_ar=["دوّر على الشركات والمدارس والقاعات القريبة من مطعمك",
                  "رسالة قصيرة باسم كل وحدة، تعرض وجبات للموظفين أو ضيافة للمناسبات",
                  "جدول تتابع بيه: منو أرسلتله، ومنو ردّ"],
        prompts=[("الأولى", "دوّرلي ٣٠ شركة أو مدرسة أو قاعة قريبة من مطعمي بمنطقة [اسم منطقتك]، تسوي اجتماعات أو مناسبات كبيرة"),
                 ("الثانية", "لكل وحدة، اكتبلي رسالة قصيرة باسمها، تعرض وجبات للموظفين أو ضيافة للمناسبات"),
                 ("الثالثة", "سوّيلي جدول: الاسم، رقم التلفون، أرسلتلهم لو لا، ردّوا لو لا")],
        links=[("ChatGPT", "https://chatgpt.com"),
               ("ChatGPT Work من OpenAI", "https://openai.com/index/chatgpt-for-your-most-ambitious-work")],
        note_ar="تأكد من كل رقم وكل اسم قبل ما ترسل: أحياناً يألّف. بالاشتراكات الأقل، Work محدود وبس على تطبيق الكمبيوتر."),
    "claude-edits-my-videos": reel(
        "claude-edits-my-videos", "ست مشاكل بالمونتاج، وأداة لكل وحدة (Claude Code)",
        piece="2026-12-20-setup-series/01-how-i-edit",
        intro_ar="تقطّع فيديوهاتك بإيدك؟ كلود يقطعها بجملة وحدة. هذا شلون أسوي المونتاج مالتي: كل أداة بفيديوهاتي، وشنو تسوي، وكلود كود يشغّلها. تحتاج كمبيوتر ماك أو ويندوز، وتطبيق كلود باشتراك مدفوع.",
        steps_ar=["حط فيديوك ونصه بفولدر واحد، وافتح الفولدر بكلود كود (Claude Code)",
                  "لا تنصّب الأدوات إنت: اكتب لكلود ينصّب إف إف إم بيك (FFmpeg) وويسبر (Whisper)، واطلب منه يشرحلك كل خطوة قبل ما ينفذها",
                  "القص: آخر قراءة كاملة لكل جملة، وعلى صوت الغرفة، مو بنص الكلمة",
                  "المراجعة: قطّع الفيديو عند كل قصة، واسمع كل قطعة وحدها. وبعدها اسمع إنت",
                  "الترجمة: الأوقات من ويسبر، والكلمات من نصك",
                  "البطاقات المتحركة: صفحة ويب يرسمها كلود، وبلاي رايت (Playwright) يصوّرها صورة صورة",
                  "مشهد كامل؟ بلندر (Blender). والخلفية الخضرا؟ كوريدور كي (CorridorKey)",
                  "وبالأخير، احفظ كل اللي سويته مهارة، اسمها مونتاجي"],
        prompts=[("التنصيب", "نصّبلي إف إف إم بيك، النسخة الكاملة، اللي تقدر تكتب ترجمة على الفيديو. وأداة ويسبر، اللي تحوّل الكلام العربي لنص. واشرحلي كل خطوة، قبل ما تسويها."),
                 ("القص", "هذا فيديوي، وهذا النص اللي قريته. كل جملة، قريتها أكثر من مرة. خلّي آخر قراءة كاملة، لكل جملة، وقص الباقي، وكل سكتة. وقص على صوت الغرفة، مو بنص الكلمة. وسوّي نسخة جديدة، لا تمسح الأصلي."),
                 ("الصوت", "طابق صوت المايك ويا حركة الشفايف."),
                 ("المراجعة", "قطّع الفيديو المقصوص، عند كل قصة. واسمع كل قطعة، وحدها. وإذا كلمة مكررة، أو جملة ناقصة، قلّي وين."),
                 ("الترجمة", "خذ أوقات الكلام من ويسبر، بس الكلمات، خذها من النص اللي قريته."),
                 ("البطاقة", "سوّيلي بطاقة متحركة، بأول الفيديو، مكتوب بيها: أربع قراءات، صارت وحدة. ارسمها بصفحة ويب، وصوّرها ببلاي رايت، وركّبها على الفيديو، بعيدة عن وجهي."),
                 ("بلندر", "ابنيلي عربانة تسوق ببلندر، بضوء ناعم وظل، وبخلفية شفافة."),
                 ("المهارة", "سوّي من كل اللي سويناه، مهارة، اسمها: مونتاجي."),
                 ("الفيديو الجاي", "هذا الفيديو الأساسي. استخدم مهارة مونتاجي، ومنتج الفيديو على أساسها.")],
        links=[("كلود كود (Claude Code): المدير، يشغّل كل الأدوات", "https://claude.ai/download"),
               ("هوم برو (Homebrew): ينصّب الأدوات على الماك", "https://github.com/Homebrew/brew"),
               ("إف إف إم بيك (FFmpeg): يقص ويلزق ويطلّع الفيديو النهائي", "https://github.com/FFmpeg/FFmpeg"),
               ("FFmpeg: النسخة الكاملة للماك", "https://formulae.brew.sh/formula/ffmpeg-full"),
               ("FFmpeg لويندوز", "https://www.gyan.dev/ffmpeg/builds/"),
               ("ويسبر (Whisper): يسمع الفيديو ويكتب كل كلمة بوقتها", "https://github.com/openai/whisper"),
               ("Whisper الأسرع على ماك آبل", "https://github.com/ml-explore/mlx-examples"),
               ("بلاي رايت (Playwright): يصوّر صفحة الويب صورة صورة", "https://github.com/microsoft/playwright-python"),
               ("جي ساب (GSAP): يحرّك العناصر بنعومة", "https://github.com/greensock/GSAP"),
               ("بيلو (Pillow): البطاقات الثابتة والكتابة العربية", "https://github.com/python-pillow/Pillow"),
               ("بلندر (Blender): مشاهد ثلاثية الأبعاد بضوء وظل", "https://github.com/blender/blender"),
               ("ثري جي إس (three.js): المشهد الثلاثي بالمتصفح", "https://github.com/mrdoob/three.js"),
               ("خط المراعي (Almarai): خط الترجمة", "https://fonts.google.com/specimen/Almarai"),
               ("كوريدور كي (CorridorKey): يشيل الخلفية الخضرا", "https://github.com/nikopueringer/CorridorKey"),
               ("أوبن سي في (OpenCV): يقيس حركة الصورة", "https://github.com/opencv/opencv-python"),
               ("نمباي (NumPy): حسابات الصوت", "https://github.com/numpy/numpy"),
               ("سايباي (SciPy): حسابات الصوت", "https://github.com/scipy/scipy")],
        note_ar="لا تنصّبها كلها مرة وحدة. الأسبوع الأول: إف إف إم بيك وويسبر، حتى تسمع وتقطع صحيح. الثاني: الترجمة من نصك. الثالث: بطاقة وحدة ببلاي رايت. الرابع: احفظها مهارة. وبلندر آخر شي، لأنه صعب وياخذ وقت. كلود كود يسوي الشغل، بس الذوق والقرار النهائي إلك. واقرا رخصة كوريدور كي قبل الشغل التجاري."),
}

GROUPS = [
    dict(id="do", name_ar="ماذا تريد أن تفعل؟"),
    dict(id="job", name_ar="حسب مهنتك"),
    dict(id="level", name_ar="من أين تبدأ؟"),
]

# keywords_ar: extra words the website search matches for every skill in the tile.
TILES = [
    dict(id="start", group="level", name_ar="أبدأ من الصفر"),
    dict(id="video", group="do", name_ar="أصنع فيديو", keywords_ar="مونتاج موشن"),
    dict(id="study", group="do", name_ar="أدرس وأتعلم"),
    dict(id="accountant", group="job", name_ar="أنا محاسب"),
    dict(id="lawyer", group="job", name_ar="أنا محامي"),
    dict(id="dentist", group="job", name_ar="طبيب أسنان"),
    dict(id="design", group="do", name_ar="أرسم وأصمم"),
    dict(id="save", group="level", name_ar="أوفّر استخدامي"),
    dict(id="decide", group="do", name_ar="أفكّر وأقرر"),
    dict(id="market", group="do", name_ar="أسوّق مشروعي"),
    dict(id="build", group="do", name_ar="برامج وألعاب"),
]

PAGES = [
  {
    "slug": "same-name",
    "title_ar": "أفكار وأسماء مختلفة من كلود (antialgorithm)",
    "title_en": "Different names and ideas from Claude (antialgorithm)",
    "list_ar": "antialgorithm", "list_en": "antialgorithm",
    "skills": [
      dict(name="antialgorithm", reel="same-name", tiles=["market", "design"], by="mankidev", repo="mankidev/antialgorithm", stars=None, licence="MIT",
           what_ar="تجعل كلود يبتعد عن أول جواب يخطر بباله في الأسماء والأفكار والشعارات والبوسترات.",
           what_en="Steers Claude away from its first, most average pick for names, ideas, logos and posters.",
           where_ar=CC_APP_AR, where_en=CC_APP_EN,
           cc=["/plugin install antialgorithm --marketplace mankidev/antialgorithm"],
           app_ar="من صفحة المستودع اضغط <span dir=\"ltr\">Code › Download ZIP</span>. فكّ الضغط، سمّ المجلد <span dir=\"ltr\">antialgorithm</span>، واضغطه من جديد، ثم ارفعه من <span dir=\"ltr\">Plugins › Add › Upload plugin</span>.",
           app_en="On the repo page press Code › Download ZIP. Unzip it, rename the folder to antialgorithm, zip it again, then upload it in Plugins › Add › Upload plugin.",
           needs_ar="في تطبيق كلود: تفعيل <span dir=\"ltr\">Code execution and file creation</span> من <span dir=\"ltr\">Settings › Capabilities</span>.",
           needs_en="In the Claude app: Code execution and file creation turned on in Settings › Capabilities.",
           try_ar="«اقترح خمس أسماء لكوفي شوب صغير، فتحه أبي بعد التقاعد، كان سائق قطار، والمحل ضيق وطويل. استخدم مهارة antialgorithm»",
           try_en="\"Suggest five names for a small coffee shop my father opened after he retired. He was a train driver, and the shop is long and narrow. Use the antialgorithm skill\"",
           note_ar="اذكر اسم المهارة في كل طلب: في تجربتنا على Claude Code اشتغلت وحدها في مرتين فقط من ١٢ مرة. وتأكد أن الاسم غير مسجّل قبل أن تستخدمه.",
           note_en="Name the skill in every request: in our Claude Code test it started by itself only 2 times out of 12. Check that a name isn't already registered before you use it."),
    ],
  },
  {
    "slug": "one-man-company",
    "title_ar": "فريق موظفين من كلود، وأنت المدير (Agency Agents)",
    "title_en": "A team made of Claude, with you as the manager (Agency Agents)",
    "list_ar": "Agency Agents", "list_en": "Agency Agents",
    "skills": [
      dict(name="Agency Agents", reel="one-man-company", tiles=["market", "accountant"], by="msitarzewski", repo="msitarzewski/agency-agents-app", stars=1237, licence="MIT",
           what_ar="تطبيق فيه أكثر من ٢٠٠ وظيفة جاهزة، يركّبها في Claude Code: واحد يكتب، وواحد يحسب، وواحد يراجع.",
           what_en="An app with more than 200 ready-made jobs that it installs into Claude Code: one writes, one does the numbers, one checks.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["brew install --cask msitarzewski/agency-agents/agency-agents"],
           cc_after_ar="أو نزّل التطبيق من agencyagents.app، بلا أوامر. يعمل على ماك وويندوز ولينكس.",
           cc_after_en="Or download the app from agencyagents.app, no commands needed. It runs on Mac, Windows and Linux.",
           needs_ar="Claude Code باشتراك مدفوع. على الماك: macOS 13 أو أحدث.",
           needs_en="Claude Code on a paid plan. On a Mac: macOS 13 or newer.",
           try_ar="«شغّل Bookkeeper & Controller يراجع هذه الحسابات ويبحث عن الغلط»",
           try_en="\"Run Bookkeeper & Controller to check these numbers and look for mistakes\"",
           note_ar="هؤلاء ليسوا ناساً حقيقيين: كلود واحد بأدوار مختلفة، وقد يغلط المراجع أيضاً. الأسئلة البسيطة يكفيها كلود وحده. ولا تركّب وظيفة Carousel Growth Engine: مكتوبة لتنشر على حساباتك من دون أن تسألك.",
           note_en="These are not real people: it is one Claude in different roles, and the checker can be wrong too. For simple questions, plain Claude is enough. Skip the Carousel Growth Engine job: it is written to post to your accounts without asking you."),
    ],
  },
  {
    "slug": "lesson-into-a-game",
    "title_ar": "حوّل درسك إلى لعبة (Game-Anything)",
    "title_en": "Turn a lesson into a game (Game-Anything)",
    "list_ar": "Game-Anything", "list_en": "Game-Anything",
    "skills": [
      dict(name="Game-Anything", reel="lesson-into-a-game", tiles=["study", "build"], by="HKUDS", repo="HKUDS/Game-Anything", licence="MIT",
           what_ar="يحوّل أي درس أو موضوع تريد أن تتعلمه إلى لعبة تلعبها في المتصفح.",
           what_en="Turns any lesson or topic you want to learn into a game you play in the browser.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["npx --yes game-anything@latest init"],
           cc_after_ar="اكتب الأمر داخل مجلد جديد، ثم افتح المجلد نفسه في Claude Code.",
           cc_after_en="Run it inside a new folder, then open that folder in Claude Code.",
           needs_ar="Node 20.10 أو أحدث. وينزّل التنصيب معه كروميوم و Python و ffmpeg إذا لم تكن عندك.",
           needs_en="Node 20.10 or newer. Setup also downloads Chromium, Python if you need it, and ffmpeg.",
           try_ar="«استعمل ga-start وحوّل هذا الدرس إلى لعبة»، مع نص الدرس",
           try_en="\"Use ga-start to turn this lesson into a game\", with the lesson text",
           note_ar="راجع المعلومات التي في اللعبة مع كتابك.",
           note_en="Check the facts in the game against your textbook."),
    ],
  },
  {
    "slug": "five-beginner-skills",
    "title_ar": "٥ سكلز يبدأ بها كل مبتدئ",
    "title_en": "5 skills every beginner should start with",
    "list_ar": "Humanizer، Skill Creator، Excel، Caveman، PowerPoint",
    "list_en": "Humanizer, Skill Creator, Excel, Caveman, PowerPoint",
    "skills": [
      dict(name="Humanizer", reel="Dgl_IPpNPju", tiles=["start", "market"], by="blader", repo="blader/humanizer", stars=78329, licence="MIT",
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
      dict(name="Skill Creator", reel="Dgl_IPpNPju", tiles=["start"], by="Anthropic", repo="anthropics/skills", stars=205819,
           licence="لكل سكل رخصته داخل مجلده|Each skill carries its own licence in its folder",
           what_ar="يحوّل أي شغل تكرره إلى سكل جاهز، فلا تشرحه لكلود مرة ثانية.",
           what_en="Turns any job you repeat into a ready skill, so you never explain it to Claude again.",
           where_ar=CC_APP_AR, where_en=CC_APP_EN,
           cc=["/plugin marketplace add anthropics/skills", "/plugin install example-skills@anthropic-agent-skills"],
           app_ar="موجود في تطبيق كلود. بعد ما تنتهي من شغلة وتعجبك النتيجة، اطلب منه أن يحوّلها إلى سكل.",
           app_en="Already in the Claude app. When you finish a job and like the result, ask Claude to turn it into a skill.",
           try_ar="«حوّل هذه المحادثة إلى سكل»",
           try_en="\"Turn this chat into a skill\""),
      dict(name="Excel", reel="Dgl_IPpNPju", tiles=["start", "accountant"], by="Anthropic", repo="https://support.claude.com/en/articles/12512180-using-skills-in-claude", stars=None, licence=None,
           what_ar="أعطه أرقامك، فيرجع لك ملف Excel حقيقي بالجداول والمعادلات.",
           what_en="Give it your numbers and it hands back a real Excel file, with tables and formulas.",
           where_ar=CC_APP_AR, where_en=CC_APP_EN,
           cc=["/plugin marketplace add anthropics/skills", "/plugin install document-skills@anthropic-agent-skills"],
           app_ar="موجود في تطبيق كلود. فعّل <span dir=\"ltr\">Code execution and file creation</span> من <span dir=\"ltr\">Settings › Capabilities</span>، ثم اطلب الملف.",
           app_en="Already in the Claude app. Turn on \"Code execution and file creation\" in Settings › Capabilities, then ask for the file.",
           try_ar="«اصنع لي جدول Excel لمصاريف الشهر مع المعادلات»",
           try_en="\"Make me an Excel sheet of this month's expenses, with formulas\""),
      dict(name="Caveman", reel="Dgl_IPpNPju", tiles=["save"], by="Julius Brussee", repo="JuliusBrussee/caveman", stars=125592, licence="Apache-2.0",
           what_ar="يجعل كلود يجاوب بكلام قليل جداً، فيكفيك استخدامك مدة أطول.",
           what_en="Makes Claude answer in very few words, so your usage lasts longer.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add JuliusBrussee/caveman", "/plugin install caveman@caveman"],
           try_ar="<span dir=\"ltr\"><code>/caveman</code></span> ثم اسأل سؤالك",
           try_en="`/caveman`, then ask your question",
           note_ar="مصمّم على الجمل الإنجليزية القصيرة.",
           note_en="Designed around short English phrasing."),
      dict(name="PowerPoint", reel="Dgl_IPpNPju", tiles=["start"], by="Anthropic", repo="https://support.claude.com/en/articles/12512180-using-skills-in-claude", stars=None, licence=None,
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
      dict(name="Bang Motion", reel="DgeVuVdKlcc", tiles=["video"], by="Bang Tutorial", repo="bangtutorial/bang-motion", stars=3607, licence="MIT",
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
      dict(name="Vox Explainer", reel="DgeVuVdKlcc", tiles=["video"], by="CK42BB", repo="CK42BB/vox-explainer-skill", stars=416, licence="MIT",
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
      dict(name="Claude Drawing", reel="DgeVuVdKlcc", tiles=["design"], by="cloveric", repo="cloveric/claude-drawing-skill", stars=603, licence="MIT",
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
      dict(name="ELI5", reel="Dfvvee6xIAb", tiles=["study"], by="Claude community plugins", repo="anthropics/claude-plugins-community", stars=4999, licence="Apache-2.0",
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
      dict(name="Hairline", reel="Dfm81adS3W5", tiles=["design"], by="Lucas Markes", repo="lucasmarkes/hairline", stars=4680, licence="MIT",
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
      dict(name="/watch (claude-video)", reel="Df1Mx_1P8By", tiles=["study"], by="bradautomates", repo="bradautomates/claude-video", stars=23099, licence="MIT",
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
      dict(name="Knowledge Work Plugins", reel="DgW29wbJWD_", tiles=["accountant", "lawyer"], by="Anthropic", repo="anthropics/knowledge-work-plugins", stars=37739, licence="Apache-2.0",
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
      dict(name="Claude for Legal", reel="DgbsWeZAhv-", tiles=["lawyer"], by="Anthropic", repo="anthropics/claude-for-legal", stars=10202, licence="Apache-2.0",
           what_ar="إضافات للمحامين: مراجعة العقود بنداً بنداً، والخصوصية، وقانون الشركات.",
           what_en="Plugins for lawyers: contract review clause by clause, privacy and corporate law.",
           where_ar="Claude Cowork، و Claude Code", where_en="Claude Cowork and Claude Code",
           cc=["/plugin marketplace add anthropics/claude-for-legal", "/plugin install commercial-legal@claude-for-legal"],
           needs_ar="خطة كلود مدفوعة.", needs_en="A paid Claude plan.",
           try_ar="«راجع هذا العقد وعلّم البنود الخطرة»",
           try_en="\"Review this contract and flag the risky clauses\"",
           note_ar="مبنية على القانون الأمريكي والبريطاني، ولا تعرف قوانين الدول العربية. كل نتيجة يراجعها محامٍ.",
           note_en="Built around US and UK law; it doesn't know Arab countries' laws. A lawyer reviews every result."),
      dict(name="Dental AI Skills", reel="Dgb9ZLxtTHU", tiles=["dentist"], by="Tuminha", repo="Tuminha/dental-ai-skills", stars=9, licence="MIT",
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
      dict(name="Roast Room", reel="DfphlQYSk_X", tiles=["decide"], by="Nate Herk", repo="nateherkai/roast-room", stars=2413,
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
      dict(name="Claude Code Game Studios", tiles=["build"], by="Donchitos", repo="Donchitos/Claude-Code-Game-Studios", stars=42585, licence="MIT",
           what_ar="يحوّل Claude Code إلى استوديو ألعاب كامل: صف اللعبة التي تريدها ويبدأ العمل.",
           what_en="Turns Claude Code into a full game studio: describe the game you want and it gets to work.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["git clone https://github.com/Donchitos/Claude-Code-Game-Studios.git my-game", "cd my-game", "claude"],
           try_ar="«اصنع لي لعبة بسيطة يقفز فيها قط فوق الصناديق»",
           try_en="\"Make me a simple game where a cat jumps over boxes\""),
      dict(name="rea-video", reel="DgEfaodxnCA", tiles=["video"], by="JuneYaooo", repo="JuneYaooo/rea-video", stars=17189, licence="Apache-2.0",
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
      dict(name="/court", tiles=["lawyer", "decide"], by="Alex Chen (@nocodealex)", repo="alexyc9381/court-skill", stars=505, licence="MIT",
           what_ar="يضع فكرتك أمام هيئة من ١٢ محلّفاً من كلود، ثم يصدر حكماً وشروطاً لقبولها.",
           what_en="Puts your idea on trial before a jury of 12 Claudes, then gives a verdict and the conditions to pass.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add alexyc9381/court-skill", "/plugin install court-skill@court-skill"],
           try_ar="<span dir=\"ltr\"><code>/court</code></span> أريد أن أترك وظيفتي وأفتح مقهى",
           try_en="`/court I want to quit my job and open a café`",
           note_ar="المحاكمة الكاملة تشغّل نحو ١٧ وكيلاً، وكلها من استخدامك. صفحة الحكم بالإنجليزية.",
           note_en="A full trial runs about 17 sub-agents, all from your usage. The verdict page is in English."),
      dict(name="Taste Skill", tiles=["design"], by="Leonxlnx", repo="Leonxlnx/taste-skill", stars=127084, licence="MIT",
           what_ar="يعطي كلود ذوقاً في التصميم، فتطلع صفحاتك أجمل وأقل شبهاً بصفحات الذكاء الاصطناعي.",
           what_en="Gives Claude design taste, so your pages look better and less AI-made.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add Leonxlnx/taste-skill", "/plugin install taste-skill@taste-skill"],
           try_ar="«صمّم لي صفحة هبوط لمقهى»", try_en="\"Design a landing page for a café\""),
      dict(name="Impeccable", tiles=["design"], by="Paul Bakaus", repo="pbakaus/impeccable", stars=123986, licence="Apache-2.0",
           what_ar="أوامر تصميم لكلود مثل polish و bolder و critique، لتحسين شكل الصفحة.",
           what_en="Design commands for Claude, such as polish, bolder and critique, to improve a page's look.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["npx impeccable install"],
           needs_ar="Node على جهازك.", needs_en="Node on your computer.",
           try_ar="«اجعل هذه الصفحة أجرأ» (bolder)", try_en="\"Make this page bolder\""),
      dict(name="Ponytail", tiles=["save", "build"], by="Dietrich Gebert", repo="DietrichGebert/ponytail", stars=207115, licence="MIT",
           what_ar="يجعل Claude Code يكتب كوداً أقل وأبسط، فيوفّر من استخدامك.",
           what_en="Makes Claude Code write less, simpler code, which saves usage.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add DietrichGebert/ponytail", "/plugin install ponytail@ponytail"],
           try_ar="اشتغل كالمعتاد، وهو يعمل وحده", try_en="Work as usual; it works by itself"),
      dict(name="Graphify", tiles=["save"], by="Graphify Labs", repo="Graphify-Labs/graphify", stars=158500, licence="Apache-2.0",
           what_ar="يحوّل مشروعك إلى خريطة معلومات، فيقرأ كلود أقل ويستهلك أقل.",
           what_en="Turns your project into a knowledge map, so Claude reads less and uses less.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["uv tool install graphifyy", "graphify install"],
           needs_ar="uv أو pipx على جهازك.", needs_en="uv or pipx on your computer.",
           try_ar="<span dir=\"ltr\"><code>/graphify .</code></span> داخل مجلد مشروعك",
           try_en="`/graphify .` inside your project folder",
           note_ar="اسم الحزمة graphifyy بحرفَي y. الحزم الأخرى التي تشبه الاسم ليست منهم.",
           note_en="The package is graphifyy, with two y's. Look-alike packages aren't theirs."),
      dict(name="last30days", tiles=["market"], by="Matt Van Horn", repo="mvanhorn/last30days-skill", stars=82287, licence="MIT",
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
      dict(name="Marketing Skills", tiles=["market"], reel="claude-does-your-marketing", by="Corey Haines", repo="coreyhaines31/marketingskills", stars=65178, licence="MIT",
           what_ar="سكلز تسويق: كتابة إعلانية، SEO، تحسين التحويل، والنمو.",
           what_en="Marketing skills: copywriting, SEO, conversion and growth.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add coreyhaines31/marketingskills", "/plugin install marketing-skills@marketingskills"],
           try_ar="«اكتب لي صفحة بيع لدورتي»", try_en="\"Write a sales page for my course\""),
      dict(name="Herk Edit Kit", tiles=["video"], by="Nate Herk", repo="nateherkai/herk-edit-kit", stars=3448,
           licence="لا تذكرها صفحة المستودع|Not stated on the repo page",
           what_ar="عدّة تجعل Claude Code يمنتج فيديوهاتك والريلز والشورتس.",
           what_en="A kit that makes Claude Code edit your videos, Reels and Shorts.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["git clone https://github.com/nateherkai/herk-edit-kit.git", "cd herk-edit-kit", "npm ci", "npm run setup"],
           needs_ar="Node 22 أو أحدث، و Git، و ffmpeg، وكروم. بعض الخدمات الإضافية تحتاج مفاتيح مدفوعة.",
           needs_en="Node 22 or newer, Git, ffmpeg and Chrome. Some optional services need paid keys.",
           try_ar="«منتج لي هذا الفيديو كريل مع كابشن»", try_en="\"Edit this video into a Reel with captions\""),
      dict(name="Gemini Notebook (NotebookLM) skill", reel="expert-in-anything", tiles=["study"], by="jacob-bd", repo="jacob-bd/gemini-notebook-mcp-cli", stars=6767, licence="MIT",
           what_ar="يربط كلود بدفاتر Gemini Notebook (كان اسمه NotebookLM): يضيف روابط يوتيوب، ويقرأ نصوصها، ويسأل الدفتر.",
           what_en="Connects Claude to Gemini Notebook (formerly NotebookLM): adds YouTube links, reads their text and asks the notebook.",
           where_ar="كلود على الكمبيوتر، و Claude Code.", where_en="Claude Desktop and Claude Code.",
           term=["uv tool install notebooklm-mcp-cli", "nlm login", "nlm setup"],
           app_ar="أغلق تطبيق كلود قبل <span dir=\"ltr\">nlm setup</span>، ثم اختر ربط الأداة وإضافة السكل. يُحفظ ملف السكل في التنزيلات، فارفعه من <span dir=\"ltr\">Customize › Skills › Add</span> (قد تجدها تحت Plugins في النسخ الأحدث).",
           app_en="Quit Claude Desktop before nlm setup, then choose to add the MCP and the skill. The skill ZIP is saved in Downloads: upload it in Customize › Skills › Add (it may be under Plugins in newer versions).",
           needs_ar="أداة uv على جهازك، وحساب Google.", needs_en="uv on your computer, and a Google account.",
           try_ar="«جيب السكريبت مال هاي الفيديوهات، اتعلم من عندهم، وسويلي مهارة»",
           try_en="\"Get the transcripts of these videos, learn from them, and make me a skill\"",
           note_ar="أداة غير رسمية وليست من Google: تستخدم تسجيل دخولك من المتصفح، وقد لا تتوافق مع شروط Google، وقد تتوقف بأي وقت. استخدمها على مسؤوليتك.",
           note_en="Unofficial, not made by Google: it uses your browser sign-in, may not be aligned with Google's Terms of Service, and may stop working at any time. Use at your own risk."),
      dict(name="HyperFrames", reel="Dgg0cGUulhA", tiles=["video"], by="HeyGen", repo="heygen-com/hyperframes", stars=97452, licence="Apache-2.0",
           what_ar="أداة من HeyGen: كلود يصنع فيديو موشن كرافك بالكود، أو يعدّل فيديوك.",
           what_en="HeyGen's tool: Claude makes motion-graphics video in code, or edits your footage.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add heygen-com/hyperframes", "/plugin install hyperframes@hyperframes"],
           try_ar="«اصنع لي فيديو ١٥ ثانية يعرض أرقام هذا الشهر»", try_en="\"Make a 15-second video showing this month's numbers\""),
      dict(name="Papercraft", reel="cartoon-with-claude", tiles=["video", "design"], by="xikhar", repo="xikhar/papercraft", stars=4454, licence="MIT",
           what_ar="كلود يصنع مشاهد وأفلام كارتون من ورق مقصوص، تنفتح مثل كتاب مجسّم.",
           what_en="Claude builds pop-up papercraft scenes and films them.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["npx skills add xikhar/papercraft"],
           needs_ar="Node على جهازك. ولحفظ الفيديو: Python و Playwright مع كروم و ffmpeg.",
           needs_en="Node on your computer. To save a video: Python, Playwright with Chrome, and ffmpeg.",
           try_ar="«اصنع لي كارتون ورق: كتاب يفتح على مدينة»", try_en="\"Make a paper cartoon: a book that opens onto a city\""),
      dict(name="Anatomy", reel="Dgkl2hfNdGR", tiles=["study"], by="wheresryan22", repo="wheresryan22/anatomy", stars=30847, licence="MIT",
           what_ar="يرسم أي جهاز أو آلة رسماً ثلاثي الأبعاد تفكّكه قطعة قطعة.",
           what_en="Draws any machine or object in 3D that you can take apart piece by piece.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["npx skills add wheresryan22/anatomy -g -a claude-code"],
           needs_ar="Node على جهازك.", needs_en="Node on your computer.",
           try_ar="«ارسم لي محرك سيارة وفكّكه»", try_en="\"Draw a car engine and take it apart\""),
      dict(name="MedSci Skills", tiles=["study", "dentist"], by="Aperivue", repo="Aperivue/medsci-skills", stars=422, licence="MIT",
           what_ar="سكلز للبحث الطبي: تبحث عن المراجع في PubMed وتتأكد منها.",
           what_en="Skills for medical research: look up references in PubMed and check them.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin marketplace add Aperivue/medsci-skills", "/plugin install medsci-literature@medsci-skills"],
           try_ar="«ابحث عن أحدث الدراسات عن … وتأكد من مراجعها»",
           try_en="\"Find the latest studies on … and check their references\"",
           note_ar="للبحث فقط، وليس للتشخيص أو العلاج.", note_en="For research only, not diagnosis or treatment."),
      dict(name="Scientific Agent Skills", tiles=["study"], by="K-Dense", repo="K-Dense-AI/scientific-agent-skills", stars=59967, licence="MIT",
           what_ar="مكتبة كبيرة من سكلز البحث العلمي.",
           what_en="A large library of science research skills.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           term=["npx skills add K-Dense-AI/scientific-agent-skills"],
           needs_ar="Node على جهازك.", needs_en="Node on your computer.",
           try_ar="«حلّل لي هذه البيانات واكتب النتائج»", try_en="\"Analyse this data and write up the results\""),
      dict(name="PM Claude Skills", tiles=["decide"], by="mohitagw15856", repo="mohitagw15856/pm-claude-skills", stars=1654, licence="MIT",
           what_ar="أكثر من ألف سكل مهني جاهز: خطط، تقارير، رسائل، وغيرها.",
           what_en="Over a thousand ready professional skills: plans, reports, messages and more.",
           where_ar=CC_APP_AR, where_en=CC_APP_EN,
           term=["npx pm-claude-skills add --agent claude"],
           app_ar="في صفحة كل سكل زر <span dir=\"ltr\">Add to Claude</span>: نزّل الملف وارفعه من <span dir=\"ltr\">Customize › Skills</span>.",
           app_en="Each skill's page has an \"Add to Claude\" button: download the file and upload it in Customize › Skills.",
           try_ar="«اكتب لي خطة مشروع لإطلاق متجر»", try_en="\"Write me a project plan to launch a shop\""),
      dict(name="Matt Pocock's skills (grill-me)", tiles=["decide", "build"], by="Matt Pocock", repo="mattpocock/skills", stars=342719, licence="MIT",
           what_ar="سكلز للمبرمجين، منها grill-me الذي يسألك عن خطتك قبل أن تبدأ.",
           what_en="Skills for developers, including grill-me, which questions your plan before you start.",
           where_ar=CC_ONLY_AR, where_en=CC_ONLY_EN,
           cc=["/plugin install mattpocock-skills@claude-plugins-official"],
           try_ar="«استعمل grill-me على خطتي»", try_en="\"Use grill-me on my plan\""),
      dict(name="Launch Your Agent", tiles=["start", "build"], by="Anthropic", repo="anthropics/launch-your-agent", stars=1635, licence="Apache-2.0",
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

# My own skills, kept in this repo's skills/ folder (9 Dec 2026: "add the links of these skills in our
# websites"). Same fields as above. They go on the website like the others, but not into from-videos/ or the
# "from my videos" table, whose pages say other people made the skills: the front page's own skills table
# lists them instead.
OWN_PAGES = [
  {
    "slug": "my-skills",
    "title_ar": "سكلز صنعتها",
    "title_en": "Skills I made",
    "skills": [
      dict(name="arabic-lecture-video", reel="lecture-video-skill", tiles=["study", "video"], by="Mohammed Dala Ali",
           repo="https://github.com/mohammeddal/ai-skills/tree/main/skills/arabic-lecture-video", stars=None,
           licence="MIT، والرسومات CC BY 4.0 من Servier Medical Art|MIT; drawings CC BY 4.0 from Servier Medical Art",
           what_ar="يحوّل محاضرتك (PDF أو سلايدات) إلى فيديو تعليمي: قلم يرسم كل مشهد، ورسومات لجسم الإنسان، وكابشن، وسؤال في النهاية.",
           what_en="Turns your lecture (PDF or slides) into a teaching video: a pen draws each scene, with drawings of the human body, captions and a quiz at the end.",
           where_ar=CC_APP_AR, where_en=CC_APP_EN,
           term=["git clone https://github.com/mohammeddal/ai-skills.git", "cd ai-skills", "./install.sh arabic-lecture-video"],
           app_ar="نزّل ملف <span dir=\"ltr\">arabic-lecture-video.zip</span> من صفحة السكل، ثم <span dir=\"ltr\">Customize › Skills › Upload a skill</span>.",
           app_en="Download arabic-lecture-video.zip from the skill's page, then Customize › Skills › Upload a skill.",
           needs_ar="تفعيل <span dir=\"ltr\">Code execution and file creation</span> من <span dir=\"ltr\">Settings › Capabilities</span>.",
           needs_en="Code execution and file creation turned on in Settings › Capabilities.",
           try_ar="ارفع المحاضرة وقل: «حوّلها إلى فيديو تعليمي»",
           try_en="Upload the lecture and say: \"Turn it into a teaching video\"",
           note_ar="راجع كل رقم ومصطلح مع المحاضرة الأصلية قبل أن تشارك الفيديو مع طلابك.",
           note_en="Check every number and term against the original lecture before you share the video with students."),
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


SITE_JSON = ROOT / "site" / "skills.json"
SHORTCODE = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"


IG_PATH = {"reel": "reel", "post": "p"}
# Private settings (the website's address, the words never used) live outside this repo, next to it:
# ../ai_skills_local.json. Without that file (on GitHub) the page links show <site> and the
# banned-word check is skipped; it always runs on the Mac before a push (tools/sync_website.sh).
def _local():
    import json
    f = ROOT.parent / "ai_skills_local.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


LOCAL = _local()
SITE = LOCAL.get("site", "<site>")


def reel_url(code, kind="reel"):
    return f"https://www.instagram.com/{IG_PATH[kind]}/{code}/"


def posted_at(code):
    """When the reel was posted (UTC, ISO), read from its code: the post id starts with the time
    in ms since Instagram's epoch (24 Aug 2011)."""
    import datetime as dt
    ms = (post_order(code) >> 23) + 1314220021721
    return dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")


def page_url(slug):
    return f"{SITE}/learn/reel/{slug}"


def reel_code(ref):
    """A skill's reel= may be the Instagram code or the reel's slug. None while it is pending."""
    if ref in REELS:
        return ref
    return next((c for c, r in REELS.items() if r["slug"] == ref), None)


def post_order(code):
    """Instagram short codes decode to the post id, which grows over time: newest has the largest."""
    n = 0
    for c in code:
        n = n * 64 + SHORTCODE.index(c)
    return n


def site_data():
    """What the website shows: only skills I explained in a reel, with their reel, tiles and text."""
    import re
    def html(s):  # English fields use `code`; Arabic fields already hold <span>/<code>
        return re.sub(r"`([^`]+)`", r"<code>\1</code>", s) if s else s
    pages, seen = [], set()
    for p in OWN_PAGES + PAGES:
        items = []
        for s in p["skills"]:
            pending = s.get("reel") in PENDING
            if not (reel_code(s.get("reel")) or pending) or s["name"] in seen:
                continue
            seen.add(s["name"])
            d = {k: s.get(k) for k in ("name", "by", "stars", "cc", "term", "reel", "tiles")}
            d["reel"] = s["reel"] if pending else reel_code(s["reel"])
            d["pending"] = pending  # only on its own hidden reel page until the reel is posted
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
        if items:
            pages.append({"slug": p["slug"], "title_ar": p["title_ar"], "title_en": p["title_en"], "skills": items})
    shown = [d for p in pages for d in p["skills"]]
    reels = [{"code": c, "href": reel_url(c, r["kind"]), "pending": False, "posted_at": posted_at(c), **r,
              "skills": [d["name"] for d in shown if d["reel"] == c] + [n for n in r["also"] if n not in
                                                                       [d["name"] for d in shown if d["reel"] == c]]}
             for c, r in sorted(REELS.items(), key=lambda kv: post_order(kv[0]), reverse=True)]
    # Pending (in Buffer): the page is up but hidden, reached only through its link, with no
    # Instagram button until the reel is posted and moved into REELS (8 Dec 2026).
    reels += [{"code": None, "href": None, "pending": True, "posted_at": None, **r,
               "skills": [d["name"] for d in shown if d["reel"] == k] + list(r["also"])}
              for k, r in PENDING.items()]
    for r in reels:
        del r["also"], r["piece"]
    return {"stars_date_ar": STARS_DATE_AR, "stars_date_en": STARS_DATE_EN,
            "repo": "https://github.com/mohammeddal/ai-skills",
            "groups": GROUPS, "tiles": TILES, "reels": reels, "pages": pages}


def site_json():
    import json
    return json.dumps(site_data(), ensure_ascii=False, indent=1) + "\n"


# Words that never go in my posts or pages: the list is in the private settings file.
BANNED_AR = LOCAL.get("banned_ar", [])


WORKSPACE = ROOT.parents[1]  # the social media workspace, when this repo sits in its _toolkit


def posted_code(piece):
    """(kind, code) if the piece's posted.md / published.json names its Instagram link, else None."""
    import re
    for f in list(WORKSPACE.glob(f"03_final/*/{piece}/posted.md")) + list(WORKSPACE.glob(f"03_final/*/{piece}/published.json")):
        m = re.search(r"instagram\.com/(?:[\w.]+/)?(reel|p)/([A-Za-z0-9_-]{9,14})", f.read_text(encoding="utf-8"))
        if m:
            return ("post" if m.group(1) == "p" else "reel", m.group(2))
    return None


def problems():
    """Every broken rule, as one line each. Empty means the website data is right."""
    import re
    out = []
    tile_ids = {t["id"] for t in TILES}
    group_ids = {g["id"] for g in GROUPS}
    shown_names = {s["name"] for p in PAGES + OWN_PAGES for s in p["skills"] if reel_code(s.get("reel"))}
    slugs = {}
    for c, r in list(REELS.items()) + [(f"PENDING:{k}", v) for k, v in PENDING.items()]:
        if r["kind"] not in IG_PATH:
            out.append(f"REELS {c}: kind must be 'reel' or 'post'")
        if c.startswith("PENDING:"):
            if c[8:] != r["slug"]:
                out.append(f"{c}: the key must be its slug {r['slug']!r}")
            if not r["piece"]:
                out.append(f"{c}: give piece=\"YYYY-MM-DD-slug\" so the check can tell when it is posted")
            posted = posted_code(r["piece"])
            if posted:
                out.append(f"{c}: posted as {posted[1]} ({posted[0]}): move it into REELS under that code")
        elif not re.fullmatch(r"[A-Za-z0-9_-]{9,14}", c):
            out.append(f"REELS: {c!r} is not an Instagram code (the part after instagram.com/reel/ or /p/)")
        if not r["title_ar"].strip():
            out.append(f"REELS: {c} has no Arabic title")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", r["slug"]):
            out.append(f"REELS {c}: slug {r['slug']!r} must be lowercase English words joined by -")
        if r["slug"] in slugs:
            out.append(f"REELS {c}: slug {r['slug']!r} is already used by {slugs[r['slug']]}")
        slugs[r["slug"]] = c
        for l in r["links"]:
            if not l["url"].startswith("https://") or not l["label"].strip():
                out.append(f"REELS {c}: link {l} needs a label and a full https:// address")
        for n in r["also"]:
            if n not in shown_names:
                out.append(f"REELS {c}: also={n!r} is not a skill with a reel")
    for t in TILES:
        if t["group"] not in group_ids:
            out.append(f"TILES: {t['id']} is in an unknown group {t['group']!r}")
    by_name = {}
    for p in PAGES + OWN_PAGES:
        for s in p["skills"]:
            n = s["name"]
            if n in by_name and by_name[n].get("repo") != s.get("repo"):
                out.append(f"{n}: listed twice with different links")
            by_name.setdefault(n, s)
            if s.get("reel") and not reel_code(s["reel"]) and s["reel"] not in PENDING:
                out.append(f"{n}: reel {s['reel']!r} is not in REELS or PENDING (add it with its title)")
            if s.get("reel") and not s.get("tiles"):
                out.append(f"{n}: has a reel but no tiles, so the website can't place it")
            for t in s.get("tiles") or []:
                if t not in tile_ids:
                    out.append(f"{n}: unknown tile {t!r}")
            text = " ".join(str(v) for k, v in s.items() if k.endswith("_ar") and v)
            for w in BANNED_AR:
                if w in text:
                    out.append(f"{n}: Arabic text uses «{w}»")
    for c, r in list(REELS.items()) + list(PENDING.items()):
        text = " ".join([r["title_ar"], r["intro_ar"], r["note_ar"], *r["steps_ar"],
                         *(x for pr in r["prompts"] for x in pr.values()), *(l["label"] for l in r["links"])])
        for w in BANNED_AR:
            if w in text:
                out.append(f"REELS {c}: its text uses «{w}»")
    if not SITE_JSON.exists() or SITE_JSON.read_text(encoding="utf-8") != site_json():
        out.append("site/skills.json is out of date: run python3 tools/video_pages.py and commit it")
    return out


def main():
    import sys
    if "--check" in sys.argv:
        bad = problems()
        for line in bad:
            print("✗", line)
        shown = sum(1 for p in site_data()["pages"] for d in p["skills"] if not d["pending"])
        print(f"{len(bad)} problem(s); the website shows {shown} skills from {len(REELS)} reels" if bad else
              f"✓ all rules pass; the website shows {shown} skills from {len(REELS)} reels"
              + ("" if BANNED_AR else " (banned words not checked: no private settings file)"))
        sys.exit(1 if bad else 0)
    if "--links" in sys.argv:  # the page link to give in comment replies, per reel
        for c, r in sorted(REELS.items(), key=lambda kv: post_order(kv[0]), reverse=True):
            print(f"{r['slug']:<16} {page_url(r['slug'])}   {r['title_ar']}")
        for k, r in PENDING.items():
            print(f"{k:<16} {page_url(k)}   {r['title_ar']}   (pending: live once posted and pushed)")
        return
    if "--js" in sys.argv:  # python3 tools/video_pages.py --js <file>: window.SKILLS = {...}
        out = Path(sys.argv[sys.argv.index("--js") + 1])
        out.write_text("window.SKILLS = " + site_json().rstrip() + ";\n", encoding="utf-8")
        print(f"wrote {out}")
        return
    OUT.mkdir(exist_ok=True)
    for p in PAGES:
        (OUT / f"{p['slug']}.md").write_text(page_ar(p), encoding="utf-8")
        (OUT / f"{p['slug']}.en.md").write_text(page_en(p), encoding="utf-8")
    replace_block(ROOT / "README.md", table("ar"))
    replace_block(ROOT / "README.en.md", table("en"))
    SITE_JSON.parent.mkdir(exist_ok=True)
    SITE_JSON.write_text(site_json(), encoding="utf-8")
    n = sum(len(p["skills"]) for p in PAGES)
    print(f"{len(PAGES)} pages, {n} skills; site/skills.json written")
    bad = problems()
    for line in bad:
        print("✗", line)


if __name__ == "__main__":
    main()
