# Changelog

All notable changes to uSkill are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/).
The package version is defined in `core/uskills/_version.py`.

## [Unreleased]

### Fixed
- **Gateway /healthz 免认证修复**：部署 Smoke Test 发现 bearer 中间件把
  `/healthz` 也拦了（与设计契约「存活探针公开」矛盾）。新增 PUBLIC_PATHS
  豁免；healthz 只暴露 version/mode/计数，不含技能与任务数据。补契约测试
  （非 LOCAL 模式无 token 时 healthz 必须 200 且其余端点 401）。

### Added
- **`uskills[gateway]` 依赖组**：Agent Gateway 运行所需的 fastapi/uvicorn 正式入
  `pyproject.toml`（此前 gateway 代码依赖未声明）；dev 组补 httpx/anyio（Gateway
  测试所需）。部署：`pip install -e ".[gateway]"`。
- **Agent Gateway v1（只读远程入口，Round 2 PROMPT 02）**：`gateway/` 包——
  FastAPI 工厂 + 三档运行模式（LOCAL / PRIVATE_NETWORK / REMOTE_AUTHENTICATED）
  bearer 认证 + 滑动窗口限流 + 统一错误信封；端点 /healthz、/v1/agents、
  /v1/skills、/v1/tasks（TaskRouter 路由，**不执行**，响应含
  `execution: NOT_STARTED` 诚实字段）、/v1/runs、/v1/approvals（只读视图）、
  /v1/events（AuditLogger 尾部）。新增 `gateway/mcp_client.py`：无外部依赖的
  stdio JSON-RPC MCP **客户端**（initialize 握手 / tools/list / tools/call /
  resources/read、select() 硬超时、死连接显式报错 + 一次重连重新握手、
  逐 Tool 授权白名单、调用证据参数只留摘要）。设计文档 5 份于
  `docs/gateway/`。新增 15 项测试（Gateway API/认证/限流 9 + MCP 真实
  协议对端会话 6；共 357 项全绿）。部署 PENDING（无已批准服务器环境，
  见 docs/gateway/DEPLOYMENT_PLAN.md 的诚实门禁）。
- **CLI `uskills route`（易用性 U2）**：任务自由文本 → 技能匹配的命令化入口，
  复用 `TaskRouter` 确定性计分；输出含分数与命中依据（`· tag 'code' (+3.0)`），
  `--json` 供脚本消费；无命中如实退出码 1 并提示替代命令，不返回最近猜测。
  新增 3 项 CLI 测试（共 342 项全绿）。

## [2.2.0] - 2026-12-15

### Added
- **Task Router（确定性可解释路由）**：`core/uskills/router.py`——任务文本 →
  技能匹配的纯 Python 计分路由（name/tag/分类/描述四级权重，Latin 词元 +
  CJK 双字组，无模型无网络）；每个匹配附 `reasons` 解释命中依据；无命中时
  如实返回 `fallback` 而非最近猜测。新增 7 项测试。
- **Workflow Orchestration（跨技能编排）**：`core/uskills/orchestrator.py`——
  顺序工作流计划（`WorkflowPlan/WorkflowStep`）、审批门（未授权步骤记为
  `denied` 而非静默跳过）、JSON 检查点（`WorkflowRun.save/load`）、失败即停
  且错误原样记录、`resume` 只重跑未成功步骤、步间取消。执行器注入式设计，
  完全离线可测。新增 8 项测试。
- **Agent Registry（Agent 声明注册）**：`core/uskills/agent_registry.py`——
  `AgentRecord/AgentRegistry` 严格校验（id slug、L0–L4、审计状态词表），
  默认取最弱诚实状态（DOCUMENTED/L0），支持 JSON 文件加载与确定性搜索。
  新增 4 项测试。
- **四级权限模型**：`governance/policy.py` 新增 `AccessTier`
  （read_only / write_with_approval / privileged / destructive）与
  `requires_approval()`；与既有粗粒度 `Permission` 并存（增量、不破坏兼容）。
