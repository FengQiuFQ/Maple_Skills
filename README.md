# Maple_Skills

Maple Code 的 Skill 库。每个 Skill 是一个目录，`SKILL.md` 写明它做什么、什么时候用，同一目录下可以带参考资料和脚本。在 Maple Code 的「设置 → 扩展与自动化 → Skills → Skill 库」里可以浏览和安装，也可以把自己的 Skill 直接投稿到这里。

所有 Skill 以 [CC0 1.0](LICENSE) 协议公开。提示词在姊妹仓库 [Maple_Prompts](https://github.com/FengQiuFQ/Maple_Prompts)，两个库用同一套脚本和审核规则。

## 目录

```
skills/
  official/                     维护者整理的官方 Skill
  <GitHub 登录名小写>/
    <skill 名>/
      SKILL.md
      references/ scripts/ …    可选的其他文件
index.json                      自动生成的索引，Maple Code 从这里读取列表
library.json                    库的种类与审核规则
scripts/library.py              校验、生成索引和自动审核用的脚本（与 Maple_Prompts 共用）
```

## 投稿与维护

| 方式 | 怎么做 |
| --- | --- |
| Maple Code 里投稿 | 在 Skills 页打开「Skill 库」，连接 GitHub 账号，选一个自己安装或编写的 Skill 投稿。应用会 fork 本仓库、上传整个 Skill 目录并发起合并请求，审核状态显示在「我的投稿」里。 |
| 合并请求 | 在 `skills/<你的登录名小写>/` 下新建 Skill 目录，发起合并请求。 |

- Skill 可以让模型执行命令和脚本，所以**新增和修改**都由维护者审核后合并。
- 作者**删除**自己目录下的 Skill，校验通过后自动合并。
- 校验没通过时，机器人会在合并请求里逐条列出原因，Maple Code 里也会显示。修改后在应用里重新提交，或推送到同一个分支，会重新审核。
- 维护者在 Maple Code 里连接 GitHub 账号后，可以直接在「待审核」里查看文件，通过并合并、退回修改或关闭。

格式和限制见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 索引格式

```json
{
  "schema": 1,
  "kind": "skills",
  "generated_at": "2026-12-10T08:00:00+00:00",
  "commit": "生成索引时的提交",
  "repository": "FengQiuFQ/Maple_Skills",
  "scenarios": ["general", "coding", "..."],
  "count": 3,
  "items": [
    {
      "id": "official/logcat-triage",
      "author": "official",
      "slug": "logcat-triage",
      "name": "Logcat 崩溃分析",
      "skill": "logcat-triage",
      "scenario": "coding",
      "description": "……",
      "tags": ["Android", "崩溃", "日志"],
      "language": "zh-CN",
      "path": "skills/official/logcat-triage",
      "size": 2741,
      "files": [
        { "path": "SKILL.md", "size": 1405, "sha256": "……" },
        { "path": "references/exceptions.md", "size": 1336, "sha256": "……" }
      ],
      "updated_at": "2026-12-10T08:00:00+00:00"
    }
  ]
}
```

文件从 `https://raw.githubusercontent.com/<repository>/<commit>/<path>/<文件>` 或 GitHub contents 接口按 `commit` 下载，`sha256` 按文件原始字节计算。

## 本地校验

```sh
python3 scripts/library.py check
python3 scripts/library.py build
```
