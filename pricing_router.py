"""Model catalog and approximate RUB/KZT token cost estimation (live table: https://rullm.org/prices/)."""

from dataclasses import dataclass

RUB_TO_KZT = 6.0


@dataclass(frozen=True)
class ModelSpec:
    id: str
    title: str
    in_rub_per_1m: float
    out_rub_per_1m: float


MODELS: dict[str, ModelSpec] = {
    "deepseek": ModelSpec("deepseek-v4-1-flash", "DeepSeek V4.1 Flash", 6.78, 27.13),
    "gpt": ModelSpec("gpt-6.2-sol", "GPT-6.2 Sol", 5.29, 26.47),
    "claude": ModelSpec("claude-opus-5-5", "Claude Opus 5.5", 24.37, 121.85),
    "gemini": ModelSpec("gemini-4-carbon", "Gemini 4 Carbon", 18.44, 92.19),
}


def estimate_cost_rub(model_key: str, prompt_tokens: int, completion_tokens: int) -> float:
    spec = MODELS.get(model_key, MODELS["deepseek"])
    return (prompt_tokens * spec.in_rub_per_1m + completion_tokens * spec.out_rub_per_1m) / 1_000_000.0
