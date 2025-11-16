# tools_system.py
# Simple function-calling "tools" registry for JARRY.
# Use register_tool to add a function; call_tool safely invokes it.

import inspect
import json
import traceback
from typing import Any, Callable, Dict

TOOLS: Dict[str, Callable] = {}

def register_tool(name: str, func: Callable):
    TOOLS[name] = func

def list_tools():
    return list(TOOLS.keys())

def call_tool(name: str, params: dict) -> dict:
    """
    Call a registered tool by name with params dict.
    Returns dict: {"ok": True, "result": ..., "error": None} or error.
    """
    if name not in TOOLS:
        return {"ok": False, "result": None, "error": f"Tool '{name}' not found."}
    func = TOOLS[name]
    try:
        # Basic safety: only call callables with allowed params
        sig = inspect.signature(func)
        # Filter params to supported ones
        safe_params = {}
        for k in sig.parameters.keys():
            if k in params:
                safe_params[k] = params[k]
        result = func(**safe_params)
        return {"ok": True, "result": result, "error": None}
    except Exception as e:
        tb = traceback.format_exc()
        return {"ok": False, "result": None, "error": str(e) + "\n" + tb}

# Example default tool: get_time
if __name__ == "__main__":
    import datetime
    def get_time(format="%Y-%m-%d %H:%M:%S"):
        return datetime.datetime.now().strftime(format)
    register_tool("get_time", get_time)
