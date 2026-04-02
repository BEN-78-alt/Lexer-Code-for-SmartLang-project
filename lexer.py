# lexer.py - SmartLang Lexer

import sys

class SmartLangLexer:
    """Lexer for SmartLang programming language"""
 
    keywords = {
        'let', 'print', 'if', 'else', 'while', 'for', 'def', 'return',
        'true', 'false', 'null', 'and', 'or', 'not', 'range'
    }
    single_ops = {'+', '-', '*', '/', '%', '=', '>', '<', '!', ':'}
    multi_ops = {'==', '!=', '<=', '>=', '**'}
    delimiters = {'(', ')', '{', '}', '[', ']', ',', '.'}
 
    def __init__(self, source):
        self.src = source
        self.pos = 0
        self.line = 1
        self.len = len(source)
        self.line_start = 0
 
    def skip_ws_comments(self):
        while self.pos < self.len:
            c = self.src[self.pos]
            if c == '\n':
                break
            if c.isspace():
                self.pos += 1
            elif c == '#':
                while self.pos < self.len and self.src[self.pos] != '\n':
                    self.pos += 1
            else:
                break
 
    def next_token(self):
        self.skip_ws_comments()
        if self.pos >= self.len:
            return ('EOF', None)
 
        c = self.src[self.pos]
 
        # Handle newline
        if c == '\n':
            self.pos += 1
            self.line += 1
            self.line_start = self.pos
            return ('NEWLINE', None)
 
        # Handle numbers
        if c.isdigit():
            return self.scan_number()
 
        # Handle strings
        if c in ('"', "'"):
            return self.scan_string()
        
        # Handle identifiers and keywords
        if c.isalpha() or c == '_':
            return self.scan_identifier()
        
        # Handle multi-character operators
        if c in {'=', '!', '<', '>', '*'}:
            return self.scan_operator()
        
        # Handle single operators
        if c in self.single_ops:
            self.pos += 1
            return (c, None)
        
        # Handle delimiters
        if c in self.delimiters:
            self.pos += 1
            return (c, None)
 
        # Error handling
        col = self.pos - self.line_start + 1
        raise SyntaxError(f"Unexpected '{c}' at line {self.line}, col {col}")
 
    def scan_number(self):
        start = self.pos
        dec = False
        while self.pos < self.len and self.src[self.pos].isdigit():
            self.pos += 1
        if self.pos < self.len and self.src[self.pos] == '.':
            if self.pos + 1 < self.len and self.src[self.pos + 1].isdigit():
                dec = True
                self.pos += 1
                while self.pos < self.len and self.src[self.pos].isdigit():
                    self.pos += 1
        val = self.src[start:self.pos]
        return ('NUMBER', float(val) if dec else int(val))
 
    def scan_string(self):
        start_line = self.line
        start_col = self.pos - self.line_start + 1
 
        q = self.src[self.pos]
        self.pos += 1
        chars = []
 
        while self.pos < self.len and self.src[self.pos] != q:
            if self.src[self.pos] == '\\' and self.pos + 1 < self.len:
                esc = self.src[self.pos + 1]
                escape_map = {'n': '\n', 't': '\t', 'r': '\r',
                              '\\': '\\', '"': '"', "'": "'"}
                chars.append(escape_map.get(esc, esc))
                self.pos += 2
            else:
                if self.src[self.pos] == '\n':
                    self.line += 1
                    self.line_start = self.pos + 1
                chars.append(self.src[self.pos])
                self.pos += 1
 
        if self.pos >= self.len:
            raise SyntaxError(
                f"Unterminated string starting at line {start_line}, col {start_col}"
            )
 
        self.pos += 1
        return ('STRING', ''.join(chars))
 
    def scan_identifier(self):
        start = self.pos
        while self.pos < self.len and (self.src[self.pos].isalnum() or self.src[self.pos] == '_'):
            self.pos += 1
        ident = self.src[start:self.pos]
        if ident in self.keywords:
            if ident == 'true':
                return ('BOOL', True)
            if ident == 'false':
                return ('BOOL', False)
            if ident == 'null':
                return ('NULL', None)
            return (ident, None)
        return ('IDENTIFIER', ident)
 
    def scan_operator(self):
        for op in sorted(self.multi_ops, key=len, reverse=True):
            if self.src.startswith(op, self.pos):
                self.pos += len(op)
                return (op, None)
        c = self.src[self.pos]
        if c in self.single_ops:
            self.pos += 1
            return (c, None)
        col = self.pos - self.line_start + 1
        raise SyntaxError(f"Invalid operator '{c}' at line {self.line}, col {col}")
 
    def tokenize(self):
        tokens = []
        while True:
            tok = self.next_token()
            tokens.append(tok)
            if tok[0] == 'EOF':
                break
        return tokens
 
 
def lex(src):
    """Lex function for external use"""
    return SmartLangLexer(src).tokenize()


if __name__ == "__main__":
    code = """
# Demo
let x = 5
let y = x - 5
print("Hello\\tWorld")
if x == 5 {
    print("yes")
}
"""
    try:
        for t in lex(code):
            print(t)
    except SyntaxError as e:
        print(f"Lexical error: {e}", file=sys.stderr)