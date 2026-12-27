# 从失败到通过

从仓库根目录运行 `python -B task-checklist/scripts/check.py examples/ledger.json`。示例是合成的单项验收，未要求独立复核。复制 examples 到临时目录，改动 result.txt 的一个字符，重跑应报 changed。先检查修改是否符合要求，再更新观察、重新计算文件指纹并复核。

单独安装技能时，以这份技能的 `SKILL.md` 所在目录定位 `scripts/check.py`，把清单参数换为实际文件路径。示例来自完整仓库顶层的 `examples/`，单独安装不包含它。找不到清单或无法执行时，说明缺少的条件，保留未验证状态。

## 文件协议

UTF-8 JSON。所有证据路径相对于清单所在目录，使用 /，禁止向上跳转和链接。每项含 id、criterion、status 和 evidence 数组。纯文件证据的 command 与 exit 同为 null。命令证据的 file 指向日志，exit 记录整数退出码，另附交付物指纹。哈希按原始字节计算，换行变化也会使其失效。

```sh
python -c "import hashlib,pathlib,sys;print(hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest())" examples/result.txt
```

项目要求独立复核时设 require_independent 为 true，先用 review 为 null 运行。此时应退出 1，输出 revision。复核者先对照原需求找遗漏，再自行验证最可能推翻结论的命题，例如复跑边界输入、重算关键数字、检查失败日志。记录证据位置、命令、实测、未覆盖范围及结论。将下列字段填入 review 对象后重跑。

|字段|填写方法|
|---|---|
|kind、reviewer|independent 或 self，以及实际复核者标识|
|revision|检查器输出的清单版本，覆盖 review 以外的全部字段|
|verdict|仅 pass 放行。有阻塞项保留 fail|
|file、sha256|独立记录的相对路径及原始字节指纹|

检查器能发现文件变化、缺证据、失败退出码、同名复核者和过期复核。身份、执行记录真实性、需求完整性与语义正确性仍需人核实。任何能改清单的人都能重算摘要。不要把私有证据目录提交到公共仓库。

## 容易忽略的情况

- 编号与复核人标识会比较兼容字符、大小写、空格和不可见格式字符。独立复核记录的字节内容不得与任何任务证据完全相同。请单独记录复核者的观察和结论。
- UTF-8 文本、带字节序标记的 UTF-16 与 UTF-32 文本若只有空白或格式字符，会判定为空证据。二进制文件仍需人工打开确认。
- 使用没有实际副作用的示例命令测试协议。清单中的命令只作为记录，检查器不会执行。退出码 0 也不能证明执行过所声明的测试。
