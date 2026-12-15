# Skill 目录

2026-12-15 扩充快照：82 项。安装与资源按 `index.json` 的固定提交和逐文件 SHA-256 获取；这个文档是检索说明，不代替线上索引。

在应用的 Skill 库搜索名称或套件标签，安装后输入表中的 `/名称` 即可引用；也可以通过 `/skill` 二级面板选择。

编程工作流按任务读取相关子 Skill。Superpowers / Ponytail 的完整条目和来源提交见 [`catalog/suites.json`](catalog/suites.json)；外部依赖写在各包的 `compatibility` 与运行说明中。

## 编程开发（51 项）

| Skill | 直接引用 | 用途 |
| --- | --- | --- |
| [Superpowers · 工作流入口](skills/official/superpowers/SKILL.md) | `/superpowers` | Superpowers：按任务选择 Superpowers 的需求澄清、计划、实现、调试和评审流程；用户指定使用这套工程工作流时引用。 |
| [Superpowers · 需求澄清与方案设计](skills/official/superpowers-brainstorming/SKILL.md) | `/superpowers-brainstorming` | Superpowers：在实现前澄清目标、约束与取舍，形成可评审设计；适用于用户要求用 Superpowers 讨论新功能或方案。 |
| [Superpowers · 系统化调试](skills/official/superpowers-debugging/SKILL.md) | `/superpowers-debugging` | Superpowers：先收集证据和追踪数据流，再验证根因并实施最小修复，适用于测试失败和运行异常。 |
| [Superpowers · 逐项执行计划](skills/official/superpowers-executing-plans/SKILL.md) | `/superpowers-executing-plans` | Superpowers：在当前会话逐项执行既定计划，维护进度与证据，并在完成后做整分支核验。 |
| [Superpowers · 开发分支收尾](skills/official/superpowers-finish-branch/SKILL.md) | `/superpowers-finish-branch` | Superpowers：在测试与验收通过后整理分支，依据用户选择处理合并、PR 或保留工作区。 |
| [Superpowers · 独立任务并行调度](skills/official/superpowers-parallel-agents/SKILL.md) | `/superpowers-parallel-agents` | Superpowers：将互不依赖的问题拆给独立子代理，明确写入边界、上下文和验收，最后整合结果。 |
| [Superpowers · 处理评审反馈](skills/official/superpowers-receive-review/SKILL.md) | `/superpowers-receive-review` | Superpowers：逐项核实评审建议，区分有效问题、误报和设计决策，以代码证据决定修改。 |
| [Superpowers · 发起代码评审](skills/official/superpowers-request-review/SKILL.md) | `/superpowers-request-review` | Superpowers：使用随包评审模板检查需求符合性和代码质量，将评审范围绑定到真实提交差异。 |
| [Superpowers · 工作流会话复盘](skills/official/superpowers-session-diagnostics/SKILL.md) | `/superpowers-session-diagnostics` | Superpowers：在用户要求时分析指定会话导出与工程过程，定位重复工作、计划偏离、证据缺口和时间开销。 |
| [Superpowers · 子代理驱动开发](skills/official/superpowers-subagent-development/SKILL.md) | `/superpowers-subagent-development` | Superpowers：按已确认计划分派独立实现与评审任务，管理工作区、进度和验收；需要当前运行环境提供子代理工具。 |
| [Superpowers · 测试驱动开发](skills/official/superpowers-tdd/SKILL.md) | `/superpowers-tdd` | Superpowers：以失败测试、最小实现和重构循环驱动功能与修复，保留随包测试设计指南。 |
| [Superpowers · 交付前证据核验](skills/official/superpowers-verification/SKILL.md) | `/superpowers-verification` | Superpowers：在声称完成、修复或通过之前执行对应检查，依据真实结果报告，而非根据先前状态推断。 |
| [Superpowers · 隔离工作区](skills/official/superpowers-worktrees/SKILL.md) | `/superpowers-worktrees` | Superpowers：识别现有隔离状态，按项目约定建立或复用 Git worktree，并核对基线与工作区位置。 |
| [Superpowers · 实施计划](skills/official/superpowers-writing-plans/SKILL.md) | `/superpowers-writing-plans` | Superpowers：把已确认的设计拆成带文件位置、具体步骤、测试和验收标准的可执行计划。 |
| [Superpowers · 编写与验证 Skill](skills/official/superpowers-writing-skills/SKILL.md) | `/superpowers-writing-skills` | Superpowers：以行为场景、基线与复测改进 Skill 的触发描述、步骤和参考资料，而不是仅检查文档格式。 |
| [Ponytail · 最小完整实现](skills/official/ponytail/SKILL.md) | `/ponytail` | Ponytail：用 Ponytail 的复用与精简原则完成编程任务，支持 lite、full、ultra；保留必要验证和错误处理。 |
| [Ponytail · 全仓质量审计](skills/official/ponytail-audit/SKILL.md) | `/ponytail-audit` | Ponytail：只读梳理整个仓库的入口、数据流和负载，给出带位置、影响与修复建议的分级审计。 |
| [Ponytail · 技术债台账](skills/official/ponytail-debt/SKILL.md) | `/ponytail-debt` | Ponytail：提取 shortcut 与历史 ponytail 注释，汇总有证据的技术债、适用上限和升级条件。 |
| [Ponytail · 上游基准说明](skills/official/ponytail-gain/SKILL.md) | `/ponytail-gain` | Ponytail：展示随包固定版本的 Ponytail 上游基准及其测量范围，不把它当作当前项目的实测收益。 |
| [Ponytail · 套件使用说明](skills/official/ponytail-help/SKILL.md) | `/ponytail-help` | Ponytail：查看 Maple Code 中 Ponytail 的等级、七个子 Skill 与直接引用方式，不安装桌面插件界面。 |
| [Ponytail · 变更代码评审](skills/official/ponytail-review/SKILL.md) | `/ponytail-review` | Ponytail：评审真实差异及受影响调用方，按正确性、边界、测试、性能和精简机会排序问题。 |
| [Ponytail · 任务到已评审 PR](skills/official/ponytail-task-to-pr/SKILL.md) | `/ponytail-task-to-pr` | Ponytail：仅在用户明确点名此流程时，从任务、隔离分支、代码和测试推进到 GitHub PR 与有界评审循环，保留用户合并决定。 |
| [提交信息助手](skills/ldy1417/commit-message/SKILL.md) | `/commit-message` | 根据代码改动（git diff、改动说明或文件列表）写 Git 提交信息。用户要求写提交信息、整理 commit、或准备提交代码时使用。 |
| [API 契约与边界测试](skills/official/api-contract-testing/SKILL.md) | `/api-contract-testing` | 依据 OpenAPI 或实际接口契约生成正常、错误和边界测试，核对状态码、字段、分页与幂等行为。 |
| [ASP.NET Core 开发](skills/official/aspnet-core/SKILL.md) | `/aspnet-core` | 开发和评审 ASP.NET Core 应用，按随包参考资料处理 API、认证、依赖注入、测试和部署。 |
| [命令行工具开发](skills/official/cli-creator/SKILL.md) | `/cli-creator` | 把 API、SDK 或脚本做成可组合的命令行工具，设计稳定 JSON、鉴权、分页、错误码和可测试的读写命令。 |
| [提交信息助手](skills/official/commit-message/SKILL.md) | `/commit-message` | 根据代码改动（git diff、改动说明或文件列表）写 Git 提交信息。用户要求写提交信息、整理 commit、或准备提交代码时使用。 |
| [依赖升级与兼容性核对](skills/official/dependency-upgrade/SKILL.md) | `/dependency-upgrade` | 根据项目清单、锁文件和官方迁移说明做范围明确的依赖升级，核对 API、运行时与构建变化。 |
| [前端视觉设计](skills/official/frontend-design/SKILL.md) | `/frontend-design` | 设计和实现有明确视觉方向的网页与组件；适用于新界面、视觉重做及响应式布局，不替换项目既有组件约束。 |
| [GitHub 评审意见处理](skills/official/gh-address-comments/SKILL.md) | `/gh-address-comments` | 定位当前 GitHub PR 的评审意见，逐条关联代码、落实修复并记录回复依据。 |
| [GitHub Actions 故障定位](skills/official/gh-fix-ci/SKILL.md) | `/gh-fix-ci` | 读取 PR 检查、GitHub Actions 日志和失败作业，提取可复现原因后修复并重新验证。 |
| [Git 合并冲突处理](skills/official/git-conflict-resolution/SKILL.md) | `/git-conflict-resolution` | 根据当前 merge 或 rebase 状态理解冲突两侧意图，做最小合并并核对测试与最终差异。 |
| [结构化日志关联分析](skills/official/log-analysis/SKILL.md) | `/log-analysis` | 关联结构化日志、请求 ID、时间线与部署版本，定位故障最早异常点并给出最小验证步骤。 |
| [Logcat 崩溃分析](skills/official/logcat-triage/SKILL.md) | `/logcat-triage` | 分析 Android 崩溃日志、ANR 和 logcat 输出，定位最可能的原因并给出修复步骤。用户贴出崩溃堆栈、日志片段或描述应用闪退、卡死时使用。 |
| [MCP 服务开发](skills/official/mcp-builder/SKILL.md) | `/mcp-builder` | 构建和测试 MCP 服务，设计工具参数、错误处理与分页，支持 Python 或 TypeScript 的 stdio 与 HTTP 服务。 |
| [MCP 连接与工具调用诊断](skills/official/mcp-connection-diagnostics/SKILL.md) | `/mcp-connection-diagnostics` | 按初始化、工具发现和单次调用链路诊断 MCP stdio、Streamable HTTP 与旧 SSE 的连接及显示问题。 |
| [Netlify 项目部署](skills/official/netlify-deploy/SKILL.md) | `/netlify-deploy` | 检查构建配置并通过 Netlify CLI 部署网站，区分预览与正式发布，返回真实部署地址和日志。 |
| [OpenAI API 文档检索](skills/official/openai-docs/SKILL.md) | `/openai-docs` | 依据官方文档回答 OpenAI API、模型与开发工具问题；优先使用文档 MCP，缺少时检索官方站点。 |
| [浏览器命令行自动化](skills/official/playwright/SKILL.md) | `/playwright` | 使用随包 Playwright CLI 完成页面导航、表单、截图与交互复现，适用于有浏览器运行环境的终端或 MCP。 |
| [Render 应用部署](skills/official/render-deploy/SKILL.md) | `/render-deploy` | 分析仓库运行方式、编写 Render Blueprint 或使用已配置 MCP 部署服务，并核对构建与运行结果。 |
| [应用安全代码评审](skills/official/security-best-practices/SKILL.md) | `/security-best-practices` | 按用户指定范围评审 Python、JavaScript、TypeScript 或 Go 应用的安全实现，给出文件位置、影响与可验证修复。 |
| [代码所有权与维护集中度](skills/official/security-ownership-map/SKILL.md) | `/security-ownership-map` | 根据 Git 历史计算敏感代码维护者、共同变更和维护集中度，输出可查询的 CSV、JSON 与图数据。 |
| [仓库威胁建模](skills/official/security-threat-model/SKILL.md) | `/security-threat-model` | 基于仓库证据梳理资产、信任边界、入口与滥用路径，按可复现影响排序缓解措施。 |
| [Sentry 错误事件分析](skills/official/sentry/SKILL.md) | `/sentry` | 通过随包只读 API 脚本查看 Sentry Issue、事件和近期错误，关联堆栈与版本，输出真实诊断依据。 |
| [数据库迁移评审](skills/official/sql-migration-review/SKILL.md) | `/sql-migration-review` | 检查数据库迁移的锁、约束、默认值、数据回填与回滚条件，在一致副本上验证前后兼容。 |
| [React 组件组合模式](skills/official/vercel-composition-patterns/SKILL.md) | `/vercel-composition-patterns` | 重构布尔参数膨胀和复杂组件 API，使用组合组件、状态提升与 Context 接口设计可维护组件。 |
| [Vercel 项目部署](skills/official/vercel-deploy/SKILL.md) | `/vercel-deploy` | 使用随包部署脚本或 Vercel CLI 发布网站，默认建立预览部署，并以真实地址与构建日志验证结果。 |
| [React Native 与 Expo 优化](skills/official/vercel-react-native-skills/SKILL.md) | `/vercel-react-native-skills` | 参考随包规则优化 React Native 或 Expo 应用的列表、动画、渲染和原生交互。 |
| [React 页面与共享元素转场](skills/official/vercel-react-view-transitions/SKILL.md) | `/vercel-react-view-transitions` | 为 React 页面切换、共享元素与列表重排设计原生 View Transition，并核对版本支持和降级行为。 |
| [Web 可用性与无障碍检查](skills/official/web-design-guidelines/SKILL.md) | `/web-design-guidelines` | 按随包固定版本规则审查网页的键盘操作、焦点、表单、排版和加载反馈，输出文件与行号。 |
| [Web 应用自动化测试](skills/official/webapp-testing/SKILL.md) | `/webapp-testing` | 使用 Playwright 验证本地 Web 页面交互，启动测试服务、定位元素、截图并保存复现证据。 |

