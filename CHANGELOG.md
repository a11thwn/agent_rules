# CHANGELOG

此文件用于记录项目的所有修改历史，确保每次修复、优化或新增功能都有迹可循。
请按照以下格式填写：

---

## [2026-12-12] - Claude Code 入口引用公共工程规范
### 问题描述
- Claude Code 入口重复维护工程规则，引用的章节已改名。

### 分析原因
- 独立摘要未随公共规范同步更新。

### 解决方案
- 通过 `@AGENTS.md` 引入同目录的公共规范。

### 改动内容
- 新增精简的 `CLAUDE.md` 入口，移除本地旧稿中的重复条款。

### 影响范围
- 仅作用于本仓库。Codex 安装脚本和第三方技能版本保持不变。

### 后续计划
- 公共条款统一在 `AGENTS.md` 维护。

## [2026-12-12] - 补充 AI Agent 部署 Codex 规则的提示词
### 问题描述
- 换机器时需要一段可直接交给 Agent 的部署指令。

### 分析原因
- README 原有的 Agent 指令用于初始化当前项目，容易与全局规则安装混淆。

### 解决方案
- 分开标注两个入口，说明首次安装、更新、冲突处理和验收方式。

### 改动内容
- 新增 `docs/Codex部署提示词.md`，提供完整提示词和新会话验收问题。
- 在 README 增加可复制的短指令和文档链接。

### 影响范围
- 仅更新文档，安装脚本和规则正文保持不变。

### 后续计划
- 安装参数或校验项变化时同步更新提示词。

## [2026-12-12] - 增加 Codex 跨机器部署入口
### 问题描述
- 跨项目维护工程规则时，容易出现版本差异。

### 分析原因
- 项目规则与通用规范缺少统一的维护入口。

### 解决方案
- 由 Codex 全局规则引导按需读取公共规范，项目保留专属要求。

### 改动内容
- 精简公共协作规则，新增 codex/AGENTS.md、setup_codex.py 和 README 部署说明。支持预览、备份、替换校验和重复安装，不分发本机账号配置。

### 影响范围
- 影响开发协作与规则加载，业务运行逻辑不变。

### 后续计划
- 新机器部署后核对全局规则与项目专属要求。

## [2026-09-22] - 明确测试与真实流程验收标准
### 问题描述
- 缺少真实流程验收标准
- 评审偏重单元测试数量

### 分析原因
- 未区分检查通过与功能可用
- 缺少成功验收的证据要求

### 解决方案
- 用户行为与复杂功能优先 E2E 验收
- 按风险选择单元与集成测试
- 要求明确断言和可核验产物
- 区分实现完成与验收完成

### 改动内容
- 更新 `AGENTS.md` 测试与验收原则
- 同步 `opencode_rules/AGENTS.md`
- 调整 `opencode_rules/SKILLS/code-review.mdc` 检查项
- 同步 `setup_agent_rules.sh` 内嵌规则
- 同步 `init_agent_rules.sh` 内嵌规则与日志

### 影响范围
- 统一开发与评审的验收口径
- 新项目安装时获得更新规则
- 不改变安装脚本执行逻辑

### 后续计划
- 根据实际验收补充必要例外

## [2026-03-20] - 调整单文件行数约束为分层规则
### 问题描述
- `260 行` 作为统一硬限制偏紧
- 容易引发机械拆分与过度碎片化

### 分析原因
- 规则只看行数，未区分职责边界
- 集中声明文件与生成文件不适合套用同一阈值
- 旧规则对评审触发线与例外场景定义不足

### 解决方案
- 将单文件约束改为“建议值 + 评估线 + 硬上限”
- 新增判断原则、允许超限场景、必须拆分信号
- 同步 OpenCode 规则、安装脚本与技能模板

