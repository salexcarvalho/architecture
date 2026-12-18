# Claude Architecture Framework

> 7 subagents and 19 Claude Code skills that discover, question, document and evolve the architecture of any repository (ADR, C4, ISO/IEC/IEEE 42010), without making anything up.

[Versão em português](README.md) | Independent project, **not affiliated with Anthropic**.

Note: the skills, agents and templates themselves are written in Brazilian Portuguese (PT-BR).

## Quickstart

```bash
git clone https://github.com/salexcarvalho/architecture.git && cd architecture
bash install.sh --dry-run   # shows what would be installed
bash install.sh             # installs into ~/.claude/agents and ~/.claude/skills
```

Then, in any repository, in a Claude Code session, say (in Portuguese): "Vamos construir a arquitetura inicial deste projeto." ("Let's build this project's initial architecture.")

## What it is

A global set of Claude Code subagents and skills to discover, analyze, question, propose, document, review and evolve the architecture of any repository.

The framework knows the **method**, not the project. Each project's context is discovered in its own repository (code, docs, configs, migrations, CI/CD, git) and in the architect's answers, and is stored in `.architecture/` inside the project.

## Principle

```
DISCOVER → READ → KNOWN → GAPS → ASK → RECORD
→ ALTERNATIVES → PROPOSE → VALIDATE → DOCUMENT → REVIEW → EVOLVE
```

- Nothing is invented. Every item has a `Status` (KNOWN, UNKNOWN, ASSUMPTION, PROPOSAL, DECISION, RISK, OPEN QUESTION) and a `Source` (repository, documentation, user, runtime, inferred).
- A proposal only becomes a decision with evidence of approval. An `ACCEPTED` ADR requires `Evidence`.
- Before asking, it searches the repository. Questions come in blocks of 3 to 7, prioritized by impact.

## Contents

| Folder | What it is |
|---|---|
| `agents/` | 7 subagents: `architecture-discovery`, `application-architect`, `data-architect`, `platform-architect`, `security-privacy-architect`, `architecture-reviewer`, `architecture-documenter` |
| `skills/` | 19 skills: `architecture` (entry point) and `architecture-{start,context,discover,interview,generate,api,data,infrastructure,devops,security,adr,tech-evaluation,review,gap-analysis,update,pdf,publish,presentation}` |
| `skills/architecture/templates/` | 30 templates (memory, documents, ADR, technology evaluation, C4 diagrams in Mermaid) and the `architecture-document/` folder (template, CSS and generator for the 42010 PDF) |
| `docs/ANALISE.md` | critical analysis and design (responsibilities, flow, memory, interview, completion criteria) |
| `docs/SPEC.md` | specification used to generate the files |
| `install.sh` | installs into `~/.claude/` with a backup of anything that already exists |

## Installation details

Files with the same name that already exist are saved to `~/.claude/arch-framework-backup-<date>/` before being replaced. `CLAUDE_HOME` overrides the target directory (default `~/.claude`).

## Usage

Inside any repository, in a Claude Code session, ask to build the initial architecture. The `architecture` skill reads `.architecture/state.md`, decides the phase and drives the flow, stopping at validation points with you. Each step can also be called directly (`/architecture-interview`, `/architecture-adr`, `/architecture-review`, ...).

## Architecture document as PDF (ISO/IEC/IEEE 42010)

The `architecture-pdf` skill (subagent `architecture-documenter`) consolidates `.architecture/` and `docs/architecture/` into an A4 PDF in the 42010 format: cover, table of contents, identification, stakeholders, concerns, viewpoints, logical, process, deployment and information views, decisions, rationale, conformance and references. Scope is your choice: current architecture, proposed, or both. An accepted ADR becomes "Decision"; a proposed one becomes "Proposal"; anything without a source becomes "To be defined" with a recorded question. The PDF goes to `docs/arquitetura/`.

```bash
# once (local, nothing global): venv with weasyprint + markdown, npm with mermaid + playwright-core, in ~/.cache/architecture-pdf
bash ~/.claude/skills/architecture/templates/architecture-document/setup.sh
```

System prerequisites: Python 3 with Pango (WeasyPrint), Node/npm, an already installed Chromium (Playwright, Chrome or Chromium; the script does not download a browser) and `poppler-utils` (`pdfinfo`, `pdftoppm`). Format guide and options: `skills/architecture/templates/architecture-document/README.md`.

## Azure DevOps wiki publishing (optional)

Publishing to an Azure DevOps wiki (`architecture-publish`) and the client deck (`architecture-presentation`) are **optional**. The framework core (discovery, interview, ADRs, documentation in `docs/architecture/` and the 42010 PDF) works with just the repository and Claude Code, with no Azure DevOps.

- `architecture-publish` produces a clean client wiki (3 standard pages: Tecnologias-Avaliadas, Componentes, Banco-de-Dados, plus landing and architecture pages) with PNG radar charts, with no internal IDs, decisions or risks; verified with `verify_wiki.py`. Commit in the wiki worktree; push only on request.
- `architecture-presentation` has two phases: REVIEW (`REVISAO.md` + `radar-data.json`) and PRODUCTION (up to 20 slides in 1920x1080 HTML, PDF and PPTX, in `docs/apresentacoes/<client-vN>/`); verified with `verify_deck.py`.
- Prerequisites: Python 3 with `venv` and `pip` (`scripts/build.sh` creates the venv with `python-pptx` and `matplotlib` if missing; nothing is installed globally), `google-chrome` on PATH (or `CHROME=<binary>`) for headless PDF, and `poppler-utils`. The legacy deck of `architecture-publish` (`build_deck.py --render`) also needs LibreOffice (`soffice`).

## Output in the project

- `.architecture/`: memory (`state.md`, `context.md`, `known-facts.md`, `assumptions.md`, `open-questions.md`, `decisions.md`, `risks.md`, `interview-log.md`, `reviews/`).
- `docs/architecture/`: documentation (`01-context` to `10-roadmap`), created only when there is real content.
- `docs/arquitetura/`: architecture document as PDF (and the Markdown source), generated by `architecture-pdf`.

## Evolving the framework

Edit the files here, run `bash install.sh` again and version the change. Nothing project-specific goes into this repository.

## License

[MIT](LICENSE). The IBM Plex fonts bundled in `skills/architecture-presentation/assets/fonts/` are under the SIL Open Font License 1.1 (see [NOTICE](NOTICE)).

This project is not affiliated with, endorsed by, or sponsored by Anthropic. Claude and Claude Code are trademarks of Anthropic.