## 文档、数据与办公（16 项）

| Skill | 直接引用 | 用途 |
| --- | --- | --- |
| [数据图表与结论报告](skills/official/chart-report/SKILL.md) | `/chart-report` | 从表格或查询结果选择合适图表，核对单位、基线和统计口径，输出带证据与限制的数据报告。 |
| [CSV 数据质量与清洗](skills/official/csv-cleaning/SKILL.md) | `/csv-cleaning` | 检查 CSV 的编码、列结构、空值、重复列和异常行，再按明确规则生成可追溯的清洗副本。 |
| [Word 文档结构与交付检查](skills/official/docx-review/SKILL.md) | `/docx-review` | 检查现有 Word 文档的标题结构、目录、表格、批注和修订痕迹，输出具体修改清单并验证交付副本。 |
| [文件分类与重名检查](skills/official/file-organizer/SKILL.md) | `/file-organizer` | 先生成按扩展名归类的只读文件计划，检查目标冲突和作用范围，再按用户要求执行并验证文件整理。 |
| [JSON 与 JSONL 转换核验](skills/official/json-transform/SKILL.md) | `/json-transform` | 验证 JSON 或 JSONL 的结构，明确字段映射后做筛选、展开、合并与格式转换，并核对记录数量。 |
| [Markdown 文档导出](skills/official/markdown-to-document/SKILL.md) | `/markdown-to-document` | 将 Markdown 转成 Word、PDF 或 HTML，处理标题、代码、表格、图片与中文字体，保留可复现的导出参数。 |
| [会议纪要与行动项](skills/official/meeting-minutes/SKILL.md) | `/meeting-minutes` | 从转写或会议记录提炼议题、决定、待办和未决问题，保留负责人、期限及时间戳证据。 |
| [图片文字与表格提取](skills/official/ocr-extract/SKILL.md) | `/ocr-extract` | 从截图、照片或扫描件提取文字与表格，处理方向、语言、识别疑点和字段校验，保留位置依据。 |
| [PDF 处理工具箱](skills/official/pdf-toolkit/SKILL.md) | `/pdf-toolkit` | 拆分、合并、提取和填写 PDF，按任务选择随包脚本；作为内置 PDF Skill 的可选进阶工具包。 |
| [需求拆解与验收标准](skills/official/requirements-to-tasks/SKILL.md) | `/requirements-to-tasks` | 把明确的产品或工程需求拆成有依赖、范围和验收条件的任务，识别影响实现的关键缺口。 |
| [演示文稿叙事与页级大纲](skills/official/slide-outline/SKILL.md) | `/slide-outline` | 把材料转成有证据的演示逻辑，规划每页目标、图表、讲稿和时间，适用于制作幻灯片之前的内容设计。 |
| [文本转语音](skills/official/speech/SKILL.md) | `/speech` | 将文本生成语音或批量配音，使用随包脚本控制音色、分段、格式与输出位置。 |
| [表格公式与外链审计](skills/official/spreadsheet-audit/SKILL.md) | `/spreadsheet-audit` | 检查 XLSX 的公式缓存、错误单元格、隐藏工作表和外部链接，形成可复查的问题清单。 |
| [SQLite 只读分析](skills/official/sqlite-analysis/SKILL.md) | `/sqlite-analysis` | 只读检查 SQLite 表结构、索引与视图，再用有界查询回答数据问题，适用于本地数据库分析而非迁移执行。 |
| [音频转写与说话人整理](skills/official/transcribe/SKILL.md) | `/transcribe` | 使用随包脚本转写音频，按任务选择时间戳、说话人分离或纯文本，并记录语言与实际识别结果。 |
| [周报与下周计划](skills/official/weekly-planning/SKILL.md) | `/weekly-planning` | 把工作记录整理成基于结果的周报，并按依赖、截止时间和实际可用时间形成下周计划。 |