### 改动内容
- 更新 `AGENTS.md`：将 `≤ 260 行` 升级为分层规则
- 更新 `opencode_rules/AGENTS.md`：同步新规则
- 更新 `opencode_rules/README.md`：同步代码质量约束的新口径说明
- 更新 `setup_agent_rules.sh` 与 `init_agent_rules.sh`：同步内嵌规则模板
- 更新 `opencode_rules/SKILLS/refactor.mdc`：调整重构校验项文案

### 影响范围
- 新项目初始化后默认采用更稳妥的代码规模约束
- 评审时可结合职责边界判断，而非只看行数
- 对已有项目无运行时影响，仅更新规范说明

### 后续计划
- 如后续出现执行分歧，再补充语言或场景级例外说明

## [2026-01-20] - 修复 Awesome Skills 扁平化安装
### 问题描述
- skills 目录嵌套为 `.agent/skills/antigravity-awesome-skills/skills`
- Antigravity 无法识别技能

### 分析原因
- 安装脚本直接复制/克隆仓库根目录
- 未将 `skills/*` 扁平化到 `.agent/skills/`

### 解决方案
- 安装时将 `skills/*` 扁平化到 `.agent/skills/`
- 保留 `scripts/`、`skills_index.json`、`README.md`

### 改动内容
- 更新 `setup_agent_rules.sh`：技能扁平化安装
- 更新 `tools/build_init.sh` 与 `init_agent_rules.sh`：临时目录克隆后扁平化
- 更新 `README.md`：补充扁平化说明

### 影响范围
- 新项目默认可识别 skills
- 旧项目需重新安装或手动调整

### 后续计划
- 无

## [2026-01-20] - 补充 README 一键安装指令
### 问题描述
- 需要在 README 提供可复制的安装指令
- 便于直接交给 Agent 自动部署

### 分析原因
- README 中缺少明确的“可复制指令”区块

### 解决方案
- 增加一条可复制的 Agent 安装指令
- 保留 `--no-skills` 可选说明
- 使用仓库实际 raw 地址示例

### 改动内容
- 更新 `README.md`：新增“给 Agent 的一条可复制指令”
- 重新生成 `init_agent_rules.sh`：同步内嵌 README

### 影响范围
- 文档说明更清晰
- 不影响安装逻辑

### 后续计划
- 无

## [2026-01-20] - 集成 Awesome Skills 与工作区模板增强
### 问题描述
- 现有规则库缺少稳定技能集合
- 新项目初始化缺少模板配置
- 一键部署未覆盖技能安装

### 分析原因
- Awesome Skills 未纳入安装链路
- 工作区模板未同步到本库
- init 脚本缺少技能拉取

### 解决方案
- 引入 Awesome Skills 作为内置来源
- 新增 `.context` 与 `.agent/workflows`
- 安装脚本补充技能步骤

### 改动内容
- 新增 `.context/*.md` 与 `.agent/workflows/*.md`
- 拉取 `antigravity-awesome-skills` 到 `.agent/skills/antigravity-awesome-skills`
- 更新 `setup_agent_rules.sh`：安装技能与模板目录
- 更新 `tools/build_init.sh` 与 `init_agent_rules.sh`：支持 `--no-skills`
- 更新 `README.md`、`PACKING.md`：补充部署说明

### 影响范围
- 新项目默认包含工作区模板
- 一键初始化可安装技能库
- 可用 `--no-skills` 跳过下载

### 后续计划
- 如需更多模板文件，再评估范围

## [2026-01-04] - 修复 OpenCode 配置模板错误字段
### 问题描述
- `opencode_rules/opencode.json` 配置模板包含 OpenCode 不支持的字段
- 在其他项目中使用时报错：`Unrecognized keys: "temperature", "max_steps", "agents"`
- 导致配置文件验证失败，OpenCode 无法正常启动

### 分析原因
- 配置模板误用了非官方的配置项：
  - `temperature` - 不是 OpenCode 配置项
  - `max_steps` - 不是 OpenCode 配置项
  - `agents` - 正确字段应为 `agent`（单数），且格式不同
- 这些字段可能是从其他 AI 工具配置中误复制而来

