# Agent Collaboration Playbook

[简体中文](README.md) · [Download ZIP](https://github.com/sleeeeeepy-adam/agent-collab-playbook/archive/refs/heads/main.zip) · [Releases](https://github.com/sleeeeeepy-adam/agent-collab-playbook/releases)

**Is the file you are handing off still the one you reviewed?** Tie each acceptance criterion to evidence. Check for changed files, unfinished tasks and stale reviews before delivery.

For developers, editors and project leads handing off multi-step AI work. Bring the original request, a task ledger and the deliverables. Skip the ledger for a quick question.

![A reviewed file passes. Changing 42 to 41 in a copy invalidates the evidence for T1. Restoring the original bytes passes again.](docs/demo.en.svg)

## Try it in 30 seconds

Extract the full ZIP and open a terminal in the folder containing `demo.py`. Use Python 3.12+ with the standard library. No account, API key, model or agent is required. Substitute `python3` or `py -3.12` if needed.

```sh
python -B demo.py
```

The task asks for `19 + 23` in `result.txt`. The demo leaves the [ledger](examples/ledger.json) alone and changes `42` to `41` in a copy. If you see `T1 evidence 1: empty or changed`, inspect the diff before updating the digest. Even a line-ending change matters.

The demo uses the real checker in a temporary copy. Expect **PASS → FAIL → PASS** (checker exits `0 → 1 → 0`). The demo itself exits `0` when all three outcomes match. It restores only the sample copy and leaves your originals alone.

## Pick a skill

|Question|Folder to copy|What it gives you|
|---|---|---|
|Did the agent finish each requirement?|[task-checklist](task-checklist/SKILL.md) (start here)|A ledger of criteria, files, observations and reviews|
|How do I brief the next agent?|[collaboration-playbook](collaboration-playbook/SKILL.md)|Eight short guides on collaboration, troubleshooting and tool limits|
|What would a cleanup affect?|[workspace-cleanup](workspace-cleanup/SKILL.md)|A read-only preview by default, with reasons and recovery steps|

Only `task-checklist` includes a checker. The other two provide instructions.

## Check your own work

From the full repository root, inspect the sample JSON and run the checker directly.

```sh
python -B task-checklist/scripts/check.py examples/ledger.json
python -B task-checklist/scripts/check.py examples/reviewed-demo.json
```

Start from the [ledger format](task-checklist/references/protocol.md). Create a private ledger outside the checkout. Put the evidence alongside it or in subfolders and use relative paths. Confirm the observation and the actual bytes before saving a digest. Replace the example argument with your ledger path.

To test the review separately, copy all of `examples/` and change only the task’s `criterion` in [reviewed-demo.json](examples/reviewed-demo.json). Check that copy. Expect exit `1` and `review stale or not passed`. The reviewer in the example is fictional.

**What a pass covers** — the configured checks. Anyone who can edit the ledger can recompute digests. The checker cannot run recorded commands, authenticate reviewers, judge correctness or detect a requirement missing from the ledger. Compare against the original brief.

The checker returns `0 PASS` for the configured checks, `1 FAIL` for a discrepancy and `2 INVALID` for an input, path or execution problem.

## Models and agents

The checker runs locally in Python. The instructions are plain text. With GPT, Claude, Gemini, DeepSeek or Qwen, use a client that can read the selected files and run Python if you want executed results. A text-only chat can discuss the material you share. No model-specific performance or automatic activation was tested.

Copy one **subfolder** such as `task-checklist/` with its `scripts/` and `references/` intact. The repository contains three separate skills. Installing a single folder leaves `demo.py` and `examples/` in the original checkout. Run the demo there. Check for an existing skill of the same name first. Avoid copying `.git` or nesting the ZIP’s version folder.

|Client|Expected project path|How to find it|
|---|---|---|
|[Codex CLI](https://learn.chatgpt.com/docs/build-skills)|`.agents/skills/task-checklist/SKILL.md`|`/skills` or `$task-checklist`|
|[Claude Code](https://code.claude.com/docs/en/skills)|`.claude/skills/task-checklist/SKILL.md`|`/task-checklist`|
|[Gemini CLI](https://geminicli.com/docs/cli/skills/)|`.gemini/skills/task-checklist/SKILL.md`|`/skills reload` then `/skills list`|

**Verification scope** — Codex CLI `0.180.0-alpha.5.1` on Windows listed all three skills in an isolated project via [skills/list](https://learn.chatgpt.com/docs/app-server). The Python checks ran separately. Claude Code and Gemini CLI paths follow their documentation. These clients, Cursor and Trae have no end-to-end test here. Gemini CLI also recognizes `.agents/skills/`, so use only one location.

**After installing in Codex CLI**, run this from your test project root. For this example, also copy the complete top-level `examples/` to `playbook-samples/examples/` in your test project.

```sh
python -B .agents/skills/task-checklist/scripts/check.py playbook-samples/examples/ledger.json
```

Example prompt

> $task-checklist Check playbook-samples/examples/ledger.json and its evidence read-only. Map each requirement to checks you actually ran, their exit codes and anything still unverified. Preserve the original digests and show changes first.

## Privacy and contributing

Use trusted local UTF-8 JSON. The checker does not use the network, edit your source files or run commands found in its input. Agents may send context to a provider. Limit access to the files you intend to share. Keep private inputs outside the checkout. Paths, identifiers, figures and hashes may appear in logs.

Run `python -B -m unittest discover -s tests -v` from the full repository. When changing rules, test both accepted and rejected inputs. For feedback, include the version, a minimal synthetic example, command, expected and actual exit codes. Keep credentials, private reports and customer data out of public issues. [Report vulnerabilities privately](https://github.com/sleeeeeepy-adam/agent-collab-playbook/security/advisories/new).

[MIT](LICENSE) covers the code and documentation we can license. Check rights to inputs and third-party material separately.
