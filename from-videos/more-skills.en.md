<div align="center">

[العربية](more-skills.md) &nbsp;·&nbsp; **English**

</div>

# More skills worth trying

Skills I mentioned in my videos. Other people made them; the links go to their own pages.

> Read a skill's `SKILL.md` before you install it, and install only what you trust. Claude Code needs the Pro plan or higher.

## 1. /court

Puts your idea on trial before a jury of 12 Claudes, then gives a verdict and the conditions to pass.

**Link:** [github.com/alexyc9381/court-skill](https://github.com/alexyc9381/court-skill), by Alex Chen (@nocodealex)<br>
**Stars:** 505<br>
**Licence:** MIT<br>
**Works in:** Claude Code

**Install:** type inside Claude Code:

```
/plugin marketplace add alexyc9381/court-skill
/plugin install court-skill@court-skill
```

**Try:** `/court I want to quit my job and open a café`

> A full trial runs about 17 sub-agents, all from your usage. The verdict page is in English.

## 2. Taste Skill

Gives Claude design taste, so your pages look better and less AI-made.

**Link:** [github.com/Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill), by Leonxlnx<br>
**Stars:** 127k<br>
**Licence:** MIT<br>
**Works in:** Claude Code

**Install:** type inside Claude Code:

```
/plugin marketplace add Leonxlnx/taste-skill
/plugin install taste-skill@taste-skill
```

**Try:** "Design a landing page for a café"

## 3. Impeccable

Design commands for Claude, such as polish, bolder and critique, to improve a page's look.

**Link:** [github.com/pbakaus/impeccable](https://github.com/pbakaus/impeccable), by Paul Bakaus<br>
**Stars:** 123k<br>
**Licence:** Apache-2.0<br>
**Works in:** Claude Code

**Install:** type in the Terminal:

```
npx impeccable install
```

**You need:** Node on your computer.

**Try:** "Make this page bolder"

## 4. Ponytail

Makes Claude Code write less, simpler code, which saves usage.

**Link:** [github.com/DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail), by Dietrich Gebert<br>
**Stars:** 207k<br>
**Licence:** MIT<br>
**Works in:** Claude Code

**Install:** type inside Claude Code:

```
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
```

**Try:** Work as usual; it works by itself

## 5. Graphify

Turns your project into a knowledge map, so Claude reads less and uses less.

**Link:** [github.com/Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify), by Graphify Labs<br>
**Stars:** 158k<br>
**Licence:** Apache-2.0<br>
**Works in:** Claude Code

**Install:** type in the Terminal:

```
uv tool install graphifyy
graphify install
```

**You need:** uv or pipx on your computer.

**Try:** `/graphify .` inside your project folder

> The package is graphifyy, with two y's. Look-alike packages aren't theirs.

## 6. last30days

Researches what people said about any topic in the last 30 days: Reddit, X, YouTube, TikTok and more.

**Link:** [github.com/mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill), by Matt Van Horn<br>
**Stars:** 82k<br>
**Licence:** MIT<br>
**Works in:** Claude Code and the Claude app

**Install:** type inside Claude Code:

```
/plugin marketplace add mvanhorn/last30days-skill
/plugin install last30days@last30days-skill
```

**In the Claude app:** Download last30days.skill from the repo's Releases page and upload it in Customize › Skills.

**Try:** "What did people say about Claude Code in the last 30 days?"

> Some sources need their own keys; see the repo page.

## 7. Marketing Skills

Marketing skills: copywriting, SEO, conversion and growth.

**Link:** [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills), by Corey Haines<br>
**Stars:** 65k<br>
**Licence:** MIT<br>
**Works in:** Claude Code

**Install:** type inside Claude Code:

```
/plugin marketplace add coreyhaines31/marketingskills
/plugin install marketing-skills@marketingskills
```

**Try:** "Write a sales page for my course"

## 8. Herk Edit Kit

A kit that makes Claude Code edit your videos, Reels and Shorts.

**Link:** [github.com/nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit), by Nate Herk<br>
**Stars:** 3.4k<br>
**Licence:** Not stated on the repo page<br>
**Works in:** Claude Code

**Install:** type in the Terminal:

```
git clone https://github.com/nateherkai/herk-edit-kit.git
cd herk-edit-kit
npm ci
npm run setup
```

**You need:** Node 22 or newer, Git, ffmpeg and Chrome. Some optional services need paid keys.

**Try:** "Edit this video into a Reel with captions"

## 9. Gemini Notebook (NotebookLM) skill

Connects Claude to Gemini Notebook (formerly NotebookLM): adds YouTube links, reads their text and asks the notebook.

**Link:** [github.com/jacob-bd/gemini-notebook-mcp-cli](https://github.com/jacob-bd/gemini-notebook-mcp-cli), by jacob-bd<br>
**Stars:** 6.7k<br>
**Licence:** MIT<br>
**Works in:** Claude Desktop and Claude Code.

**Install:** type in the Terminal:

```
uv tool install notebooklm-mcp-cli
nlm login
nlm setup
```

**In the Claude app:** Quit Claude Desktop before nlm setup, then choose to add the MCP and the skill. The skill ZIP is saved in Downloads: upload it in Customize › Skills › Add (it may be under Plugins in newer versions).

**You need:** uv on your computer, and a Google account.

**Try:** "Get the transcripts of these videos, learn from them, and make me a skill"

> Unofficial, not made by Google: it uses your browser sign-in, may not be aligned with Google's Terms of Service, and may stop working at any time. Use at your own risk.

## 10. HyperFrames

HeyGen's tool: Claude makes motion-graphics video in code, or edits your footage.

**Link:** [github.com/heygen-com/hyperframes](https://github.com/heygen-com/hyperframes), by HeyGen<br>
**Stars:** 97k<br>
**Licence:** Apache-2.0<br>
**Works in:** Claude Code

**Install:** type inside Claude Code:

```
/plugin marketplace add heygen-com/hyperframes
/plugin install hyperframes@hyperframes
```

**Try:** "Make a 15-second video showing this month's numbers"

## 11. Papercraft

Claude builds pop-up papercraft scenes and films them.

**Link:** [github.com/xikhar/papercraft](https://github.com/xikhar/papercraft), by xikhar<br>
**Stars:** 4.4k<br>
**Licence:** MIT<br>
**Works in:** Claude Code

**Install:** type in the Terminal:

```
npx skills add xikhar/papercraft
```

**You need:** Node on your computer. To save a video: Python, Playwright with Chrome, and ffmpeg.

**Try:** "Make a paper cartoon: a book that opens onto a city"

## 12. Anatomy

Draws any machine or object in 3D that you can take apart piece by piece.

**Link:** [github.com/wheresryan22/anatomy](https://github.com/wheresryan22/anatomy), by wheresryan22<br>
**Stars:** 30k<br>
**Licence:** MIT<br>
**Works in:** Claude Code

**Install:** type in the Terminal:

```
npx skills add wheresryan22/anatomy -g -a claude-code
```

**You need:** Node on your computer.

**Try:** "Draw a car engine and take it apart"

## 13. MedSci Skills

Skills for medical research: look up references in PubMed and check them.

**Link:** [github.com/Aperivue/medsci-skills](https://github.com/Aperivue/medsci-skills), by Aperivue<br>
**Stars:** 422<br>
**Licence:** MIT<br>
**Works in:** Claude Code

**Install:** type inside Claude Code:

```
/plugin marketplace add Aperivue/medsci-skills
/plugin install medsci-literature@medsci-skills
```

**Try:** "Find the latest studies on … and check their references"

> For research only, not diagnosis or treatment.

## 14. Scientific Agent Skills

A large library of science research skills.

**Link:** [github.com/K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills), by K-Dense<br>
**Stars:** 59k<br>
**Licence:** MIT<br>
**Works in:** Claude Code

**Install:** type in the Terminal:

```
npx skills add K-Dense-AI/scientific-agent-skills
```

**You need:** Node on your computer.

**Try:** "Analyse this data and write up the results"

## 15. PM Claude Skills

Over a thousand ready professional skills: plans, reports, messages and more.

**Link:** [github.com/mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills), by mohitagw15856<br>
**Stars:** 1.6k<br>
**Licence:** MIT<br>
**Works in:** Claude Code and the Claude app

**Install:** type in the Terminal:

```
npx pm-claude-skills add --agent claude
```

**In the Claude app:** Each skill's page has an "Add to Claude" button: download the file and upload it in Customize › Skills.

**Try:** "Write me a project plan to launch a shop"

## 16. Matt Pocock's skills (grill-me)

Skills for developers, including grill-me, which questions your plan before you start.

**Link:** [github.com/mattpocock/skills](https://github.com/mattpocock/skills), by Matt Pocock<br>
**Stars:** 342k<br>
**Licence:** MIT<br>
**Works in:** Claude Code

**Install:** type inside Claude Code:

```
/plugin install mattpocock-skills@claude-plugins-official
```

**Try:** "Use grill-me on my plan"

## 17. Launch Your Agent

Takes you from an idea to a working AI agent.

**Link:** [github.com/anthropics/launch-your-agent](https://github.com/anthropics/launch-your-agent), by Anthropic<br>
**Stars:** 1.6k<br>
**Licence:** Apache-2.0<br>
**Works in:** Claude Code

**Install:** type in the Terminal:

```
git clone https://github.com/anthropics/launch-your-agent.git
cd launch-your-agent
claude
```

Then type `/launch-your-agent` inside Claude Code.

**You need:** A Claude API key from your own account, paid per use.

**Try:** `/launch-your-agent`

> Anthropic doesn't maintain this repo; it's a reference to learn from.

---

Star counts as of 8 Dec 2026. [Back to the front page](../README.en.md#skills-from-my-videos)
