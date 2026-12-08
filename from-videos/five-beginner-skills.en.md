<div align="center">

[العربية](five-beginner-skills.md) &nbsp;·&nbsp; **English**

</div>

# 5 skills every beginner should start with

Skills I mentioned in my videos. Other people made them; the links go to their own pages.

> Read a skill's `SKILL.md` before you install it, and install only what you trust. Claude Code needs the Pro plan or higher.

## 1. Humanizer

Rewrites your text so it doesn't read as AI-written.

**Link:** [github.com/blader/humanizer](https://github.com/blader/humanizer), by blader<br>
**Stars:** 78k<br>
**Licence:** MIT<br>
**Works in:** Claude Code and the Claude app

**Install:** type inside Claude Code:

```
/plugin marketplace add blader/humanizer
/plugin install humanizer@humanizer
```

**In the Claude app:** The maker's way: on the repo page press Code › Download ZIP, then upload the file in Customize › Skills.

**Try:** `/humanizer`, then paste your text

> Built on English writing patterns; not tried on Arabic yet.

## 2. Skill Creator

Turns any job you repeat into a ready skill, so you never explain it to Claude again.

**Link:** [github.com/anthropics/skills](https://github.com/anthropics/skills), by Anthropic<br>
**Stars:** 205k<br>
**Licence:** Each skill carries its own licence in its folder<br>
**Works in:** Claude Code and the Claude app

**Install:** type inside Claude Code:

```
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

**In the Claude app:** Already in the Claude app. When you finish a job and like the result, ask Claude to turn it into a skill.

**Try:** "Turn this chat into a skill"

## 3. Excel

Give it your numbers and it hands back a real Excel file, with tables and formulas.

**Link:** [support.claude.com/en/articles/12512180-using-skills-in-claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude), by Anthropic<br>
**Works in:** Claude Code and the Claude app

**Install:** type inside Claude Code:

```
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
```

**In the Claude app:** Already in the Claude app. Turn on "Code execution and file creation" in Settings › Capabilities, then ask for the file.

**Try:** "Make me an Excel sheet of this month's expenses, with formulas"

## 4. Caveman

Makes Claude answer in very few words, so your usage lasts longer.

**Link:** [github.com/JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman), by Julius Brussee<br>
**Stars:** 125k<br>
**Licence:** Apache-2.0<br>
**Works in:** Claude Code

**Install:** type inside Claude Code:

```
/plugin marketplace add JuliusBrussee/caveman
/plugin install caveman@caveman
```

**Try:** `/caveman`, then ask your question

> Designed around short English phrasing.

## 5. PowerPoint

Makes a full PowerPoint deck as a ready file to download. Word and PDF come with it too.

**Link:** [support.claude.com/en/articles/12512180-using-skills-in-claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude), by Anthropic<br>
**Works in:** Claude Code and the Claude app

**Install:** type inside Claude Code:

```
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
```

It's the same command as Excel, so once is enough.

**In the Claude app:** Already in the Claude app, with the same setting as Excel.

**Try:** "Make me a ten-slide deck about my project"

---

Star counts as of 8 Dec 2026. [Back to the front page](../README.en.md#skills-from-my-videos)
