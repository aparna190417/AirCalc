# calculator_logic.py

def evaluate_expression(expression: str):
    """
    Safely evaluates a mathematical expression.
    Returns result or raises exception if invalid.
    """
    try:
        # Only allow numbers and operators
        allowed_chars = "0123456789+-*/(). "
        for char in expression:
            if char not in allowed_chars:
                raise ValueError("Invalid character")

        result = eval(expression)
        return result

    except Exception as e:
        raise ValueError("Invalid Expression")
