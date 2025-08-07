def tool(name: str, description: str = ""):
    def decorator(func):
        func._tool_name = name
        func._tool_description = description
        return func
    return decorator