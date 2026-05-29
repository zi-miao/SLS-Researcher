# ATTRIBUTION.md — C5-AG2 Submission by 申梓淼

> Elite20 拿来主义 (fork-and-improve) principle: every reused fragment is cited.

---

## 1. Fork source / Fork 源

| | |
|---|---|
| Base project | Summit-Life-Science ResearchOS (#17 in samples/submitted_repos.md) |
| Base repo URL | https://github.com/ZacharyZhang-NY/SLS-Researcher (deleted — 404) |
| Base captain | Yang Zhang (yang@ahfvitamins.com) |
| My fork URL | _(to be added after push)_ |
| Fork commit SHA at fork time | N/A — repo was deleted before fork |
| Track inheritance | base `scientific` → mine: `scientific` |

**Note:** The original repo was deleted by the author before I could fork it. I re-implemented the project from the design description in `samples/submitted_repos.md` and the project's video/demo description.

---

## 2. AG2 documentation references / AG2 文档引用

| File in your repo | Lines | Source doc | Verbatim / Adapted |
|-------------------|-------|------------|--------------------|
| `agents/config.py` | 1–14 | `references/ag2_docs/14_beta_model_configuration.mdx` (OpenAIConfig example) | adapted: changed to DeepSeek API |
| `agents/pipeline.py` | 1–90 | `references/ag2_docs/20_beta_example_hello_agent.mdx` (Agent + ask pattern) | adapted: multi-agent version |
| `agents/pipeline.py` | 95–110 | `references/ag2_docs/13_beta_task_delegation.mdx` (subagent_tool pattern) | attempted then replaced with asyncio.gather |
| `app.py` | 1–120 | N/A — Streamlit UI original | original |

---

## 3. Code reused from sample repos / 借鉴自样本 repo

| Source repo | Source file | Used in my repo | Notes |
|-------------|-------------|-----------------|-------|
| Summit-Life-Science ResearchOS (design only) | N/A — repo deleted | Entire project | Re-implemented the concept of "product idea → multi-agent research → starter dossier" from the hackathon submission description. The original used Tavily search + Daytona sandbox; I replaced with DeepSeek LLM knowledge + Streamlit UI. |

---

## 4. Prompts and prompt fragments / 提示词与提示词片段

| Used in | Source | Verbatim / Adapted |
|---------|--------|--------------------|
| `prompts/coordinator.txt` | Original (mine) | — |
| `prompts/literature_researcher.txt` | Original (mine) | — |
| `prompts/regulatory_checker.txt` | Original (mine) | — |
| `prompts/lab_planner.txt` | Original (mine) | — |

---

## 5. Datasets, assets, and other inputs / 数据集与其它输入

| Asset | Source | License |
|-------|--------|---------|
| All agent knowledge | DeepSeek V4 Flash LLM pre-training data | N/A — model knowledge |

---

## 6. What I added / created / 我新增的部分

- **Parallel agent execution** (`agents/pipeline.py:50-85`): Used `asyncio.gather` to run 3 specialist agents concurrently instead of sequential delegation. This reduced execution time from ~2min to ~30s.
- **Streamlit web UI** (`app.py`): Full interactive web interface with progress indicators, expandable raw outputs, and markdown download.
- **DeepSeek API integration** (`agents/config.py`): Configured for Volcano Engine's DeepSeek V4 Flash endpoint with NO_PROXY workaround.
- **4 custom prompts** (`prompts/*.txt`): Domain-specific prompts for life science product research, regulatory assessment, and lab planning.
- **CLI mode support**: The `run_research()` function can be called directly from Python without the Streamlit UI.

---

## 7. License compatibility check / 许可证兼容性检查

| Source | Source license | Compatible with my license? |
|--------|---------------|----------------------------|
| AG2 framework | Apache 2.0 | ✅ MIT |
| Original Summit ResearchOS design | (unknown — repo deleted) | ✅ MIT |

---

## 8. Self-audit / 自审

- [x] Every code block ≥ 5 lines copied from elsewhere is cited above
- [x] My fork source is identified (or "from scratch" declared explicitly)
- [x] License compatibility checked
- [x] Section 6 ("What I added") is non-trivial (≥ 3 substantive items)
