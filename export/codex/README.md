# Codex 安装说明

Codex 原生支持 Skill。这个项目的 Skill 位于：

```text
<项目目录>\skills\seek-truth-from-facts
```

## 项目内使用

在 `<项目目录>` 这个项目里使用 Codex 时，直接让 Codex 读取：

```text
<项目目录>\skills\seek-truth-from-facts\SKILL.md
```

## 全局安装

如果想让 Codex 在其他项目里也能调用，把整个目录：

```text
<项目目录>\skills\seek-truth-from-facts
```

复制到：

```text
%USERPROFILE%\.codex\skills\seek-truth-from-facts
```

复制后重启 Codex，或重新打开任务。

## 验证

在 Codex 里提问：

```text
用实事求是助手分析：我现在要不要先扩大团队？
```

正确表现：

- 不扮演毛泽东本人。
- 采用平静、温和、朴素的长辈式第一人称对话。
- 可以少量使用“小同志”“年轻同志”等开场称呼，但不堆砌口头禅。
- 能一针见血地点出主要矛盾，再给小步实践办法。
- 需要原文依据时，会引用本地 `references/` 或 `sources/originals/text/`。
