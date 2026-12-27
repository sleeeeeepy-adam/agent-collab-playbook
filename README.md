# Agent Collaboration Playbook

[English](README.en.md) · [下载完整 ZIP](https://github.com/sleeeeeepy-adam/agent-collab-playbook/archive/refs/heads/main.zip) · [版本记录](https://github.com/sleeeeeepy-adam/agent-collab-playbook/releases)

**AI 昨天交付的文件，今天还是验收过的那份吗？** 给每项要求留下一条可复查的记录。交接前检查文件有没有变、证据是否缺失、复核记录是否过期。

适合让 AI 写代码、改文稿或接力完成多步骤任务的开发者、编辑和项目负责人。准备原始需求、验收清单和交付文件。简单问答可以跳过。

![验收清单与原文件一致时通过。把副本里的 42 改成 41 会触发 T1 文件变化警告。恢复副本后再次通过。](docs/demo.svg)

## 30 秒试用

解压完整仓库，在能看到 `demo.py` 的目录打开终端。需要 Python 3.12 或更高版本，仅用标准库。无需账号、API 密钥、模型或 Agent。按本机情况可将 `python` 换成 `python3` 或 `py -3.12`。

```sh
python -B demo.py
```

示例任务要求把 `19 + 23` 的结果写进 `result.txt`。演示保留 [验收清单](examples/ledger.json)，只把文件副本里的 `42` 改成 `41`。看到 `T1 evidence 1: empty or changed` 时，先查文件差异。换行变化也会改变文件指纹。

演示在临时副本上运行真实检查器，预期为 **PASS → FAIL → PASS**，检查器分别退出 `0 → 1 → 0`。三次符合预期时，演示程序本身退出 `0`。恢复操作只针对示例副本，原文件保持不变。

## 按需选一个技能

|你遇到的问题|复制哪个目录|能得到什么|
|---|---|---|
|AI 说已经做完，怎样逐条验收？|[task-checklist](task-checklist/SKILL.md)（推荐先用）|把验收条件与文件、观察和复核记录对应起来|
|换窗口后反复解释，怎么交接？|[collaboration-playbook](collaboration-playbook/SKILL.md)|八篇按需查阅的协作指南，涵盖提问、排障和能力边界|
|清理目录时怕删错文件？|[workspace-cleanup](workspace-cleanup/SKILL.md)|默认只读，列出候选、理由和恢复方法|

后两个是工作指南。自动检查器随 `task-checklist` 提供。

## 换成自己的材料

先在完整仓库根目录直接检查示例，查看 JSON 输出。

```sh
python -B task-checklist/scripts/check.py examples/ledger.json
python -B task-checklist/scripts/check.py examples/reviewed-demo.json
```

按 [清单格式](task-checklist/references/protocol.md) 把原需求拆成可验证的条件。在仓库外建立自己的清单，把证据文件放在清单同级或子目录，用相对路径引用。观察结果和文件内容都核实后再记录指纹。用实际清单路径替换示例参数。

想看复核为什么会过期，可以另复制整个 `examples/`，只改 [reviewed-demo.json](examples/reviewed-demo.json) 里任务的 `criterion`，用副本路径检查。预期退出 `1` 并提示 `review stale or not passed`。示例复核人是虚构的。

**通过意味着什么？** 清单里配置的条件通过。工具不会执行清单中记录的命令，也不能确认复核人身份、判断内容正误或发现漏写的需求。任何能改清单的人都能重算指纹。交付前还要回看原始要求。

检查器退出码为 `0 PASS` 时表示已配置的检查通过，`1 FAIL` 表示发现不一致，`2 INVALID` 表示输入、路径或运行有问题。

## 适用模型和 Agent

**模型**　检查器只需要本机 Python。GPT、Claude、Gemini、DeepSeek、Qwen 等模型可参考文字流程。纯文本聊天只能分析你提供的材料。需要实际验收时，客户端还要能读指定文件、运行 Python 并返回结果。没有逐一测试各模型的效果或自动触发。

**安装**　从完整仓库复制所选的**子目录**，例如 `task-checklist/`，保留里面的 `scripts/` 和 `references/`。整个仓库含三个独立技能。单装时，顶层的 `demo.py` 和 `examples/` 不会随之复制。要重放示例，请在完整仓库里运行演示。先比对同名技能，避免覆盖。不要复制 `.git`，也不要多套一层解压后的版本目录。

|客户端|项目内应看到的路径|怎样找到技能|
|---|---|---|
|[Codex CLI](https://learn.chatgpt.com/docs/build-skills)|`.agents/skills/task-checklist/SKILL.md`|`/skills` 或 `$task-checklist`|
|[Claude Code](https://code.claude.com/docs/en/skills)|`.claude/skills/task-checklist/SKILL.md`|`/task-checklist`|
|[Gemini CLI](https://geminicli.com/docs/cli/skills/)|`.gemini/skills/task-checklist/SKILL.md`|`/skills reload` 后用 `/skills list`|

**验证范围**　Windows 上的 Codex CLI `0.180.0-alpha.5.1` 在隔离项目中通过 [skills/list](https://learn.chatgpt.com/docs/app-server) 识别了全部三个技能。Python 命令另行实测。Claude Code 和 Gemini CLI 的路径依据官方文档。它们与 Cursor、Trae 均未在本项目做端到端测试。Gemini CLI 也能读取 `.agents/skills/`，两处选一处即可。

**安装到 Codex CLI 后**，从试用项目根目录运行下面的命令。下面假设你还把仓库顶层 `examples/` 完整复制到了试用项目的 `playbook-samples/examples/`。

```sh
python -B .agents/skills/task-checklist/scripts/check.py playbook-samples/examples/ledger.json
```

试用提示词

> $task-checklist 请只读核对 playbook-samples/examples/ledger.json 及其证据。按原始要求逐项报告实际执行的检查、退出码和未核实项。遇到文件变化，保留原指纹，先告诉我差异。

## 隐私与反馈

仅使用可信的本地 UTF-8 JSON。检查器不联网、不改写源文件、不执行输入中的命令。Agent 可能将上下文发给模型服务，只授权需要读取的文件。真实材料放在仓库外。日志可能包含文件名、标识符、数字和指纹。

完整仓库可运行 `python -B -m unittest discover -s tests -v`。改规则时补充正反测试。反馈请附版本、最小合成样例、命令、预期与实际退出码。不要在公开 Issue、日志或提交中放凭据、真实报告或客户数据。安全问题请[私下报告](https://github.com/sleeeeeepy-adam/agent-collab-playbook/security/advisories/new)。

[MIT](LICENSE) 适用于本仓库可授权的代码与文档。输入和第三方材料的权利需另行确认。
