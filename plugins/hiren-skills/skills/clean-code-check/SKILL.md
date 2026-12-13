---
name: clean-code-check
description: Check a change against the project's own design patterns and the "reads without comments" rule before it is committed. Use after writing or changing code, when the user asks whether code is clean or follows the patterns, or before a push. Works in any language; the project's pattern table comes from the project itself or from a local.md beside this file.
---

# Clean code check

If a file `local.md` sits beside this one, read it first: it holds the user's own pattern table and commands for their projects. It wins over this file where they differ. It is not part of the shared skill.

The standard: someone who reads a class or module from top to bottom can follow what happens without the comments. Comments say why, never what. Run this on the diff (the branch against its base, or the uncommitted changes) before every commit.

## 1. Put each piece where the project's patterns say

Find the project's own pattern table before judging anything. Look, in this order: `local.md` beside this file, a project skill with this name, `AGENTS.md` or `CLAUDE.md`, `PROJECT.md`. If there is none, read three sibling files of the thing you changed, write down the pattern they follow, and say in your report that you derived it.

These rows hold in most backends. Use them where the project has no rule of its own:

| What it is | Where it goes | Pattern |
|---|---|---|
| Anything that calls an outside service or a model | a port (interface), an adapter per provider, a fake for tests | Adapter |
| Anything that writes | one action with one entry point: one transaction, then an event after commit | Command |
| Side effects of a write | a listener on that event | Observer |
| A choice between behaviours | an enum or a class per option with the behaviour on it, never a `switch` in the caller | Strategy |
| Which status may follow which | one table or one function that everything asks | State machine |
| Numbers (scores, totals, trends) | plain code, never a model | |

An entry point (controller, handler, facade) only routes. If it grows a private method that does work, that work belongs in one of the places above.

## 2. Read it as the owner would

- Names say what the thing is in the domain: `InvoiceReminder`, `overdueInvoices()`, not `Helper`, `process()`, `PATTERN1`.
- A function does one thing at one level. More than about 25 lines, or a callback longer than 5 lines inside a `map`: extract a named function.
- A branch reads as a sentence: `return existing ? update(existing) : create(input)`.
- No magic string shared between files: one public constant on the type that owns it.
- No fetching again what was just created; pass it back.
- A doc comment is one or two sentences of why, or of a contract that is not obvious. Delete the ones that repeat the signature.
- A constructor with more than about 8 dependencies means the class does too much; split it by responsibility.
- Everything typed; a fixed set of values is an enum or a union, never loose strings.
- What a user must not choose (owner, status, price) is not in the input type at all.

## 3. Prove it

- One test per behaviour, running without the network and without model calls (fakes).
- The project's formatter, linter and type checker clean. Use the commands the project documents; do not invent new ones.
- For a change that faces a model or an outside service: one real run, and note what came back.

## 4. Report

List what you changed to meet the above, file by file, in plain sentences. Anything you saw and did not fix goes where the project keeps its open issues (`PROJECT.md`, the tracker), with a file and a line.
