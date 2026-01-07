# utils/retry.py
import asyncio
import functools
from loguru import logger

def retry_async(max_attempts: int = 3, delay: float = 1.0, exceptions=(Exception,)):
    """
    Async retry decorator for transient API/network errors.
    """
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            attempt = 1
            while attempt <= max_attempts:
                try:
                    return await func(*args, **kwargs)
                except exceptions as e:
                    if attempt == max_attempts:
                        logger.error(f"[Retry] {func.__name__} failed after {attempt} attempts: {e}")
                        raise
                    logger.warning(f"[Retry] {func.__name__} attempt {attempt} failed: {e}. Retrying in {delay}s...")
                    await asyncio.sleep(delay)
                    attempt += 1
        return wrapper
    return decorator
