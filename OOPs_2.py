class ExpressionSolver:
    def __init__(self, expression):
        """Initializes the solver with a string expression."""
        self.expression = expression
        self.result = None

    def solve(self):
        """Solves the expression safely using eval()."""
        try:
            # Using eval() safely in a controlled environment
            self.result = eval(self.expression)
        except Exception as e:
            self.result = f"Error: {e}"
        return self.result

    def print_result(self):
        """Prints the original expression and its result."""
        print(f"Expression: {self.expression}")
        print(f"Result: {self.result}")
        print("-" * 20)

# --- Main Program ---
# Create objects (instances) of the ExpressionSolver class
expr1 = ExpressionSolver("10 + 5 * 2")
expr2 = ExpressionSolver("(100 - 20) / 4")
expr3 = ExpressionSolver("2 ** 3 + 10")

# Solve and print results
expr1.solve()
expr1.print_result()

expr2.solve()
expr2.print_result()

expr3.solve()
expr3.print_result()
