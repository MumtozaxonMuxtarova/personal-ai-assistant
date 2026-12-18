
import ast
import operator


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate(expression: str) -> str:
    """Safely calculate a mathematical expression."""

    try:
        tree = ast.parse(expression, mode="eval")

        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                return node.value

            if isinstance(node, ast.BinOp):
                operation = OPERATORS.get(type(node.op))
                if operation is None:
                    raise ValueError("Unsupported operation")

                left = evaluate(node.left)
                right = evaluate(node.right)

                if isinstance(node.op, ast.Pow) and abs(right) > 10:
                    raise ValueError("Exponent is too large")

                result = operation(left, right)

                if isinstance(result, (int, float)) and abs(result) > 1e100:
                    raise ValueError("Result is too large")

                return result

            if isinstance(node, ast.UnaryOp):
                operation = OPERATORS.get(type(node.op))
                if operation is None:
                    raise ValueError("Unsupported operation")
                return operation(evaluate(node.operand))

            raise ValueError("Invalid mathematical expression")

        result = evaluate(tree)
        return str(result)

    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."
    except Exception as error:
        return f"Calculation error: {error}"
