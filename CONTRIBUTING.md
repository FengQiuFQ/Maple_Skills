# 投稿指南

## 目录

```
skills/<你的 GitHub 登录名小写>/<skill 名>/
  SKILL.md            必需
  references/…        可选：模型按需读取的参考资料
  scripts/…           可选：Skill 里引用的脚本
```

- `skill 名` 就是目录名，只用小写字母、数字和单个连字符，例如 `weekly-report`，不超过 64 个字符。
- 只能新增或修改自己目录下的 Skill；`official` 目录和仓库里的其他文件由维护者管理。

## SKILL.md

```markdown
---
name: weekly-report
description: 把一周的工作记录整理成周报。用户要求写周报、总结本周工作时使用。
metadata:
  title: 周报助手
  scenario: productivity
  tags: 周报, 办公
---

# 周报助手

具体的做法和步骤……
```

| 字段 | 必填 | 要求 |
| --- | --- | --- |
| `name` | 是 | 和目录名一致 |
| `description` | 是 | 做什么、什么时候用，模型靠它判断是否启用这个 Skill，不超过 1024 个字 |
| `metadata.title` | 否 | 在 Maple Code 里显示的名称，不超过 40 个字，不写时显示 `name` |
| `metadata.scenario` | 是 | 场景：`general` 通用、`coding` 编程开发、`writing` 写作、`translation` 翻译、`study` 学习、`phone` 手机操控、`productivity` 办公效率、`roleplay` 角色扮演、`other` 其他 |
| `metadata.tags` | 否 | 用逗号分隔，最多 5 个，每个不超过 16 个字 |
| `metadata.language` | 否 | 默认 `zh-CN` |

头信息之后是 Skill 正文，不能为空。

## 限制

- 最多 50 个文件，单个文件不超过 512 KB，整个 Skill 不超过 2 MB，`SKILL.md` 不超过 64 KB。
- 文件名只用字母、数字、点、下划线和连字符，不以点开头，目录不超过 6 层。
- 只能是普通文件，不能有符号链接或子模块。
- `SKILL.md` 使用 UTF-8 编码。

## 审核

- **validate** 检查格式和目录归属。
- **review** 给出处理结果并回复：新增或修改打上 `needs-review` 等维护者审核；删除自己的 Skill 打上 `owner-update` 自动合并；不合规打上 `needs-changes` 并列出原因。

维护者会看：说明与内容是否一致、脚本做的事是否和说明相符、有没有和已有 Skill 重复。

## 许可

原创投稿默认按 [CC0 1.0](LICENSE) 公开，投稿者应有权作出该许可。

第三方 Skill 整理由维护者审核：保留其原始许可和版权声明，在包内附许可证、来源仓库、固定提交、原始文件哈希和改动说明；参考现有 `ORIGIN.json`。第三方内容按原许可分发，不纳入本仓库的 CC0 声明。外部依赖和宿主专属能力应写明真实要求，插件专属命令需适配到 Maple Code 已有工具。
