import time
import random
import litellm
from litellm import completion

litellm.drop_params = True


def safe_completion(
    model: str,
    system_prompt: str,
    user_prompt: str,
    temperature: float = 0.2,
    max_tokens: int = 500,
    min_interval_sec: float = 4.5,
    max_retries: int = 6,
) -> tuple[str, int]:
    """
    Rate-limit-safe wrapper around litellm.completion.
    Uses reasoning_effort='low' to prevent reasoning models from exhausting max_tokens
    in hidden thought tokens, and aborts immediately on Daily Quota (TPD/RPD) limits.
    """
    for attempt in range(max_retries):
        try:
            time.sleep(min_interval_sec)
            resp = completion(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=temperature,
                max_tokens=max_tokens,
                reasoning_effort="low",
            )
            content = resp.choices[0].message.content
            text = content.strip() if content else ""
            tokens = getattr(resp.usage, "total_tokens", 0)
            return text, tokens
        except Exception as e:
            err_str = str(e)
            if any(k in err_str for k in ["tokens per day", "requests per day", "PerDay", "TPD", "RPD"]):
                print(f"\n[Daily Quota Exhausted] Stopping cleanly so saved checkpoints are preserved.")
                raise
            if attempt == max_retries - 1:
                raise
            if "429" in err_str or "RESOURCE_EXHAUSTED" in err_str or "RateLimit" in type(e).__name__:
                wait_time = 62.0 + random.uniform(1.0, 3.0)
                print(f"\n[Minute Quota Limit 429] Sleeping {wait_time:.0f}s for RPM/TPM reset...")
            else:
                wait_time = (2 ** attempt) + random.uniform(0.5, 1.5)
                print(f"\n[Transient Error] {type(e).__name__}, retrying in {wait_time:.1f}s...")
            time.sleep(wait_time)