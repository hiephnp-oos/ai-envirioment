# Skills

`skills/` is not a native discovery path for Claude Code or Codex, so nothing here loads by itself. The rule is in [AGENTS.md](../AGENTS.md).

Gọi bằng cách mở đầu yêu cầu với `skill <tên>:`, ví dụ `skill front-end-design: làm trang giới thiệu phương án cảnh quan`.

| Name | Dùng để | Source | Commit | License |
| --- | --- | --- | --- | --- |
| [front-end-design](front-end-design/SKILL.md) | Cửa vào chung cho mọi việc thiết kế, tự chọn 1 trong 4 module bên dưới | This repository | | |
| [ponytail](ponytail/SKILL.md) | Viết code tối giản | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `c01848810e99` | MIT |
| [ponytail-review](ponytail-review/SKILL.md), [-audit](ponytail-audit/SKILL.md), [-debt](ponytail-debt/SKILL.md), [-gain](ponytail-gain/SKILL.md), [-help](ponytail-help/SKILL.md), [-task-to-pr](ponytail-task-to-pr/SKILL.md) | Skill phụ của Ponytail | như trên | như trên | MIT |
| [front-end-design/impeccable](front-end-design/impeccable/SKILL.md) | Thiết kế, rà soát giao diện | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | `98b3a9d307d5` | Apache-2.0 |
| [code-review](code-review/SKILL.md) | Review diff theo tiêu chuẩn và spec | [mattpocock/skills](https://github.com/mattpocock/skills) | `558baad362af` | MIT |
| [front-end-design/hallmark](front-end-design/hallmark/SKILL.md) | Thiết kế tránh kiểu "AI làm" | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | `04977e15f3df` | MIT |
| [front-end-design/ui-ux-pro-max](front-end-design/ui-ux-pro-max/SKILL.md) | Tra cứu style, màu, font, UX | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `c5bf3c9af749` | MIT |
| [front-end-design/anthropic](front-end-design/anthropic/SKILL.md) | Định hướng thẩm mỹ giao diện | [anthropics/skills](https://github.com/anthropics/skills) | `719bc4d77075` | Apache-2.0 (LICENSE.txt) |

[prompt-master](prompt-master/SKILL.md) is this repository's own skill and keeps its `pm:` prefixes.

## Lưu ý

- Files are copied unchanged from upstream. Hooks and plugin manifests are left out. Update by copying again from a newer commit.
- **impeccable**: its launcher downloads an engine binary from upstream on first run and checks it against `scripts/engine-checksums.txt`. Needs network and your approval.
- **ui-ux-pro-max**: needs Python 3.
- **hallmark**: scripts need Node. Image generation calls Together AI only if `TOGETHER_API_KEY` is set.
- **code-review**: expects an issue-tracker note from `/setup-matt-pocock-skills`, which is not included. Give it the spec path instead. The name matches Claude Code's built-in `/code-review`; use `skill code-review:` for this one.
