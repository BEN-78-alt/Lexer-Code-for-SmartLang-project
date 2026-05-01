import sys

class SmartLangLexer:
    # Update these based on SmartLang spec
    keywords = {'let', 'print', 'if', 'else', 'while'}
    operators = {'+', '-', '*', '/', '=', '>', '<'}
    delimiters = {';', '(', ')', '{', '}'}

    def __init__(self, source):
        self.source = source
        self.pos = 0
        self.length = len(source)

    def skip_whitespace(self):
        while self.pos < self.length and self.source[self.pos].isspace():
            self.pos += 1

    def next_token(self):
        self.skip_whitespace()

        if self.pos >= self.length:
            return None

        char = self.source[self.pos]

        # Numbers
        if char.isdigit():
            start = self.pos
            while self.pos < self.length and self.source[self.pos].isdigit():
                self.pos += 1
            return ('NUMBER', int(self.source[start:self.pos]))

        # Identifiers / Keywords
        if char.isalpha():
            start = self.pos
            while self.pos < self.length and self.source[self.pos].isalnum():
                self.pos += 1
            word = self.source[start:self.pos]

            if word in self.keywords:
                return ('KEYWORD', word)
            return ('IDENTIFIER', word)

        # Operators
        if char in self.operators:
            self.pos += 1
            return ('OPERATOR', char)

        # Delimiters
        if char in self.delimiters:
            self.pos += 1
            return ('DELIMITER', char)

        # Error
        raise SyntaxError(f"Invalid character '{char}' at {self.pos}")

    def tokenize(self):
        tokens = []
        while True:
            tok = self.next_token()
            if tok is None:
                break
            tokens.append(tok)
        return tokens


# Helper function
def lex(source):
    return SmartLangLexer(source).tokenize()


# Test
if __name__ == "__main__":
    code = """
    let x = 10;
    print x;
    """

    try:
        for token in lex(code):
            print(token)
    except SyntaxError as e:
        print("Error:", e)