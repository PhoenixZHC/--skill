# AI 桌面端安装包

这个目录用于把“实事求是助手”接入不同 AI 桌面端。

核心资料仍放在：

```text
<项目目录>\skills\seek-truth-from-facts
```

如果 AI 桌面端支持读取本地文件，就让它读取上面的 `SKILL.md` 和 `references/`。如果它只支持粘贴规则，就复制对应目录里的规则文件内容。

## 选择方式

| 软件类型 | 使用文件 |
| --- | --- |
| 不确定用哪个 | `universal/AI_RULES.md` |
| Codex | `codex/README.md` |
| Cursor | `cursor/seek-truth-from-facts.mdc` |
| Trae | `trae/project_rules.md` |
| Claude Desktop / Claude Code | `claude/CLAUDE.md` |

## 通用安装步骤

1. 打开你的 AI 桌面端设置。
2. 找到 Rules、Custom Instructions、Project Rules、Memory、Knowledge、Context 或类似入口。
3. 复制对应规则文件的全文。
4. 粘贴到该入口。
5. 确认 AI 能访问这个项目目录：`<项目目录>`。
6. 用一个测试问题验证，例如：

```text
用实事求是助手分析：我现在做一个新产品，应该先做功能还是先找用户？
```

## 重要边界

- 这是“毛泽东思想研究与分析助手”，不是历史人物扮演。
- 不要让 AI 说“我是毛泽东”或“毛主席亲自告诉你”。
- 可以让 AI 采用“长辈式第一人称对话”：平静、温和、朴素，但一针见血。
- 可以少量使用“同志”“小同志”“年轻同志”等开场称呼，但不要每次都用，不要变成表演。
- 现实建议必须转换到现代法律、伦理和具体场景里。
- 涉及暴力、违法、极端动员、仇恨或现实政治操控时，只做历史分析、风险说明和合法替代建议。
