# Codex 全局规则部署提示词

把下面的整段话发给目标机器上的 AI Agent。首次安装和后续更新都用这一段。无需进入业务项目。

```text
请在当前机器为当前用户部署或更新 Codex 全局规则，完成后用简体中文报告结果。

规则源为 https://github.com/a11thwn/agent_rules.git 的 main 分支。
工作目录为 ~/code/agent_rules。全局目录优先使用已设置的 CODEX_HOME，否则用 ~/.codex。
本次授权在这两个目录内获取规则、快进更新、安装缺失文件并校验。先说明影响范围，无冲突时直接完成。

获取规则
- 确认环境为 macOS 或 Linux，已安装 Git 和 Python 3.9+。缺少条件时说明具体缺项。
- 工作目录不存在时，执行 git clone --branch main https://github.com/a11thwn/agent_rules.git ~/code/agent_rules。
- 目录已存在时，核对仓库根目录、origin 的仓库身份、当前分支及本地改动。仅在确认是目标仓库、main 分支且可安全快进时，执行 git pull --ff-only origin main。核对 HEAD 与 origin/main 一致。
- 遇到同名目录冲突、本地独有提交或未提交改动时，保留现场并说明差异。不要重置、清理或覆盖。

部署规则
- 在 ~/code/agent_rules 核对 README.md 的 Codex 章节、setup_codex.py 和 codex/AGENTS.md。
- 运行 python3 setup_codex.py 预览。全部“一致”时直接验收。只有“新建”和“一致”时，执行 python3 setup_codex.py --apply。
- 如果显示“替换”，先脱敏概括差异，保留本机专属规则。只有我明确同意整份替换后，才执行 python3 setup_codex.py --apply --replace，并核实脚本生成的备份。
- 遇到非空 AGENTS.override.md、链接冲突或权限问题，报告路径和原因，不绕过保护。若写入中途失败，重新预览并列出已完成和未完成项。
- 只部署 Codex 规则。不运行旧版项目初始化脚本，不改业务项目、其他工具、账号、凭证、MCP 或个人记忆。不要输出密钥或含凭证的远端地址。

验收
- 重新运行 python3 setup_codex.py，确认四项均为“一致”。核对全局 AGENTS.md 与 codex/AGENTS.md 内容相同。确认公共目录中的 AGENTS.md、CHANGELOG.md 和 Debugging-Rules.md 均可读。
- 确认全局规则要求新建项目时先询问是否添加 AGENTS.md。不要为了验收创建真实项目。
- 报告部署状态、Git 提交号、实际路径、校验结果、备份位置（如有）及未完成项。提醒我重开 Codex 会话。没有新会话验证时，只报告文件校验结果。
```

## 新会话验收

在目标机器上新开 Codex 会话。选择业务仓库以外的目录，发送下面这段话。

```text
只根据本次会话启动时已加载的规则回答，不调用工具，不创建文件。
公共工程规范在哪里？新建项目时，如果模板没有 AGENTS.md，我也没有表明偏好，你会先问我什么？
```

预期回答包含 `~/code/agent_rules/AGENTS.md`，并询问是否在项目根目录添加 `AGENTS.md`。若回答不符，核对新会话使用的 Codex 主目录及全局覆盖文件。
