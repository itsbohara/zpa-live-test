"""Sample application module for testing PR review."""


def process_data(items: list[str]) -> dict[str, int]:
    """Process a list of items and return counts."""
    result = {}
    for item in items:
        if item in result:
            result[item] += 1
        else:
            result[item] = 1
    return result


def validate_input(data: str) -> bool:
    """Validate user input."""
    if not data:
        return False
    return len(data) <= 100
