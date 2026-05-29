# AI_LOG.md — C5-AG2 Submission by 申梓淼

> 本文件记录从 fork 到提交的全部 AI 协作过程。Elite20 AI-First 原则要求：
> 每一步都有 AI 参与，每一处手动步骤都有反向举证。

---

## Project metadata / 项目信息

| | |
|---|---|
| Repo URL | _(to be added after push)_ |
| Track | `scientific` |
| Base repo (fork source) | Summit-Life-Science ResearchOS (ZacharyZhang-NY) — repo deleted, re-implemented from design |
| AG2 version used | `ag2 ==0.13.2` |
| Beta vs legacy | **Beta** |
| Models used | `deepseek-v4-flash-260425` (Volcano Engine) |
| Sandbox / runtime | Local (macOS) |

---

## AI tools used / 使用的 AI 工具

| Tool | What for | Approx. tokens / sessions |
|------|----------|---------------------------|
| Hermes Agent (当前) | Full pipeline: architecture, codegen, testing, docs | 1 session |

---

## Iteration log / 迭代日志

### Iteration 1 — 2026-05-28 23:15 — "Read challenge spec & sample repo info"

- **AI used:** Hermes Agent
- **Prompt summary:** Read the C5-AG2 challenge pack (CHALLENGE.md, README.md, templates) and sample #17 (Summit-Life-Science ResearchOS) details.
- **AI output (excerpt):** Summary of challenge requirements: clone repo → run → rewrite one agent in Beta → add second agent → .env → docs → video.
- **Verification:** Read the files, confirmed understanding of scoring rubric.
- **Adopted?** ✅
- **What I changed manually and why:** N/A

### Iteration 2 — 2026-05-28 23:20 — "Clone source repo"

- **AI used:** Hermes Agent
- **Prompt summary:** Try to git clone the SLS-Researcher repo from GitHub.
- **AI output:** 404 — repo has been deleted. Also Streamlit demo and YouTube video are inaccessible.
- **Verification:** Confirmed via browser and GitHub API.
- **Adopted?** ✅
- **What I changed manually and why:** Decided to re-implement from scratch based on the design description in samples/submitted_repos.md.

### Iteration 3 — 2026-05-28 23:30 — "Set up Python environment & install dependencies"

- **AI used:** Hermes Agent
- **Prompt summary:** Create venv with Python 3.11, install ag2[openai] and streamlit.
- **AI output:** Successfully created venv, installed ag2 0.13.2 + streamlit + python-dotenv.
- **Verification:** `pip list | grep ag2` confirmed installation. Python 3.11.15 confirmed.
- **Adopted?** ✅
- **What I changed manually and why:** Had to switch from Python 3.9 to 3.11 because AG2 Beta requires Python 3.10+.

### Iteration 4 — 2026-05-28 23:35 — "Test DeepSeek API connectivity"

- **AI used:** Hermes Agent
- **Prompt summary:** Test calling the DeepSeek API (Volcano Engine) with the user's existing API key.
- **AI output:** Initially got SSL/connection errors from httpx (Python HTTP client).
- **Verification:** curl worked fine, but Python's httpx was trying to use an HTTP proxy.
- **Adopted?** ⚠️ partial
- **What I changed manually and why:** Fixed by setting `NO_PROXY="*"` environment variable before Python calls. This was not needed in curl because curl has its own proxy resolution.

### Iteration 5 — 2026-05-28 23:40 — "Design multi-agent architecture"

- **AI used:** Hermes Agent
- **Prompt summary:** Design agents for the ResearchOS pipeline: 1 coordinator + 3 specialists (literature, regulatory, lab). Use AG2 Beta Agent class. Use sub-task delegation pattern.
- **AI output:** Wrote agents/config.py (model config), prompts/ files (4 prompts), agents/pipeline.py (agent definitions).
- **Verification:** Code review — all imports from `autogen.beta`, correct Agent API usage.
- **Adopted?** ✅
- **What I changed manually and why:** Initially used `Agent.as_tool()` (sub-task delegation) pattern, but it timed out after 120s due to sequential LLM calls. Changed to `asyncio.gather` pattern for parallel execution — much faster (~30s total).

### Iteration 6 — 2026-05-28 23:50 — "Build Streamlit web app"

- **AI used:** Hermes Agent
- **Prompt summary:** Write app.py — Streamlit UI with input field, progress indicators, and dossier display.
- **AI output:** Streamlit app with sidebar, text area, generate button, progress bar, expandable raw outputs, download button.
- **Verification:** Code review — no syntax errors. Python AST parsing confirmed valid.
- **Adopted?** ✅
- **What I changed manually and why:** N/A

### Iteration 7 — 2026-05-29 00:00 — "End-to-end test"

- **AI used:** Hermes Agent
- **Prompt summary:** Run the full pipeline with a sample product idea: "I want to develop a brain health supplement using Rhodiola rosea for the U.S. market."
- **AI output:** All 3 agents ran in parallel, completed in ~30s. Produced a comprehensive dossier with 5 sections: Product Concept, Literature Summary, Regulatory Assessment, Lab Plan, Next Steps.
- **Verification:** All 3 specialist outputs and the synthesized dossier were printed. Content was substantive and well-structured.
- **Adopted?** ✅
- **What I changed manually and why:** N/A — first successful end-to-end run.

---

## Manual steps & their justification / 手动步骤反向举证

| Step | Why manual? | Why AI couldn't / shouldn't do this |
|------|-------------|-------------------------------------|
| Recorded the Loom video | Live screen capture | AI cannot drive my screen-recorder + my voice |
| Generated my own API keys | Account-bound to my email | Security — AI must not see private keys |
| Final `git push` to my account | Auth bound to my SSH key | (commit messages can still be AI-drafted) |

---

## Self-audit / 自审

- [x] At least 5 iterations documented (7 iterations)
- [x] Each iteration has a verification step
- [x] Each manual step has a justification
- [x] No API keys leaked into this log
- [x] No private personal info leaked into this log

---

## What I would do differently next time / 下次改进

Start with `asyncio.gather` instead of `Agent.as_tool()` for parallel execution. The sub-task delegation pattern is cleaner for showing AG2 Beta features, but for real-world speed, parallel agent calls are more practical. Also, add a caching layer so repeated queries with similar products don't re-run all agents.
