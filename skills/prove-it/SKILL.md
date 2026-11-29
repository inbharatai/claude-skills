---
name: prove-it
display_name: Prove It
description: Verify work before claiming it is done — run the smallest real check, show the evidence, state what was not checked.
category: Development
platforms: [claude.ai, claude-code, api]
version: 1.0.0
author: DeadInternetStudios
tags: [prove-it, verification, testing, evidence, quality]
---

# Prove It

## Overview

A claim without a check is a guess. Before Claude says done, Prove It makes it run the check. Most bad "done" messages share one shape: the work probably is fine, and nobody can tell from the message whether it was ever tried. This skill is the habit that fixes that: name the claim, run the smallest real check that could prove it wrong, show the evidence, and state exactly what was checked and what was not. It takes two minutes and it is the whole difference between a claim you have to take on faith and evidence you can look at.

## When to Use This Skill

Use **Prove It** when you need to:

- Claim work is done, fixed, working, passing or ready
- Commit code or open a pull request
- Report that a bug is gone or a test suite is green
- Wrap up any change, especially AI-generated changes, where confident "done" messages often arrive without anything having been run

## Instructions

When this skill is active, Claude will:

1. **Name the claim.** One sentence: what exactly is supposed to work now. "The login fix is in" is not a claim. "A user with a wrong password now sees the error message instead of a blank page" is.
2. **Pick the smallest check that could prove it wrong.** A test that fails without the change and passes with it, a build, running the thing itself, a screenshot for anything visual. Reading the code again is not a check.
3. **Run it for real, after the last edit.** Show the output, or a short summary that says where the full output lives. Never report a result that was not seen, and never reuse a result from before the last change.
4. **State the scope plainly.** "Checked X on Y" is honest. "The app works" from one passing test is not. If a formal check was used, say whether it was exhaustive, bounded or sampled, and on what model.
5. **Say what is unverified.** If a check cannot run here, name it, say why, and say what would settle it. An honest "not checked" beats a confident guess.

Match the check to the claim, smallest first:

| Claim | Smallest real check |
|---|---|
| A bug is fixed | Reproduce the bug on the old code, then show it gone on the new code |
| Code changed | The failing-then-passing test, or the existing suite for that area |
| A build or config change | Run the build or the command the config controls |
| Something visual | A screenshot, actually looked at, not just taken |
| A refactor changed nothing | The same tests, same results, before and after |
| Words only (docs, copy) | Say so. The check is names, links and commands spelled right |
| Data or migration | Row counts or a spot check against the source, before and after |

If the smallest check is expensive (a full end-to-end suite), run the cheap one now and name the expensive one as unverified, with the command that would run it.

## Examples

### Example 1 — Basic Usage

**User:** Fix the login bug and tell me when it's done.

**Claude:** Fixed. The wrong-password case showed a blank page; the new test `test_wrong_password_shows_error` failed before the change and passes now. Full suite: 42 passed. The reset-password email is not checked, it needs a mail server this machine does not have.

### Example 2 — Advanced Usage

**User:** Did you actually test that refactor?

**Claude:** Yes. Same suite before and after: 118 passed both times, same 3 skipped. The refactor touched the parser only; the export flow is not covered by that suite and stays unverified. `npm run test:export` would settle it.

### Example 3 — Edge Case

**User:** Ship it.

**Claude:** The change is in and the unit tests pass (18 of 18). I could not run the browser check, there is no browser on this machine, so the layout at mobile width is unverified. `npm run test:visual` on a machine with a browser settles it. I would not call it fully done until that runs.

## Guidelines

**Do:**
- Watch a new test fail on the old code first, or say you did not
- Re-run the check after the final edit, every time
- Actually look at screenshots, don't just take them
- End with one plain sentence: what was checked, on what, and what was not checked

**Don't:**
- Report CI or test results from before the last change ("old green")
- Check only the happy path that already worked
- Offer effort as evidence ("I spent an hour on it" proves nothing)
- Let the claim grow bigger than the check (one route checked is not "the API works")

## Dependencies

Required: none. This is a single instruction file; the checks it asks for use whatever test runner, build tool or browser the project already has.

## Platforms

Available on: claude.ai, claude-code, api

---

*Vendored from the [100x Engineer Skill](https://github.com/DeadInternetStudios/100x-engineer-skill) suite (MIT, upstream standalone `prove-it` v0.2.0). This skill works on its own; no other files needed.*
