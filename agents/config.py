"""Model configuration for SLS Researcher."""
import os
from autogen.beta.config import OpenAIConfig

def get_llm_config(model: str = "deepseek-v4-flash-260425", temperature: float = 0.1) -> OpenAIConfig:
    """Create an OpenAIConfig for the DeepSeek API (volcano engine)."""
    return OpenAIConfig(
        model=model,
        api_key=os.environ.get("DEEPSEEK_API_KEY", ""),
        base_url=os.environ.get("DEEPSEEK_BASE_URL", "https://ark.cn-beijing.volces.com/api/coding/v3"),
        temperature=temperature,
    )
