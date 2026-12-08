<div align="center">

[العربية](job-kits.md) &nbsp;·&nbsp; **English**

</div>

# Ready skills for accountants, lawyers and dentists

Skills I mentioned in my videos. Other people made them; the links go to their own pages.

> Read a skill's `SKILL.md` before you install it, and install only what you trust. Claude Code needs the Pro plan or higher.

## 1. Knowledge Work Plugins

Official plugins for office work: accounting (finance), law (legal), marketing, and small businesses (small-business).

**Link:** [github.com/anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins), by Anthropic<br>
**Stars:** 37k<br>
**Licence:** Apache-2.0<br>
**Works in:** Claude Cowork and Claude Code

**Install:** type inside Claude Code:

```
/plugin marketplace add anthropics/knowledge-work-plugins
/plugin install finance@knowledge-work-plugins
```

Swap `finance` for `legal`, `marketing` or `small-business`.

**In the Claude app:** In Claude Cowork: install them from claude.com/plugins.

**You need:** A paid Claude plan.

**Try:** "Reconcile this month's bank statement with the ledger"

> The results are drafts for a professional to review.

## 2. Claude for Legal

Plugins for lawyers: contract review clause by clause, privacy and corporate law.

**Link:** [github.com/anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal), by Anthropic<br>
**Stars:** 10k<br>
**Licence:** Apache-2.0<br>
**Works in:** Claude Cowork and Claude Code

**Install:** type inside Claude Code:

```
/plugin marketplace add anthropics/claude-for-legal
/plugin install commercial-legal@claude-for-legal
```

**You need:** A paid Claude plan.

**Try:** "Review this contract and flag the risky clauses"

> Built around US and UK law; it doesn't know Arab countries' laws. A lawyer reviews every result.

## 3. Dental AI Skills

Skills for dentists: research critique, clinical evidence review and content creation.

**Link:** [github.com/Tuminha/dental-ai-skills](https://github.com/Tuminha/dental-ai-skills), by Tuminha<br>
**Stars:** 9<br>
**Licence:** MIT<br>
**Works in:** Claude Code and the Claude app

**Install:** type in the Terminal:

```
git clone https://github.com/Tuminha/dental-ai-skills.git
cp -r dental-ai-skills/research-critic ~/.claude/skills/
```

Copy any other skill from the folder the same way; the list is on the repo page.

**In the Claude app:** The maker explains the Claude app way on the repo page (Option A).

**Try:** "Critique this study and tell me its weak points"

> A small repo by one person (9 stars). Not medical advice.

---

Star counts as of 8 Dec 2026. [Back to the front page](../README.en.md#skills-from-my-videos)
