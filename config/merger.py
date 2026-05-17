 
def merge_configs(base: dict, override: dict) -> dict:
    result = base.copy()
    result.update(override)  # Overwrites nested dicts entirely
    return result