# Maple_Skills

Maple Code 的 Skill 库。每个 Skill 是一个目录，`SKILL.md` 写明它做什么、什么时候用，同一目录下可以带参考资料和脚本。在 Maple Code 的「设置 → 扩展与自动化 → Skills → Skill 库」里可以浏览和安装，也可以把自己的 Skill 直接投稿到这里。

原创 Skill 默认以 [CC0 1.0](LICENSE) 公开；从公开项目整理的 Skill 保留各自的 MIT 或 Apache-2.0 许可证、版权及来源记录，见包内 `LICENSE.txt`、`NOTICE.md` 和 `ORIGIN.json`。提示词在姊妹仓库 [Maple_Prompts](https://github.com/FengQiuFQ/Maple_Prompts)，两个库沿用同一套基础校验和审核规则。

## 工程工作流与实用工具

2026-12-15 本轮扩充至 **82 项**：保留原有 4 项，整理导入 51 个公开 Skill 包，并补充 27 个中文实用工作流。完整条目、调用名与用途见 [Skill 目录](CATALOG.md)。

- **Superpowers 全套 15 项**：需求澄清、实施计划、逐项执行、子代理开发、并行调度、TDD、系统化调试、代码评审、交付核验、worktree、分支收尾、Skill 编写与会话复盘。
- **Ponytail 全套 7 项**：最小完整实现、变更评审、全仓审计、技术债、上游基准说明、帮助、任务到已评审 PR。
- **其他编程能力**：MCP 服务开发与连接诊断、React / React Native / Expo、ASP.NET Core、CLI、GitHub Actions 排错、API 契约测试、依赖升级、Git 冲突、数据库迁移、应用安全评审与部署。
- **文档、数据与手机任务**：PDF、表格审计、CSV / JSON / SQLite、OCR、图表、文档交付、技术翻译、知识卡片、手机录入及 Android UI 回归。

在应用内可搜索 `Superpowers`、`Ponytail` 或具体用途。安装后用 `/superpowers`、`/superpowers-tdd`、`/ponytail-review` 等精确名称直接引用；输入 `/skill` 也能在二级面板选择。套件内部需要伴随 Skill 时，先检查并安装对应条目。

每包保留实际需要的脚本、模板与参考资料。外部账户、API 密钥、浏览器或编译环境仍按条目的真实前提配置；安装 Skill 本身不代表这些服务已就绪。这里提供工程工作流指令和资源，不安装桌面插件的 hooks、band 或 board。

来源固定到具体提交，详见 [`catalog/public-skills.json`](catalog/public-skills.json) 与 [`catalog/suites.json`](catalog/suites.json)。

## 兼容性验收

GitHub Actions 在生成线上索引之前运行：

1. 现有 `library.py` 的全部格式、目录、UTF-8 与包大小规则。
2. 来源与许可证、随包资源、脚本语法，以及六个原创辅助脚本的输入输出测试；不执行第三方 Skill 脚本。
3. 固定到 Maple Code **3.0.5 正式源码**的 Android 测试：逐包经过实际的元数据解析、ZIP 安装、索引注册、正文和文本资源读取，再核对 `/名称`、`/skill:ID` 与输入框引用标记的投影效果。

检查未通过时，线上 `index.json` 保持原版本。兼容性检查验证安装与调用链路，不冒充外部部署、模型 API 或所有工作流的端到端运行结果。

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
