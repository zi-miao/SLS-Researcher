"""Agent definitions for SLS Researcher.

Uses asyncio.gather to run specialist agents in parallel,
then a coordinator agent synthesizes the results.
This is more reliable than agent-as-tool for API endpoints with higher latency.
"""

import asyncio
from pathlib import Path

from autogen.beta import Agent

from .config import get_llm_config


def load_prompt(name: str) -> str:
    """Load a prompt file from the prompts/ directory."""
    path = Path(__file__).parent.parent / "prompts" / f"{name}.txt"
    return path.read_text().strip()


async def run_literature_research(product_idea: str) -> str:
    """Run literature research as a standalone agent."""
    agent = Agent(
        "literature_researcher",
        prompt=load_prompt("literature_researcher"),
        config=get_llm_config(temperature=0.2),
    )
    reply = await agent.ask(
        f"Research the following product idea thoroughly:\n\n{product_idea}"
    )
    return reply.body


async def run_regulatory_check(product_idea: str) -> str:
    """Run regulatory check as a standalone agent."""
    agent = Agent(
        "regulatory_checker",
        prompt=load_prompt("regulatory_checker"),
        config=get_llm_config(temperature=0.2),
    )
    reply = await agent.ask(
        f"Check regulatory requirements for the following product idea:\n\n{product_idea}"
    )
    return reply.body


async def run_lab_plan(product_idea: str) -> str:
    """Run lab planning as a standalone agent."""
    agent = Agent(
        "lab_planner",
        prompt=load_prompt("lab_planner"),
        config=get_llm_config(temperature=0.2),
    )
    reply = await agent.ask(
        f"Create a lab development plan for the following product idea:\n\n{product_idea}"
    )
    return reply.body


async def run_synthesis(product_idea: str, literature: str, regulatory: str, lab_plan: str) -> str:
    """Run the coordinator to synthesize all findings into a starter dossier."""
    coordinator = Agent(
        "coordinator",
        prompt=load_prompt("coordinator"),
        config=get_llm_config(temperature=0.1),
    )
    synthesis_prompt = f"""
Product Idea: {product_idea}

Here are the findings from each specialist team:

=== LITERATURE RESEARCH ===
{literature}

=== REGULATORY ASSESSMENT ===
{regulatory}

=== LAB DEVELOPMENT PLAN ===
{lab_plan}

Please synthesize these findings into a comprehensive starter dossier with the following sections:
1. Product Concept & Overview
2. Literature Summary & Evidence Assessment
3. Regulatory Pathway Assessment
4. Lab Development Plan
5. Next Steps & Recommendations
"""
    reply = await coordinator.ask(synthesis_prompt)
    return reply.body


async def run_research(product_idea: str) -> dict:
    """Run the full research pipeline: 3 specialists in parallel, then synthesize."""
    # Run all 3 specialists in parallel
    lit_task = run_literature_research(product_idea)
    reg_task = run_regulatory_check(product_idea)
    lab_task = run_lab_plan(product_idea)

    literature, regulatory, lab_plan = await asyncio.gather(lit_task, reg_task, lab_task)

    # Synthesize
    dossier = await run_synthesis(product_idea, literature, regulatory, lab_plan)

    return {
        "dossier": dossier,
        "literature": literature,
        "regulatory": regulatory,
        "lab_plan": lab_plan,
    }
