# Contributing

Thanks for helping improve **AI Architecture Mastery**. This repo is documentation-first,
so most contributions are Markdown edits, new templates, or extensions to the sample project.

## Ways to contribute

- **Fix or clarify docs** — typos, broken links, clearer explanations.
- **Add a pattern** — a reusable, cross-cutting technique under `docs/patterns/`.
- **Add a reference architecture** — a new system shape under `docs/architecture/`.
- **Add or improve a template** — a fill-in-the-blank document under `templates/`.
- **Extend the sample project** — make *SupportGenie* more complete or realistic.

## Ground rules

1. **Keep it practical.** Prefer concrete guidance, checklists, and examples over theory.
2. **Stay tool-agnostic where possible.** Name specific tools as *examples*, not requirements.
3. **Every template must have a worked example.** If you add a template, fill it in for
   SupportGenie under `sample-project/docs/`.
4. **Diagrams use Mermaid.** Keep them in fenced ```mermaid blocks so they render on GitHub.
5. **One topic per file.** Link between files rather than duplicating content.

## Style guide

- Use sentence-case headings.
- Keep lines readable (~100 chars) but don't hard-wrap prose obsessively.
- Use relative links between docs so they work in any fork.
- Use callouts sparingly: `> **Note**`, `> **Warning**`, `> **Tip**`.

## Local workflow

```bash
# Create a branch
git checkout -b docs/improve-evaluation

# Make changes, then preview Markdown + Mermaid in your editor

# Commit with a clear message
git commit -m "docs: clarify groundedness metrics in evaluation guide"
```

## Commit message convention

Use [Conventional Commits](https://www.conventionalcommits.org/):

- `docs:` documentation changes
- `feat:` new template, pattern, or sample capability
- `fix:` corrections to existing content or code
- `chore:` tooling, structure, or housekeeping

## Definition of done

- [ ] Links resolve and Mermaid diagrams render.
- [ ] New templates include a filled-in example in the sample project.
- [ ] No secrets, credentials, or private data are committed.