- **MCP 工具元数据补全**：`adapters/mcp_bridge.py` 现映射 `outputSchema`
  并支持 `risk_tier` 元数据（不放宽 permission 默认最小权限）。

### Fixed
- **Release workflow 版本校验去依赖化**：`Verify tag matches package version`
  此前 `import core.uskills._version` 会触发 `core/uskills/__init__` 的 PyYAML/
  pydantic 依赖链，而 runner 仅安装 build，导致 tag 发布失败（v2.1.0 首次触发）；
  改为 ast 直接解析 `_version.py`，零依赖校验 tag 与包版本一致。

## [2.1.0] - 2026-12-11

### Added
- `scripts/check-site-html.sh`：关键页 OG 完整性与分析脚本非阻塞校验，纳入 Pages 构建
  （非阻塞）；`docs/site-baseline.md` 记录性能基线与复测方法。
- **同步质量门禁（P4）**：`scripts/vault_quality_report.py` 批量校验 私库 570 个
  SKILL.md 包的结构（`uskills validate` 目录模式不识别 SKILL.md 包，故独立实现）；
  `scripts/check-sync-quality.sh` 本地/CI 共用入口；每周同步工作流在推送前运行该门禁，
  失败不阻塞同步，而是开/更新 `sync-quality` label 的 issue（去重）。当前基线：
  570/570 有效；坏包注入测试可被抓出并列出具体问题。
- **私库技能全文检索（P3）**：`core/uskills/vault_search/`（SQLite FTS5 trigram，
  中文免分词；<3 字符自动退回 LIKE；Embedder Protocol + RRF 融合预留，默认零模型零网络）。
  CLI 新增 `uskills find <query> [--limit] [--category] [--rebuild] [--json]`；
  Workbench API 新增 `GET /api/vault-search`；前端 My Skills 页新增「Vault 全文检索」面板
  （显示匹配方式与摘要）。黄金集 29 例（标题子串，度量索引召回非语义质量）实测召回
  **96.6%（28/29）**，唯一漏检为泛词 "uSkill"，见 `evals/reports/vault-search-recall.json`。
  索引为本地缓存（.uskills/，gitignore），缺失时 CLI/API 自动构建，无需同步工作流改动。
- `scripts/readme-stats.sh` + `scripts/check-readme-stats.sh`：README 中的技能数与
  私库同步数以实测为准（skills=9、vault=570、tests 仅打印），新增 CI job
  `readme-stats` 校验一致性，防止文档数字漂移。
- `uskills workbench`：前端未构建时打印明确构建指引（不再静默只提供 API）；
  新增 `--token-file` 选项，将配对令牌以 0600 权限写入指定文件、退出时清理；
  新增 serve 层测试 `tests/test_workbench_serve.py`（令牌生命周期、构建指引、
  端口避让、令牌唯一性，5 项）。

### Changed
- **Linear 暗黑设计系统落地（spec 2026-12）**：文档站默认配色切换为 slate——
  `#08090A` 画布、`#141517` 卡片、1px 8% 白描边 + 顶边微光、零投影、
  indigo `#5E6AD2` 仅点亮焦点/活动指示（链接 tint `#8E96F8` 保证 AA）；
  hero/终端模型/统计卡同步换装，次级按钮改中性发丝描边。
  Workbench 新增 Linear 暗色主题：`tokens.css` 暗色块重铸（画布/表面/描边/
  焦点 indigo），`app.css` 暗色下主按钮实色 indigo、悬停零抬升零投影、
  顶栏签名条改 indigo 渐变；修复 `.vault-hit` 误用未定义 `--border` 变量
  导致暗色下出现浅灰描边的缺陷。亮色主题保持不变。
