## 说明
本仓库用于维护个人 AI 规则与项目初始化脚本。
OpenCode 优先，兼容 Antigravity 和 Cursor/VS Code。  

## Codex 跨机器部署

### 交给 AI Agent

将下面这段话发给目标机器上的 Agent。若它无法直接读取仓库，复制[完整部署提示词](docs/Codex部署提示词.md)发给它。文档末尾附有新会话验收方法。

```text
请读取 https://github.com/a11thwn/agent_rules 的 main 分支下 docs/Codex部署提示词.md，按其中的部署提示词为当前用户安装或更新 Codex 全局规则并校验。保留本机专属规则，替换已有文件前先问我。不要初始化业务项目。
```

### 手动部署

在 macOS 或 Linux 上使用 Git 和 Python 3.9+。新机器可直接克隆到公共规则目录。

```bash
git clone https://github.com/a11thwn/agent_rules.git ~/code/agent_rules
cd ~/code/agent_rules
python3 setup_codex.py
python3 setup_codex.py --apply
```

已有仓库时在仓库内运行 `git pull --ff-only` 后重新预览。也可从其他目录的完整仓库运行脚本。

- 全局模板来自 `codex/AGENTS.md`，写入 `$CODEX_HOME/AGENTS.md`，默认使用 `~/.codex`。重开 Codex 会话生效。
- 公共工程规范、变更日志和调试文档位于 `~/code/agent_rules/`。项目保留专属规则。新建项目时先询问是否添加 AGENTS.md。
- 已有不同文件时默认拒绝写入。需要保留机器专属规则时手动合并。确认可整份替换后才运行 `python3 setup_codex.py --apply --replace`，原文件备份到 Codex 主目录下的 `backups/rules-*/`。
- 不部署账号、凭证、Cloudflare 会话、MCP 服务或个人记忆。Codebase Memory 未配置时按全局规则退回文本检索。
- 以下旧入口用于其他工具的项目初始化，会生成项目规则副本。Codex 只需使用上面的入口。

## 最简用法
把 `setup_agent_rules.sh` 复制到任意项目根目录并执行：  
`bash setup_agent_rules.sh`  

## 一键初始化（推荐）
- wget：`wget -O init_agent_rules.sh https://raw.githubusercontent.com/a11thwn/agent_rules/main/init_agent_rules.sh && bash init_agent_rules.sh --verify`  
- curl：`curl -fsSL https://raw.githubusercontent.com/a11thwn/agent_rules/main/init_agent_rules.sh | bash -s -- --verify`  
- 跳过技能：追加 `--no-skills`  

## 维护与生成
- 重新生成 `init_agent_rules.sh`：`bash tools/build_init.sh`  

## 安装结果
- 规则安装到：`.agent/rules/*.mdc`
- 可选同步到：`.cursor/rules/*.mdc`（默认开启，可用 `--no-cursor` 关闭）
- 生成：`AGENTS.md`、`.editorconfig`
- 生成：`.context/`、`.agent/workflows/`
- 安装：`.agent/skills/`（默认）
- 技能扁平化：`.agent/skills/<skill>/SKILL.md`
- 若存在 `.git/`：生成 `pre-commit` 钩子

## 集成增强
- Awesome Skills：来源 `sickn33/antigravity-awesome-skills`
- 安装目录：`.agent/skills/`
- 工作区模板：参考 `antigravity-workspace-template`
- 新增目录：`.context/`、`.agent/workflows/`

## 旧版项目初始化指令（不用于 Codex 全局部署）
把下面整段发给 Agent，它会在当前目录执行安装：  
```
请在当前目录执行：curl -fsSL https://raw.githubusercontent.com/a11thwn/agent_rules/main/init_agent_rules.sh | bash -s -- --verify
```
如需跳过技能：在命令末尾追加 `--no-skills`  

## OpenCode 规则使用

### 快速开始
将 `opencode_rules/` 目录中的文件复制到项目根目录：

```bash
# 复制主规则和配置
cp opencode_rules/AGENTS.md /your/project/root/
cp opencode_rules/opencode.json /your/project/root/

# 可选：复制技能和脚本
cp -r opencode_rules/SKILLS /your/project/root/
cp -r opencode_rules/scripts/templates /your/project/root/scripts/
```

### OpenCode 专用功能
- **Agent 协作**：使用 explore、librarian、oracle 代理进行并行探索
- **Background Task**：多任务并行执行，大幅提升效率
- **会话管理**：利用历史会话快速查找解决方案
- **Agent Skills**：可重用的行为模式（code-review、bug-fix、refactor）

详细说明请参考 `opencode_rules/README.md`。
