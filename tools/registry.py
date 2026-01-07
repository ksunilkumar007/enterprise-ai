# tools/registry.py
from typing import Callable, Dict, List
import functools
from policies.enforcer import check_permission

class ToolRegistry:
    catalog: Dict[str, List[Callable]] = {}

    @classmethod
    def secure_tool(cls, namespace: str):
        def decorator(func: Callable):
            @functools.wraps(func)
            async def wrapper(ctx, *args, **kwargs):
                await check_permission(ctx.deps.user_id, namespace)
                return await func(ctx, *args, **kwargs)

            wrapper._namespace = namespace
            wrapper._tool_name = func.__name__

            cls.catalog.setdefault(namespace, []).append(wrapper)
            return wrapper
        return decorator

    @classmethod
    def get_tools(cls, namespace: str) -> List[Callable]:
        return cls.catalog.get(namespace, [])