- **Workbench 视觉精修**：顶栏加品牌渐变签名条（blue→teal）；主按钮改渐变 + 悬停抬升；
  指标卡悬停抬升 + teal 描边；与文档站 chrome 语言统一（含 reduced-motion 回退）。
- **文档站视觉 overhaul（UI/UX 美化）**：头部/标签栏改为品牌深蓝渐变 chrome，
  活动标签加 teal 下划线指示器（形状+颜色双重指示）；搜索框半透明白底提升对比；
  版本/仓库元信息两模式均 ≥4.5:1；logo/favicon 换为品牌渐变 squircle + 橙色活跃点；
  主按钮蓝→teal 渐变 + 悬停抬升；统计数字渐变字、卡片悬停抬升；统计栅格 auto-fit；
  OG 分享卡重绘（品牌标记 + 渐变条，CJK 粗体修复）；新增 `color-scheme` meta、
  品牌色 selection、forced-colors 与 reduced-motion 回退。修复 slate 下
  `--md-primary-bg-color` 泄漏导致头部控件发黑的问题。
- 定位收口为「个人 Skill 工作台」：README 与文档站首页改写为工作台叙事，
  平台/市场类措辞明确标注 Roadmap 状态（不删除既有工程深度内容）。
- MkDocs 一级导航从 9 项收敛为 6 项（首页/入门/工作台/技能库/概念与治理/工程日志），
  内部过程文档（PRD、验收标准、审计报告、历史 Roadmap、深度阅读）移入「工程日志」分组。
- **站点首屏与分享卡片（P5）**：分析脚本从阻塞 `<script>` 改为 `async + fetchpriority="low"`；
  全站补齐 Open Graph / Twitter 卡片（1200×630，`scripts/make-og-image.py` 生成并提交）。

### Fixed
- **Workbench 配对令牌交接断链（UI 审计发现）**：静态壳（HTML/JS/资源）不再要求
  Bearer 令牌——浏览器首次导航无法携带 Authorization 头，此前打开 `uskills workbench`
  打印的 `?token=` 链接只会得到 401 JSON；现在壳可匿名加载，仅 `/api` 校验令牌。
  前端从 `?token=` 读取令牌、存入 sessionStorage 并用 replaceState 从地址栏剥离。
  新增 guard 静态壳/API 门控测试与客户端令牌回退测试。

## [2.0.0] - 2026-11-13

> 勘误（2026-12-11）：本条目日期 2026-11-13 为变更定稿日；GitHub Release `v2.0.0`
> 的实际发布时间为 2026-11-26（UTC）。对外引用发布日以 tag/Release 为准。

> Agent Skill Engineering Platform — 六个 Sprint（审计 → 标准 → Builder →
> Runtime → Evaluation → 治理分发 → 发布工程）全部完成。向后兼容是契约：
> 全部 1.x 技能文件无需修改即可加载/校验/执行。`git tag` 与推送由维护者
> 手动触发（本仓库不自动发布）。

### Added
- **Sprint 6 release engineering**: `uskills list` (registry listing with
  health exit codes), `uskills test` (suite-as-tests), `uskills audit`
  (redacted JSONL viewer), `run --audit <path>` (audit trail from the
  CLI), `eval/test --mock-response` (deterministic offline regression
  runs); CI adds `ruff format --check`, `--cov-fail-under=80` (measured
  91%; CLI module 84% vs 70% gate) and an eval regression gate against
  committed mock baselines (`evals/reports/`); migration guide
  (`docs/migration.md`) and a re-grouped docs nav (入门/概念/指南/参考);
  full CLI reference (`docs/cli.md`); Python 3.11–3.13 test matrix
  (3.10 EOL).
