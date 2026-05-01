from lexer import lex

# AST Node classes
class NumberNode:
    def __init__(self, value):
        self.value = value
    def __repr__(self):
        return f"Number({self.value})"

class IdentifierNode:
    def __init__(self, name):
        self.name = name
    def __repr__(self):
        return f"Identifier({self.name})"

class BinaryOpNode:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right
    def __repr__(self):
        return f"BinaryOp({self.left}, '{self.op}', {self.right})"

class AssignmentNode:
    def __init__(self, identifier, expr):
        self.identifier = identifier
        self.expr = expr
    def __repr__(self):
        return f"Assign({self.identifier}, {self.expr})"

class PrintNode:
    def __init__(self, expr):
        self.expr = expr
    def __repr__(self):
        return f"Print({self.expr})"


# Parser class
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def consume(self, expected_type=None):
        token = self.peek()
        if token is None:
            return None
        if expected_type and token[0] != expected_type:
            raise SyntaxError(f"Expected {expected_type}, got {token}")
        self.pos += 1
        return token

    # Grammar rules
    def parse(self):
        statements = []
        while self.peek() is not None:
            statements.append(self.parse_statement())
        return statements

    def parse_statement(self):
        token = self.peek()

        if token[0] == 'KEYWORD' and token[1] == 'let':
            return self.parse_assignment()

        if token[0] == 'KEYWORD' and token[1] == 'print':
            return self.parse_print()

        raise SyntaxError(f"Unexpected token {token}")

    def parse_assignment(self):
        self.consume('KEYWORD')  # 'let'
        identifier = self.consume('IDENTIFIER')
        self.consume('OPERATOR')  # '='
        expr = self.parse_expression()
        self.consume('DELIMITER')  # ';'
        return AssignmentNode(IdentifierNode(identifier[1]), expr)

    def parse_print(self):
        self.consume('KEYWORD')  # 'print'
        expr = self.parse_expression()
        self.consume('DELIMITER')  # ';'
        return PrintNode(expr)

    def parse_expression(self):
        left = self.parse_term()
        while self.peek() and self.peek()[0] == 'OPERATOR' and self.peek()[1] in ('+', '-'):
            op = self.consume('OPERATOR')[1]
            right = self.parse_term()
            left = BinaryOpNode(left, op, right)
        return left

    def parse_term(self):
        left = self.parse_factor()
        while self.peek() and self.peek()[0] == 'OPERATOR' and self.peek()[1] in ('*', '/'):
            op = self.consume('OPERATOR')[1]
            right = self.parse_factor()
            left = BinaryOpNode(left, op, right)
        return left

    def parse_factor(self):
        token = self.peek()
        if token[0] == 'NUMBER':
            self.consume('NUMBER')
            return NumberNode(token[1])
        elif token[0] == 'IDENTIFIER':
            self.consume('IDENTIFIER')
            return IdentifierNode(token[1])
        elif token[0] == 'DELIMITER' and token[1] == '(':
            self.consume('DELIMITER')  # '('
            expr = self.parse_expression()
            self.consume('DELIMITER')  # ')'
            return expr
        else:
            raise SyntaxError(f"Unexpected token {token}")


# Helper function
def parse(source):
    tokens = lex(source)
    parser = Parser(tokens)
    return parser.parse()


# Test
if __name__ == "__main__":
    code = """
    let x = 10;
    print x;
    let y = x + 5;
    print y;
    """

    try:
        ast = parse(code)
        for node in ast:
            print(node)
    except SyntaxError as e:
        print("Error:", e)