## 手机任务与 UI 验收（3 项）

| Skill | 直接引用 | 用途 |
| --- | --- | --- |
| [Android 界面回归验收](skills/official/android-ui-regression/SKILL.md) | `/android-ui-regression` | 在真实设备或模拟器按验收条件检查 Android 界面、键盘、焦点、旋转与状态反馈，并保存复现证据。 |
| [手机表单与批量录入](skills/official/phone-data-entry/SKILL.md) | `/phone-data-entry` | 把用户提供的数据准确录入手机表单，处理字段映射、重复记录、键盘与提交后的结果核对。 |
| [手机多步骤任务编排](skills/official/phone-workflow/SKILL.md) | `/phone-workflow` | 使用当前可用的手机工具或 GUI 完成多步骤操作，逐步观察真实状态并避免重复执行。 |

## 写作与团队沟通（3 项）

| Skill | 直接引用 | 用途 |
| --- | --- | --- |
| [团队沟通与项目通报](skills/official/internal-comms/SKILL.md) | `/internal-comms` | 根据真实项目材料起草进度通报、内部公告与 FAQ，按沟通类型选用随包模板。 |
| [版本更新说明](skills/official/release-notes/SKILL.md) | `/release-notes` | 把提交记录、合并请求列表或改动说明整理成面向用户的版本更新说明。用户要求写更新日志、发版说明、changelog 时使用。 |
| [技术文档语言与风格检查](skills/official/writing-guidelines/SKILL.md) | `/writing-guidelines` | 按随包写作规则审查文档的清晰度、语气、术语和步骤，结合目标项目风格给出可执行修改。 |