- **Sprint 5 governance & distribution**: capability-derived risk levels
  L0–L4 (`governance/risk.py`, `uskills risk`; unregistered tool
  declarations do NOT elevate — the runtime cannot invoke them); static
  script scan on import (`builder/scan.py`: process exec, dynamic code,
  file write/delete, network, env-secrets → import report notes +
  `manifest.security.risk_level` + `untrusted_source=true`; scripts are
  never executed); audit-log redaction (sensitive-key masking, bulk
  values stored as sha256 digests); `SkillRegistry` with five search
  modes + `health()` and `uskills search`; `package_skill` + `uskills
  package` (zip with embedded per-file-sha256 `package.json`, offline
  verifiable); MCP bridge (`adapters/mcp_bridge.py`) registering MCP
  tool declarations into the governed ToolRegistry with `network`
  permission and non-idempotent defaults; Manifest gains
  `security.risk_level`.
- **Sprint 4 evaluation**: honest metrics (output validity, consistency —
  `null` for single repeats, latency mean/p95, token usage, cost via a
  pricing table — `null` for unknown models, tool success rate, security
  probe rate); multi-model benchmark matrix (`eval --models a,b,c` +
  `run_eval_matrix`/`matrix_summary`); version comparison (`--compare`)
  and the release regression gate (`--gate --max-drop-pp`, non-zero exit
  on unexplained regressions, CI-blockable); LLM-as-a-Judge with a fixed
  rubric and recorded judge model, stored separately and never flipping
  deterministic pass/fail (`--judge`); three versioned eval datasets under
  `evals/datasets/` for shipped skills (incl. injection probes).
- **Sprint 3 runtime controls**: JSON-Schema input constraints (`enum`,
  `minimum`/`maximum`, `min_length`/`max_length`, `pattern`, `nullable`,
  array `items_type`, full `schema` override) enforced before any model
  call; full output JSON Schema validation with a bounded repair loop
  (`control.repair`, default 2, 0 disables — never unbounded retries);
  cooperative `CancelToken` (+ `CANCELLED` state); exponential backoff
  (`control.backoff_base`, capped at 30s); `idempotent=False` tools are
  never auto-retried; composite DAG scheduling via `execute.depends_on`
  with Kahn levels, level-parallelism (`control.max_workers`), and
  cycle/unknown-dependency rejection.
- Providers: `anthropic` (Messages API, lazy import), `openai-compatible`
  (env-configurable `USKILLS_OPENAI_BASE_URL`), `local` (Ollama/llama.cpp/
  vLLM via the OpenAI wire protocol); conservative capability declarations
  with the engine's schema re-validation as the real gate.
- **Sprint 0 audits** (`docs/audit/`, `docs/ROADMAP_2.0.md`): evidence-linked
  project/architecture/security/test-coverage/ecosystem gap analysis; no code
  changes.
- **Standards compatibility** (`standards_compat.py`): `detect_format()`
  (skill-v1 / manifest-v2 / agent-skill), `MigrationReport` (lossy fields are
  never silently dropped), idempotent `migrate_skill` / `migrate_directory`
  with dry-run; deprecated-field warnings. `uskills migrate` command;
  `uskills schema --target skill|manifest|both`; `standards/manifest/v1,v2`
  and `standards/compatibility` documentation.
- **Skill Builder** (`core/uskills/builder/`, `uskills build`): unified
  importer (Markdown/text/prompt/legacy YAML/SKILL.md dir), deterministic
  task IR with step-kind classification (atomic/decision/approval/loop,
  evidence-bearing), evidence-backed quality score (0–100, review_required
  below 70, secret literals zero out safety), Draft-only output pipeline
  (`drafts/`, `evals-draft/` suites, `build-report.json`) with
  `requires_approval` propagation — generated skills can never auto-publish.

### Changed
- Manifest `apiVersion`/`kind` are `Literal`-constrained (JSON Schema
  `const`); canonical version string unified to `uskills/v2`.
- `import_source` raises `FileNotFoundError` for missing path-like inputs
  while still accepting free-form inline prompt text.

### Fixed
- Generated skill index (indexer) now emits anchors compatible with the
  site slugify; navigation links for CJK SOP names resolve (previously
  mkdocs reported "no such anchor").
