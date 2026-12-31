# AI Environment

Shared execution instructions and tools for Codex, Claude Code and other agents.
Start with [AGENTS.md](AGENTS.md). Claude Code has a [separate entry point](CLAUDE.md).

## Try it locally

Run from the repository root with Python 3.9+.

```sh
python3 scripts/route.py "pm only: Compare two test methods"
python3 scripts/route.py "pm critique: Review this release"
python3 scripts/route.py "Compare two test methods"
python3 -m unittest discover -s tests -v
```

The offline router prints the mode, instruction paths and draft. An agent reads the instructions and does the work. The CLI never calls a model or runs the draft. Without Python, follow the same routing table in AGENTS.md.

## Where things belong

| Path | Purpose |
| --- | --- |
| `.agents/skills/` | Repository-scoped Codex skills |
| [skills](skills/README.md) | Reusable agent instructions, including on-demand third-party skills |
| [scripts](scripts/route.py) | Local tools |
| [templates](templates/task.md) | Reusable task briefs and [evidence records](templates/evidence.md) |
| [environments](environments/README.md) | Runtime requirements and setup |
| [workspaces](workspaces/README.md) | Optional isolated task areas |
| [tests](tests/test_route.py) | Offline regression checks |

Second-Brain owns durable knowledge, decisions and user context. Keep execution assets here. This repository is public. Read only authorized context needed for a task and keep it outside this checkout. Send durable findings to Second-Brain through a separate reviewed PR when authorized. Never mirror private content here.

## EngTools review and verification

Open a new Codex session at the repository root. Use [Ponytail](skills/ponytail/SKILL.md) (on demand: `skill ponytail:`) to keep coding and review changes small, [Verification Before Completion](.agents/skills/verification-before-completion/SKILL.md) to check claims against fresh evidence, and [Excel VBA Add-in](.agents/skills/excel-vba-addin/SKILL.md) for changes to an Excel VBA `.xlam`.

| Vendored skill | Upstream commit | License |
| --- | --- | --- |
| Ponytail | [`c01848810e995f356b91dfcf5d1d24fa8c5dda67`](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail) | [MIT](skills/ponytail/LICENSE) |
| Verification Before Completion | [`522986dabe61efd8bee711a6ffe30df679cf6195`](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion) | [MIT](.agents/skills/verification-before-completion/LICENSE) |

## Design references

The optional prompt workflow uses a small command subset inspired by [Prompt Master](https://github.com/nishkarsh-shah/prompt-master). The [Prompting Master Brain](https://github.com/AgriciDaniel/prompting-master-brain) reference informs the separation of shared task context from agent entry points. Both are external references. No upstream installation, model selection service or background synchronization is required.

This layout replaces the previous domain-specific root. Update any external instructions pointing to the former root files before switching branches.

## License

[MIT](LICENSE). Third-party skills and vendored code keep their own licenses, listed in the [skill catalog](skills/README.md) and in the license or notice files beside them.
