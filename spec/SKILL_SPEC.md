# Claude Skills Specification v1.0

> The definitive specification for authoring Claude skills in the `claude-skills` collection.

---

## What is a Skill?

A **skill** is a folder containing a `SKILL.md` file that gives Claude specialised knowledge, instructions, and examples to excel at a specific task. Skills are loaded into Claude's context at runtime, instantly transforming Claude into a domain expert.

```
skills/
└── my-skill/
    └── SKILL.md      ← required
```

---

## SKILL.md Structure

Every `SKILL.md` has two sections:

1. **YAML Frontmatter** — machine-readable metadata
2. **Markdown Body** — human-readable instructions

---

## Frontmatter Fields

```yaml
---
name: skill-slug              # REQUIRED — unique kebab-case identifier
display_name: Human Name      # REQUIRED — shown in UI
description: One-line desc    # REQUIRED — used for skill discovery (be specific)
category: Category Name       # REQUIRED — one of the 12 categories below
platforms: [claude.ai, claude-code, api]   # REQUIRED — where this skill works
version: 1.0.0                # REQUIRED — semver
author: Your Name             # REQUIRED
tags: [tag1, tag2]            # OPTIONAL — for search
---
```

### Required Fields

| Field | Type | Rules |
|-------|------|-------|
| `name` | string | Unique, kebab-case, matches folder name |
| `display_name` | string | Title case, ≤ 50 chars |
| `description` | string | One sentence, ≤ 120 chars, present-tense action verb |
| `category` | string | Must be one of the 12 approved categories |
| `platforms` | list | One or more of: `claude.ai`, `claude-code`, `api` |
| `version` | string | Semver (e.g. `1.0.0`) |
| `author` | string | Your name or handle |

### Optional Fields

| Field | Type | Notes |
|-------|------|-------|
| `tags` | list | Additional search terms |
| `dependencies` | list | Required tools/packages |
| `min_claude_version` | string | Minimum Claude model version |

---

## Approved Categories

| # | Category | Description |
|---|----------|-------------|
| 1 | `Documents & Files` | PDF, Office, markup, and document generation |
| 2 | `Creative & Design` | Visual design, art, UI, and creative output |
| 3 | `Development` | Code generation, review, testing, and architecture |
| 4 | `Data & Analytics` | Data processing, ML, statistics, and visualisation |
| 5 | `Writing & Communication` | All forms of professional writing |
| 6 | `Business & Productivity` | Planning, operations, and business processes |
| 7 | `Education & Learning` | Courses, quizzes, explanations, and study aids |
| 8 | `Research & Analysis` | Academic research, fact-checking, and analysis |
| 9 | `DevOps & Infrastructure` | Cloud, containers, CI/CD, and IaC |
| 10 | `Security` | Threat modelling, compliance, and vulnerability analysis |
| 11 | `Media & Content` | Video, podcasts, SEO, and content strategy |
| 12 | `Integrations & Automation` | APIs, bots, workflows, and third-party integrations |

---

## Markdown Body Sections

The body is free-form Markdown. We recommend these sections:

```markdown
# Display Name

## Overview
One paragraph explaining what this skill does and why it exists.

## When to Use This Skill
Bullet list of trigger scenarios.

## Instructions
What Claude should do when this skill is active.
Numbered steps, rules, or guidelines.

## Examples
### Example 1 — Basic Usage
**User:** ...
**Claude:** ...

### Example 2 — Advanced Usage
**User:** ...
**Claude:** ...

## Guidelines
Dos and don'ts for high-quality output.

## Dependencies
List of required tools, packages, or services.

## Platforms
Where this skill is available.
```

---

## Description Writing Guide

The `description` field is the most important field — it determines when Claude picks up your skill.

**Good descriptions:**
- `"Create, read, edit, and manipulate Word .docx files with full formatting."`
- `"Build GitHub Actions workflows — CI, CD, automated releases, and composite actions."`

**Bad descriptions:**
- `"Helps with Word"` — too vague
- `"This skill enables Claude to assist users with Microsoft Word document creation, editing, and manipulation tasks"` — too long

**Formula:** `[Verb] [object] — [specific capabilities list].`

---

## Platforms Guide

| Platform | When to include |
|----------|----------------|
| `claude.ai` | Skill works via chat in Claude.ai |
| `claude-code` | Skill requires file system or code execution |
| `api` | Skill can be injected as a system prompt via API |

---

## Versioning

Follow semver:
- `1.0.0` → initial release
- `1.0.1` → bug fix / wording improvement
- `1.1.0` → new examples or guidelines added
- `2.0.0` → breaking change to instructions

---

## Quality Checklist

Before submitting a skill, verify:

- [ ] `name` matches the folder name exactly
- [ ] `description` is ≤ 120 chars and starts with an action verb
- [ ] At least 2 examples are included
- [ ] Instructions are actionable (not vague)
- [ ] Guidelines include at least 3 dos/don'ts
- [ ] All required frontmatter fields are present
- [ ] Version is set to `1.0.0` for new skills

---

*Specification maintained by [InBharat AI](https://github.com/inbharatai) · See [claude-skills](https://github.com/inbharatai/claude-skills)*