- Docs site configures `toc.slugify = slugify_unicode` so generated
  skill-catalog anchors preserve CJK headings (matches `indexer._anchor`).
- GitHub Pages landing page (2.0): full marketing/landing site built on a
  dedicated `us-*` design system (`landing.css`) — dark hero with run-preview
  terminal, stats band, pain/solution cards, capability bento, lifecycle
  gate stepper, annotated skill example, six-step quickstart with real
  commands, positioning table, quality-evidence band, version timeline,
  FAQ, CTA; custom `home` template; responsive down to 390px; light and
  dark palettes verified by screenshots.
- Docs theme dark mode: the custom slate palette overrides in `extra.css`
  were nested inside `:root`, which CSS nests as a descendant selector that
  never matches `<html>`/`<body>`, so the site silently stayed light when
  the palette toggle switched schemes. Overrides moved to top-level
  attribute selectors matching both.

## [1.2.0] - 2026-11-13

### Added
- **Governed Runtime 2.0** (`core/uskills/runtime/`): Provider abstraction
  (Mock / OpenAI Chat Completions / OpenAI Responses API), real enforcement
  of `control.timeout` and `control.retry`, composite skills that truly
  schedule sub-skills, JSON output validation, permission-gated tool
  registry, human approval gates with resume/reject, run records checkpointed
  to disk with per-step status/timings/usage and event trails.
- **Agent Skills open-standard compatibility** (`agentskills.py`): validate,
  inspect, import and export standard `skill-name/SKILL.md` packages
  (name/description limits, directory match, progressive-disclosure checks,
  reference existence) without touching official frontmatter.
- **uSkill Manifest V2** (`manifest.py`, `uskill.yaml`): typed I/O JSON
  Schema, execution modes (instruction/llm/tool/script/workflow), tool
  permissions, security and provenance with content hashes; converter from
  legacy skills.
- **Evaluation harness** (`evaluation.py`, `uskills eval`): versioned suites,
  deterministic graders, No-Skill baseline vs Skill-assisted comparison,
  markdown/JSON reports.
- **Governance** (`governance/`): least-privilege permission policy,
  append-only audit log, Draft→Published lifecycle gates.
- CLI: `init`, `run`, `eval`, `inspect`, `import-skill`, `export-skill`,
  `doctor`; `uskill` alias for the `uskills` command.
- Four project development skills under `.agents/skills/` and `AGENTS.md`.
- Two-layer demo skill `skills/agent-skills/code-review/`.
- `LICENSE`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `CHANGELOG.md`.

### Changed
- Template-variable validation is now part of `validate_skill_file` /
  `validate_skill_data` (semantic errors fail validation; ambiguous cases
  report warnings).
- SOP conversion preserves non-step content (headings, constraints, nested
  details, tables) in `source.context` and the prompt template; new
  `parse_sop()` structured parser.
- `SkillParam.type` is a strict enum; optional `schema`/`items_type` for
  nested JSON Schema in adapters.
- `source` (SOP traceability) is now optional for standalone skills.
- JSON Schema export declares the 2020-12 dialect Pydantic actually emits.
- Package version single-sourced from `_version.py`; `requires-python`
  raised to >=3.11 (3.10 reached EOL); openai moved to optional `[llm]` extra.
- CI: Python matrix (3.11–3.13), lint/type/test/coverage/schema/skills
  validation, package build + install test.
- Documentation and links unified on the `uSkill` name.

### Deprecated / notes
- `SkillExecutor` is now a compatibility facade over `SkillRuntime`;
  prefer `SkillRuntime` directly. Existing API and result envelope preserved.

## [1.1.0] - historical
- First tagged line with AIConverter prototype, single-shot executor,
  Pydantic V2 schema export, MkDocs site (see git history).

## [0.1.0-preview.1] / [0.0.1]
- Initial prototypes.
