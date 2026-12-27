
import ast
import operator
import math


# ==========================================
# VELTRIX AI - CALCULATOR TOOL
# ==========================================

# Supported mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.FloorDiv: operator.floordiv,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def calculate(expression: str) -> str:
    """
    Safely evaluates mathematical expressions.

    Examples:
        25 * 4
        (100 + 50) / 3
        2 ** 10
    """

    try:
        if not isinstance(expression, str) or not expression.strip():
            return "Error: Please provide a mathematical expression."

        if len(expression) > 200:
            return "Error: Expression is too long."

        tree = ast.parse(expression.strip(), mode="eval")

        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant):
                if type(node.value) not in (int, float):
                    raise ValueError("Only numbers are allowed.")

                if not math.isfinite(node.value):
                    raise ValueError("Number must be finite.")

                return node.value

            if isinstance(node, ast.BinOp):
                op_type = type(node.op)

                if op_type not in OPERATORS:
                    raise ValueError("Unsupported mathematical operation.")

                left = evaluate(node.left)
                right = evaluate(node.right)

                if op_type is ast.Pow and abs(right) > 1000:
                    raise ValueError("Exponent is too large.")

                result = OPERATORS[op_type](left, right)

                if isinstance(result, complex) or not math.isfinite(result):
                    raise ValueError("Result must be a finite real number.")

                return result

            if isinstance(node, ast.UnaryOp):
                op_type = type(node.op)

                if op_type not in OPERATORS:
                    raise ValueError("Unsupported unary operation.")

                return OPERATORS[op_type](evaluate(node.operand))

            raise ValueError("Invalid or unsupported expression.")

        result = evaluate(tree)

        if isinstance(result, float) and result.is_integer():
            result = int(result)

        return f"Result: {result}"

    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."

    except (SyntaxError, ValueError, TypeError, OverflowError) as error:
        return f"Error: {error}"

    except Exception:
        return "Error: Unable to calculate this expression."


# ==========================================
# LOCAL TEST
# ==========================================

if __name__ == "__main__":
    test_expressions = [
        "25 * 4",
        "(100 + 50) / 3",
        "2 ** 10",
        "1000 / 0",
        "__import__('os')",
    ]

    for expression in test_expressions:
        print(f"\nExpression: {expression}")
        print(calculate(expression))



# ==========================================
# VELTRIX AI - WEB SEARCH TOOL
# ==========================================

from ddgs import DDGS


def web_search(query: str, max_results: int = 5) -> str:
    """
    Searches the internet using DuckDuckGo.

    Args:
        query: The search topic or question.
        max_results: Maximum number of results.

    Returns:
        Search results containing titles, links and summaries.
    """

    try:
        if not isinstance(query, str) or not query.strip():
            return "Error: Please provide a search query."

        if len(query) > 500:
            return "Error: Search query is too long."

        if not isinstance(max_results, int) or not 1 <= max_results <= 10:
            return "Error: max_results must be between 1 and 10."

        results = DDGS().text(
            query.strip(),
            max_results=max_results
        )

        if not results:
            return f"No search results found for: {query}"

        formatted_results = []

        for index, result in enumerate(results, start=1):
            title = result.get("title", "No title")
            url = result.get("href", "No URL")
            body = result.get("body", "No description")

            formatted_results.append(
                f"""
Result {index}
Title: {title}
URL: {url}
Summary: {body}
"""
            )

        return "\n".join(formatted_results)

    except Exception as error:
        return f"Search failed: {error}"


# ==========================================
# WEB SEARCH LOCAL TEST
# ==========================================

if __name__ == "__main__":
    print("\n--- WEB SEARCH TEST ---")

    search_query = "Latest developments in artificial intelligence"

    print(f"\nSearching for: {search_query}")

    search_results = web_search(search_query)

    print("\nSearch Results:")
    print(search_results)

