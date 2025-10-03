from lib.src.core.context import Context

def run_strategy(code: str, context: Context, bar: dict):
    # WARNING: Using exec is not safe for production. This is for prototyping only.
    exec(code, {"context": context, "bar": bar})
