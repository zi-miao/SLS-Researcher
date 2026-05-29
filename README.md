# Summit ResearchOS 🧬

**Turn one product idea into a research-backed, regulatory-aware, lab-ready starter dossier.**

**Track:** `scientific`
**Base / fork source:** Summit-Life-Science ResearchOS by Yang Zhang (ZacharyZhang-NY) — repo no longer available, re-implemented from design description
**AG2 version:** `ag2 ==0.13.2` (Beta · `autogen.beta`)

---

## What it is / 一句话定位

**Input:** A product idea (e.g., "I want to develop a brain health supplement using Rhodiola for the U.S. market.")
**Output:** A comprehensive starter dossier covering literature review, regulatory pathway, and lab development plan.

Three AG2 Beta agents work in parallel:
- **📚 Literature Researcher** — reviews scientific literature, clinical trials, safety data
- **⚖️ Regulatory Checker** — assesses FDA/regulatory requirements for the target market
- **🔬 Lab Planner** — creates a formulation strategy and development timeline

A **Coordinator** agent then synthesizes all findings into a single dossier suitable for BD, R&D, Regulatory, and Lab teams.

---

## 5-minute setup / 5 分钟跑起来

```bash
# 1. clone
git clone https://github.com/your-username/SLS-Researcher.git
cd SLS-Researcher

# 2. python env (Python 3.10–3.13)
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 3. set keys
cp .env.example .env
# edit .env to set DEEPSEEK_API_KEY and DEEPSEEK_BASE_URL

# 4. run (Streamlit web app)
streamlit run app.py

# Or run in CLI mode:
python -c "
import asyncio, os
os.environ['DEEPSEEK_API_KEY']='your_key'
from agents.pipeline import run_research
result = asyncio.run(run_research('your product idea'))
print(result['dossier'])
"
```

### Expected first-run output (Streamlit):
```
🧬 Summit ResearchOS
[web UI loads at http://localhost:8501]
Type your product idea → click "Generate Dossier" → wait ~30s → see starter dossier
```

---

## Multi-agent design / 多 agent 架构

```
                     +------------------+
                     |   Coordinator    |
                     |  (synthesizer)   |
                     +--------+---------+
                              |
              +---------------+---------------+
              |               |               |
     +--------v------+ +------v-------+ +----v-----------+
     |   Literature  | |  Regulatory  | |   Lab Planner  |
     |   Researcher  | |   Checker    | |                |
     +---------------+ +--------------+ +----------------+
              all run in parallel via asyncio.gather
```

| Agent | Role | Model | Tools |
|-------|------|-------|-------|
| Coordinator | Synthesizes findings into final dossier | deepseek-v4-flash-260425 | (none — pure synthesis) |
| Literature Researcher | Scientific literature review | deepseek-v4-flash-260425 | (none — LLM knowledge) |
| Regulatory Checker | FDA/regulatory assessment | deepseek-v4-flash-260425 | (none — LLM knowledge) |
| Lab Planner | Formulation + development plan | deepseek-v4-flash-260425 | (none — LLM knowledge) |

---

## Live demo / 现场演示

- **Demo URL:** local (Streamlit)
- **Video:** _TODO — record 60–90s Loom_

---

## Project structure / 项目结构

```
SLS-Researcher/
├── README.md                 # this file
├── AI_LOG.md                 # AI-First evidence
├── ATTRIBUTION.md            # 拿来主义 evidence
├── LICENSE                   # MIT
├── .env.example
├── .gitignore
├── requirements.txt
├── app.py                    # Streamlit web UI
├── agents/
│   ├── __init__.py
│   ├── config.py             # DeepSeek model configuration
│   └── pipeline.py           # Agent definitions + orchestration
└── prompts/
    ├── coordinator.txt
    ├── literature_researcher.txt
    ├── regulatory_checker.txt
    └── lab_planner.txt
```

---

## Tech stack / 技术栈

- AG2 Beta (`autogen.beta`) — multi-agent framework
- DeepSeek API (Volcano Engine) — LLM inference
- Python 3.11 + asyncio — parallel agent execution
- Streamlit — web UI

---

## Troubleshooting / 常见问题

- **`ModuleNotFoundError: No module named 'autogen.beta'`** — make sure you `pip install ag2` (the beta module ships with the main package). Python 3.10+ required.
- **SSL / proxy errors** — try setting `NO_PROXY="*"` before running.
- **Empty / short responses** — check your API key has sufficient quota for the model being used.
- **Streamlit doesn't start** — make sure you're in the virtual environment and streamlit is installed.

---

## License

MIT. See `LICENSE`.

## Acknowledgements

- AG2 team (Qingyun Wu, Vasiliy Radostev, contributors).
- Yang Zhang (ZacharyZhang-NY) — original Summit-Life-Science ResearchOS design inspiration.
- Elite20 for the C5-AG2 challenge framing.
