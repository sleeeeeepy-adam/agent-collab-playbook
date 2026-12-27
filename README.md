# Agent Collaboration Playbook

**AI 说做完了，哪些结果还能复验？** 给每项要求绑定文件、观察和指纹。交付物变化后，旧记录会失效。适合多步骤开发、跨会话交接和审稿。

Track acceptance criteria and verify evidence after handoffs. The checker flags changed files, unfinished work and stale review records. It cannot authenticate reviewers, execute recorded commands or detect requirements omitted from the ledger.

|可单独安装的目录|用途|
|---|---|
|[task-checklist](task-checklist/SKILL.md)|主技能。记录任务、证据、阻塞和独立复核|
|[collaboration-playbook](collaboration-playbook/SKILL.md)|按需查阅八篇协作建议|
|[workspace-cleanup](workspace-cleanup/SKILL.md)|默认只读，输出整理预览|

**试用提示词**

> 请按原需求逐项验收这次修改，列出哪些结果有证据、哪些还不能确认，并把复核绑定到最终文件。

只需要验收功能时，复制完整的 `task-checklist/` 子目录即可。另两个技能按需选择。旧版同名技能请先备份和比较。详见 [清单格式与复核方法](task-checklist/references/protocol.md)。

## 快速验证 / Quick start

在仓库根目录运行以下命令。需要 Python 3.12 或更高版本，仅使用标准库，无需账号或 API 密钥。根据本机安装方式，可将 `python` 替换为 `python3` 或 `py -3.12`。直接使用脚本无需安装技能。若安装为技能，保留子目录结构，重载客户端后核对技能名。

Run from the repository root with Python 3.12+. No package install is required. The first command should return PASS. Tests include failing inputs. For agent use, keep the skill folder and its supporting files together.

```sh
python -B task-checklist/scripts/check.py examples/ledger.json
python -B task-checklist/scripts/check.py examples/reviewed-demo.json
python -B -m unittest discover -s tests -v
```

### 看一眼失败结果 / Try a failing case

把整个 `examples/` 复制到独立目录。运行上面两条检查命令时使用副本的路径。每次实验都从未修改的示例开始。

|在副本中做什么|预期结果|
|---|---|
|不改任何文件，运行 `ledger.json`|返回 `PASS`，任务 T1 有一个文件证据。此例不要求独立复核|
|把 `result.txt` 的 42 改为 41|返回 `FAIL`，错误含 `T1 evidence 1: empty or changed`|
|只修改 `reviewed-demo.json` 的 `criterion`|返回 `FAIL`，提示 `review stale or not passed`。复核对应旧版本|

Copy the entire `examples/` folder outside the repository. Change 42 to 41 in the copy of `result.txt` and run the checker on the copied ledger. Expect exit 1. Review the change before recording a new digest. The reviewed example uses a fictional reviewer.

真实项目把证据放在清单目录或其子目录，用相对路径引用。先核实证据的含义，更新观察和文件指纹，再进行复核。即使所有检查都通过，仍需对照原始需求查漏项。

|退出码 / Exit|含义 / Meaning|
|---|---|
|0 PASS|已配置的检查通过 / configured checks passed|
|1 FAIL|发现不一致或未满足条件 / discrepancy or unmet condition|
|2 INVALID|输入、路径、格式或运行错误 / invalid input or execution error|

使用可信的本地 UTF-8 JSON 文件。脚本不联网、不执行输入中的命令、不改写源文件。终端和调用工具可能记录输出，公开前请核查标识符、文件名、数字和指纹。

## 贡献与安全 / Contributing safely

反馈请附版本、最小合成样本、命令、预期和实际退出码。修改规则时补充正反测试。不要在公开 Issue、日志或提交记录中放入凭据、真实报告或客户数据。安全问题优先通过仓库启用的私下报告渠道联系维护者。

Use synthetic reproductions and include expected and actual results. Keep private inputs outside the checkout. Report sensitive issues privately.

[MIT](LICENSE) 适用于本仓库可授权的代码与文档。使用者需自行确认输入和第三方材料的权利。