## 翻译与本地化（2 项）

| Skill | 直接引用 | 用途 |
| --- | --- | --- |
| [应用多语言资源核验](skills/official/localization-review/SKILL.md) | `/localization-review` | 检查应用多语言资源的缺失键、格式参数、复数、转义和术语一致性，定位到具体资源文件。 |
| [技术文档精准翻译](skills/official/technical-translation/SKILL.md) | `/technical-translation` | 翻译技术文档、说明和开发者内容，统一术语并保留代码、占位符、链接和结构。 |

## 学习与证据核查（4 项）

| Skill | 直接引用 | 用途 |
| --- | --- | --- |
| [沿运行链路讲解代码](skills/official/explain-code/SKILL.md) | `/explain-code` | 从入口、调用、状态变化和输出解释指定代码，用最小输入串起执行链路，适用于阅读陌生项目或学习模块。 |
| [Jupyter 实验与教程](skills/official/jupyter-notebook/SKILL.md) | `/jupyter-notebook` | 用随包模板生成或整理可从头执行的 Jupyter Notebook，支持实验分析和教学演示两类结构。 |
| [引用与事实逐项核对](skills/official/source-fact-check/SKILL.md) | `/source-fact-check` | 将文章或报告里的可验证主张拆成证据表，检查原始来源、日期、适用范围与引用准确性。 |
| [知识卡片与复习材料](skills/official/spaced-repetition/SKILL.md) | `/spaced-repetition` | 把课程或笔记拆成可核对的问答卡片，避免模糊问题和一张卡塞多个知识点，并导出 UTF-8 TSV。 |

## 设计与创意（3 项）

| Skill | 直接引用 | 用途 |
| --- | --- | --- |
| [生成式艺术](skills/official/algorithmic-art/SKILL.md) | `/algorithmic-art` | 创建可复现的 p5.js 生成式艺术、粒子与流场；需要随机种子、交互参数或算法视觉作品时使用。 |
| [聊天动图制作](skills/official/slack-gif-creator/SKILL.md) | `/slack-gif-creator` | 制作适合聊天发送的 GIF，检查尺寸、帧率、文件大小和循环效果，提供压缩与绘制辅助脚本。 |
| [文档与网页主题配色](skills/official/theme-factory/SKILL.md) | `/theme-factory` | 为文档、幻灯片和网页选择成套颜色与字体；读取随包主题样例并将设计令牌应用到现有内容。 |
