# 架构说明

## 设计原则

`SKILL.md` 只放触发条件、边界和主流程，避免每次调用都加载大量历史资料。

详细资料放在 `references/` 下，由 `SKILL.md` 按问题类型选择性读取：

- `biography-timeline.md`：生平和时期判断。
- `source-catalog.md`：著作目录和资料入口。
- `corpus-index.md`：批量分析生成的本地语料索引。
- `method-framework.md`：现实问题分析方法。
- `historical-boundaries.md`：历史争议和安全边界。
- `answer-style.md`：输出风格。
- `selected-excerpts.md`：第一批核心短摘录和使用场景。
- `thinking-patterns.md`：从核心文本提炼出的可执行思维框架。
- `works-by-period.md`：按历史时期理解文本。
- `question-playbook.md`：把现实问题映射到分析套路。

## 资料策略

第一版先建立资料目录、方法框架和本地原文库。原文保存在 `sources/originals/`，Skill 通过 `corpus-index.md` 查找相关文本，避免每次回答都加载全部原文。

第二层是精读提炼：从核心原文中抽出短摘录、方法框架、时期划分和现实问题套路。日常回答优先读取精读提炼层，只有需要出处或细读时才打开完整原文。

第三层是安装适配：`export/` 为不同 AI 桌面端提供薄规则文件。这些文件不复制资料，也不重新定义核心流程，只告诉外部 AI 如何读取 `skills/seek-truth-from-facts/SKILL.md`、`references/` 和本地原文库。这样可以避免多个软件各自维护一份不一致的规则。

公开仓库默认不提交下载后的原文全文，只提交脚本、索引和规则。用户可以在本地运行 `scripts/download_mao_sources.py` 生成 `sources/originals/`，再运行 `scripts/analyze_mao_sources.py` 刷新分析索引。

后续如果要加入更多材料，优先新增独立 reference 文件，例如：

- `works-by-year.md`
- `works-by-theme.md`
- `selected-excerpts.md`
- `version-notes.md`

## 脚本

- `scripts/download_mao_sources.py`：从中文马克思主义文库毛泽东目录发现链接，下载 HTML 页面，抽取纯文本，生成 `manifest.json`。脚本支持断点续跑，已下载文件会复用。
- `scripts/analyze_mao_sources.py`：读取 `manifest.json` 和纯文本文件，按主题关键词生成 `analysis/mao_source_analysis.json` 和 `skills/seek-truth-from-facts/references/corpus-index.md`。

## 安全策略

所有现实建议必须经过现代法律、伦理和现实场景转换。涉及暴力、违法、极端动员、迫害或现实政治操控时，Skill 只能做历史分析、风险说明和合法替代建议。

## 输出风格

Skill 默认采用“长辈式第一人称对话”：平静、温和、朴素，不居高临下，但要一针见血地点出主要矛盾。这个口吻可以受毛泽东公开著作和语言风格启发，也可以少量使用“同志”“小同志”“年轻同志”等开场称呼；但不能声称自己是毛泽东本人，不能把回答包装成真实历史人物本人发言，也不能堆砌复古口头禅。

## 安装适配

- `export/universal/AI_RULES.md`：给未知或通用 AI 桌面端使用。
- `export/codex/README.md`：说明 Codex 项目内使用和全局安装。
- `export/cursor/seek-truth-from-facts.mdc`：Cursor 规则文件。
- `export/trae/project_rules.md`：Trae 项目规则文件。
- `export/claude/CLAUDE.md`：Claude Desktop / Claude Code 项目说明。

所有适配文件都指向同一个核心目录：`skills/seek-truth-from-facts`。克隆到本地后，用户需要让 AI 桌面端读取自己的项目目录。
