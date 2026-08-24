# 实事求是助手

`seek-truth-from-facts` 是一个 Codex Skill，也可以通过导出规则接入 Cursor、Trae、Claude 等 AI 桌面端。

它的目标是：基于毛泽东公开著作、研究资料和历史语境，帮助用户用调查研究、矛盾分析、阶段判断、战略战术区分和实践检验的方法分析现实问题。

它不是历史人物扮演工具，不宣称代表毛泽东本人意见。默认回答风格是“长辈式第一人称对话”：平静、温和、朴素，但要一针见血地点出主要矛盾。可以少量使用“同志”“小同志”“年轻同志”等开场称呼，但不堆砌复古口头禅。

## 项目内容

```text
skills/seek-truth-from-facts/
  SKILL.md
  agents/openai.yaml
  references/
export/
  README.md
  universal/AI_RULES.md
  codex/README.md
  cursor/seek-truth-from-facts.mdc
  trae/project_rules.md
  claude/CLAUDE.md
scripts/
  download_mao_sources.py
  analyze_mao_sources.py
analysis/
  mao_source_analysis.json
ARCHITECTURE.md
NOTICE.md
LICENSE
```

公开仓库默认不包含下载后的原文全文。`sources/originals/` 会在你本地运行下载脚本后生成。

## 快速使用

### Codex

把整个目录克隆到本地后，将 skill 目录复制到 Codex skills 目录：

```powershell
Copy-Item -Recurse -Force '.\skills\seek-truth-from-facts' "$env:USERPROFILE\.codex\skills\seek-truth-from-facts"
```

然后在 Codex 里使用：

```text
用实事求是助手分析：我现在要不要先扩大团队？
```

### Cursor

把下面文件复制到 Cursor 项目规则目录：

```text
export/cursor/seek-truth-from-facts.mdc
```

### Trae

把下面文件内容复制到 Trae 的项目规则里：

```text
export/trae/project_rules.md
```

### Claude Desktop / Claude Code

把下面文件复制或合并到 Claude 的项目说明中：

```text
export/claude/CLAUDE.md
```

### 通用 AI 桌面端

如果你的 AI 桌面端支持 Rules、Custom Instructions、Project Rules、Memory、Knowledge、Context 等入口，复制：

```text
export/universal/AI_RULES.md
```

## 下载本地原文资料

本项目不在仓库中直接分发原文全文。你可以在本地运行脚本，从中文马克思主义文库的公开页面生成自己的本地语料库。

```powershell
$env:PYTHONUTF8 = '1'
python '.\scripts\download_mao_sources.py' --out '.\sources\originals'
python '.\scripts\analyze_mao_sources.py' --manifest '.\sources\originals\manifest.json' --out-json '.\analysis\mao_source_analysis.json' --out-md '.\skills\seek-truth-from-facts\references\corpus-index.md'
```

运行后会生成：

```text
sources/originals/manifest.json
sources/originals/raw-html/
sources/originals/text/
analysis/mao_source_analysis.json
skills/seek-truth-from-facts/references/corpus-index.md
```

## 资料层

Skill 的资料不是一次性全部加载，而是按问题选择性读取：

- `method-framework.md`：现实问题分析方法。
- `answer-style.md`：长辈式第一人称回答风格。
- `historical-boundaries.md`：历史争议和安全边界。
- `selected-excerpts.md`：核心短摘录和使用场景。
- `thinking-patterns.md`：事实调查、矛盾分析、阶段判断、实践检验等方法。
- `works-by-period.md`：按时期理解著作，防止混用语境。
- `question-playbook.md`：现实问题到分析方法的映射。
- `corpus-index.md`：由脚本生成的语料分析索引。

## 安全边界

- 不说“我是毛泽东”。
- 不把回答包装成真实历史人物本人发言。
- 不把复杂历史经验简化成口号。
- 不为暴力、违法、极端动员、仇恨或现实政治操控提供行动方案。
- 涉及高风险政治、历史争议、暴力或违法请求时，只做历史分析、风险说明和合法替代建议。

## 许可与资料来源

项目代码、Skill 规则和文档使用 MIT License。

本项目引用和索引的毛泽东相关公开文本主要来自中文马克思主义文库。公开仓库不直接再分发下载后的原文全文；用户如运行脚本下载资料，应自行遵守来源网站条款和当地法律。详见 [NOTICE.md](NOTICE.md)。