### 解决方案
- 根据官方文档 [OpenCode Config](https://opencode.ai/docs/config/) 移除无效字段
- 保留有效的配置项：
  - `instructions` - 规则文件加载 ✓
  - `permission` - 权限配置 ✓
  - `tools` - 工具配置 ✓

### 改动内容
- 修改 `opencode_rules/opencode.json`：
  - 移除 `temperature: 0.3` 字段（第 38 行）
  - 移除 `max_steps: 50` 字段（第 39 行）
  - 移除整个 `agents` 对象（第 40-56 行）

### 影响范围
- 修复后的配置符合 OpenCode 官方规范，可在任何项目中正常使用
- 不影响原有功能，仅移除无效配置项
- OpenCode Agent 协作、并行任务等功能仍可正常使用

### 后续计划
- 已完成，配置验证通过

---

## [2026-01-04] - 新增 OpenCode 规则支持
### 问题描述
- 原有规则仅支持 Antigravity 和 Cursor/VS Code，未适配 OpenCode 平台
- OpenCode 拥有独特的 Agent 协作机制、并行任务和会话管理功能，原有规则无法充分利用

### 分析原因
- OpenCode 采用不同的规则加载方式（`AGENTS.md` 在项目根目录自动加载）
- OpenCode 支持 background_task 并行执行、多 Agent 协作、会话历史等功能
- 原有规则未针对 OpenCode 特性进行优化

### 解决方案
- 创建 `opencode_rules/` 目录，存放 OpenCode 专用规则
- 保留原有代码不变，采用增量策略添加 OpenCode 支持
- 新增 OpenCode Agent 协作规范、Background Task 最佳实践、会话管理指南
- 提供可复用的 Agent Skills（code-review、bug-fix、refactor）

### 改动内容
- 新增 `opencode_rules/` 目录结构
- 新增 `opencode_rules/AGENTS.md` - OpenCode 专用主规则（继承原有核心约束）
- 新增 `opencode_rules/opencode.json` - OpenCode 配置模板（权限、工具、Agent 配置）
- 新增 `opencode_rules/SKILLS/` 目录和 3 个技能文件
  - `code-review.mdc` - 代码审查技能
  - `bug-fix.mdc` - Bug 修复技能
  - `refactor.mdc` - 重构技能
- 新增 `opencode_rules/scripts/templates/opencode_parallel_tasks.sh` - 并行任务脚本模板
- 新增 `opencode_rules/README.md` - OpenCode 规则使用说明
- 修改主 `README.md` - 添加 OpenCode 规则说明章节

### 影响范围
- 原有规则和安装机制保持不变，向后兼容
- 新增的 OpenCode 规则可选使用，不影响现有工作流
- 支持 OpenCode 专属功能：Agent 协作、并行任务、会话管理

### 后续计划
- 收集 OpenCode 使用反馈，持续优化规则
- 考虑添加更多 Agent Skills（如 frontend-ui-ux、document-writer）
- 探索 OpenCode MCP 服务器集成

---

## [2025-12-25 15:21:08] - 前置优化
### 问题描述
- 现有规则与安装脚本偏 Cursor 语境，且安装路径与 Antigravity 最佳实践不一致  
- `setup_agent_rules.sh` 缺少幂等/备份/dry-run/可选 Cursor 同步等能力，难以作为稳定安装器  

### 分析原因
- 规则文本存在不可执行约束（例如“永远用中文思考”）与版本策略硬编码  
- 安装脚本以固定相对路径拷贝（`../agent_rules`），不适合复制到任意项目根目录直接运行  

### 解决方案
- 重写 `AGENTS.md`：以 Antigravity 为主，补齐规则加载约定、强护栏与“以仓库锁为准”的版本策略  
- 重构 `setup_agent_rules.sh`：做成项目内安装器，支持 `--src/--dir/--dry-run/--force/--no-backup/--no-cursor`，并默认安全不覆盖  

### 改动内容
- 修改 `AGENTS.md`：修复矛盾规则；增加 Antigravity 规则目录与 Cursor 同步约定；增加终端/破坏性操作护栏  
- 修改 `setup_agent_rules.sh`：安装到 `.agent/rules/*.mdc`；可选同步 `.cursor/rules/`；覆盖备份到 `.backup/<timestamp>/`；生成 `.editorconfig` 与 `pre-commit`（存在 `.git/` 时）  
- 修改 `Debugging-Rules.md`：标题与表述改为 Antigravity 优先、Cursor 兼容  
- 新增 `README.md`：补齐最简用法说明  
- 新增 `PACKING.md`：列出后续 all-in-one 打包建议范围  

### 影响范围
- 规则安装路径从“项目根目录”迁移为 `.agent/rules/`（并可选同步 `.cursor/rules/`）  
- 执行脚本的默认行为更安全：默认不覆盖，覆盖需 `--force`，且默认备份  

### 后续计划
- 为 `setup_agent_rules.sh` 增加更细的规则来源清单（便于 init 打包自动化）  
- 下一阶段再生成 `init_agent_rules.sh`（all-in-one）  

---

## [2025-12-25 17:17:56] - 生成 init_agent_rules.sh（all-in-one）
### 问题描述
- 需要单文件脚本支持 `wget/curl | bash`，无需 clone/zip 即可复原关键文件并完成规则安装  
- 需要保证幂等、安全、可验证，且兼容 macOS/Linux bash  

### 分析原因
- 仅靠 `setup_agent_rules.sh` 仍需要“先拿到仓库文件”，无法满足一键初始化场景  
- 缺少可复现的打包机制，后续维护容易漂移  

### 解决方案
- 新增 `tools/build_init.sh`：从仓库内容生成 `init_agent_rules.sh`，把需要的文本文件用 heredoc 内嵌  
- 新增 `init_agent_rules.sh`：写出目录结构与文件，并合并安装逻辑（`.agent/rules/*.mdc` + 可选 `.cursor/rules` + `.editorconfig` + `pre-commit`）  

### 改动内容
- 新增 `init_agent_rules.sh`：支持 `--dir/--force/--no-cursor/--dry-run/--verify/--manifest`  
- 新增 `tools/build_init.sh`：一键重新生成 init，保证可复现  
- 更新 `README.md`：补充 wget/curl 一键初始化用法  
- 新增 `.gitignore`：忽略 `.backup/`、`logs/`、`.DS_Store` 等  

### 影响范围
- 增加推荐入口：使用 `init_agent_rules.sh` 可在任意项目中“一次写入 + 安装”  
- 规则安装核心仍以 `.agent/rules/` 为准，并可选同步 Cursor  

### 后续计划
- 扩展 init 的内嵌范围与校验（如新增更多规则文件时自动纳入）  
- 视需要补充更严格的内容一致性校验（按 MANIFEST.sha256 对比）  

## [2025-09-08 15:05:00] - [版本号/提交哈希]
### 问题描述
- 简要说明发现的问题或缺陷  
- 如果有 Issue ID 或任务编号，请写上  

### 分析原因
- 用简洁语言说明问题产生的原因  

### 解决方案
- 描述采取了什么方法修复或优化  

### 改动内容
- 列出修改的文件和主要变更点  
- 建议使用项目内的 `git diff` 输出节选  

### 影响范围
- 说明这次改动可能影响的功能模块或用户行为  

### 后续计划
- 如果需要进一步优化或测试，在这里写上 TODO  

---

## 示例

### [2025-09-04] - v1.0.1
**问题描述**
- 用户登录时偶发 500 错误（Issue #123）  

**分析原因**
- Session 管理逻辑中，未处理空 Token 的异常情况  

**解决方案**
- 在 `auth/session.py` 中添加 Token 校验逻辑  

**改动内容**
- 修改 `auth/session.py`  
- 更新 `tests/test_session.py`  

**影响范围**
- 登录相关接口  
- Session 校验逻辑  

**后续计划**
- 增加更多单元测试覆盖异常情况  
