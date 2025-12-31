# calculator_logic.py

def evaluate_expression(expression):
    """
    Evaluates a mathematical expression safely.
    """
    try:
        allowed_chars = "0123456789+-*/(). "
        for char in expression:
            if char not in allowed_chars:
                raise ValueError("Invalid character")

        return eval(expression)

    except Exception:
        raise ValueError("Invalid Expression")


