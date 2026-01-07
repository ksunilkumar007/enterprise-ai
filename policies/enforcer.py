# policies/enforcer.py
async def check_permission(user_id: str, namespace: str):
    allowed_scopes = {
        "Abhishek": ["weather", "finance"],  # Add "finance" here
        "Sunil": ["weather"],
        "EXTERNAL_MCP_USER": ["weather", "finance"] 
    }
    if namespace not in allowed_scopes.get(user_id, []):
        raise PermissionError(f"User {user_id} lacks {namespace} scope.")
