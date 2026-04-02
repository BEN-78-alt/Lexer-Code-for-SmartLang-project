# smart.py - SmartLang Interpreter

import sys
from lexer import lex

class SmartLangInterpreter:
    def __init__(self):
        self.variables = {}
        self.output_buffer = []
        self.verbose = False
    
    def evaluate_expression(self, tokens, start_pos=0):
        """Evaluate an expression from the token list"""
        result = None
        current_op = None
        pos = start_pos
        
        while pos < len(tokens):
            token_type, token_value = tokens[pos]
            
            # Handle different token types
            if token_type == 'NUMBER':
                value = token_value
                if current_op == '+':
                    result += value
                elif current_op == '-':
                    result -= value
                elif current_op == '*':
                    result *= value
                elif current_op == '/':
                    if value == 0:
                        raise Exception("Division by zero")
                    result /= value
                elif current_op == '%':
                    result %= value
                elif current_op == '**':
                    result **= value
                else:
                    result = value
                    
            elif token_type == 'STRING':
                value = token_value
                if current_op == '+':
                    result += value
                else:
                    result = value
                    
            elif token_type == 'BOOL':
                value = token_value
                if current_op == 'and':
                    result = result and value
                elif current_op == 'or':
                    result = result or value
                else:
                    result = value
                    
            elif token_type == 'IDENTIFIER':
                if token_value in self.variables:
                    value = self.variables[token_value]
                    if current_op == '+':
                        result += value
                    elif current_op == '-':
                        result -= value
                    elif current_op == '*':
                        result *= value
                    elif current_op == '/':
                        result /= value
                    elif current_op == '%':
                        result %= value
                    elif current_op == '**':
                        result **= value
                    else:
                        result = value
                else:
                    raise Exception(f"Undefined variable: {token_value}")
                    
            elif token_type in ['+', '-', '*', '/', '%', '**', 'and', 'or']:
                current_op = token_type
                
            elif token_type in ['==', '!=', '<', '>', '<=', '>=']:
                # Handle comparison operators
                pos += 1
                if pos < len(tokens):
                    right_val, new_pos = self.evaluate_expression(tokens, pos)
                    if token_type == '==':
                        result = result == right_val
                    elif token_type == '!=':
                        result = result != right_val
                    elif token_type == '<':
                        result = result < right_val
                    elif token_type == '>':
                        result = result > right_val
                    elif token_type == '<=':
                        result = result <= right_val
                    elif token_type == '>=':
                        result = result >= right_val
                    pos = new_pos
                    break
                    
            elif token_type == 'NEWLINE' or token_type == 'EOF':
                break
                
            elif token_type == ';':
                pos += 1
                break
                
            pos += 1
        
        return result, pos
    
    def parse_and_execute(self, tokens, start_pos=0):
        """Parse and execute statements"""
        pos = start_pos
        
        while pos < len(tokens):
            token_type, token_value = tokens[pos]
            
            if token_type == 'EOF':
                break
                
            elif token_type == 'let':
                # Variable assignment
                pos += 1
                if pos < len(tokens) and tokens[pos][0] == 'IDENTIFIER':
                    var_name = tokens[pos][1]
                    pos += 1
                    if pos < len(tokens) and tokens[pos][0] == '=':
                        pos += 1
                        value, pos = self.evaluate_expression(tokens, pos)
                        self.variables[var_name] = value
                        if self.verbose:
                            print(f"[DEBUG] {var_name} = {value}")
                            
            elif token_type == 'print':
                # Print statement
                pos += 1
                value, pos = self.evaluate_expression(tokens, pos)
                print(value)
                self.output_buffer.append(str(value))
                
            elif token_type == 'if':
                # If statement
                pos += 1
                condition, pos = self.evaluate_expression(tokens, pos)
                
                # Find the block
                while pos < len(tokens) and tokens[pos][0] != '{':
                    if tokens[pos][0] == 'NEWLINE':
                        pos += 1
                    else:
                        break
                
                if condition:
                    # Execute if block
                    if pos < len(tokens) and tokens[pos][0] == '{':
                        pos += 1  # Skip {
                        block_end = self.find_block_end(tokens, pos)
                        self.parse_and_execute(tokens, pos)
                        pos = block_end
                else:
                    # Skip to else or end
                    brace_count = 1
                    while pos < len(tokens) and brace_count > 0:
                        if tokens[pos][0] == '{':
                            brace_count += 1
                        elif tokens[pos][0] == '}':
                            brace_count -= 1
                        pos += 1
                    
                    # Check for else
                    if pos < len(tokens) and tokens[pos][0] == 'else':
                        pos += 1
                        while pos < len(tokens) and tokens[pos][0] != '{':
                            pos += 1
                        if pos < len(tokens) and tokens[pos][0] == '{':
                            pos += 1
                            block_end = self.find_block_end(tokens, pos)
                            self.parse_and_execute(tokens, pos)
                            pos = block_end
                            
            elif token_type == 'while':
                # While loop
                pos += 1
                loop_start = pos
                condition, pos = self.evaluate_expression(tokens, loop_start)
                
                # Find block
                while pos < len(tokens) and tokens[pos][0] != '{':
                    pos += 1
                
                if pos < len(tokens) and tokens[pos][0] == '{':
                    pos += 1
                    block_end = self.find_block_end(tokens, pos)
                    
                    # Execute loop
                    while condition:
                        self.parse_and_execute(tokens, pos)
                        # Re-evaluate condition
                        condition, _ = self.evaluate_expression(tokens, loop_start)
                    
                    pos = block_end
                    
            elif token_type == '}':
                # End of block
                pos += 1
                break
                
            elif token_type == 'NEWLINE':
                pos += 1
                
            else:
                # Skip unknown tokens
                pos += 1
        
        return pos
    
    def find_block_end(self, tokens, start_pos):
        """Find the end of a code block"""
        brace_count = 1
        pos = start_pos
        
        while pos < len(tokens) and brace_count > 0:
            if tokens[pos][0] == '{':
                brace_count += 1
            elif tokens[pos][0] == '}':
                brace_count -= 1
            pos += 1
        
        return pos
    
    def run(self, source_code):
        """Run SmartLang code"""
        try:
            tokens = lex(source_code)
            if self.verbose:
                print("[DEBUG] Tokens:")
                for token in tokens:
                    print(f"  {token}")
            self.parse_and_execute(tokens)
        except SyntaxError as e:
            print(f"Syntax Error: {e}", file=sys.stderr)
        except Exception as e:
            print(f"Runtime Error: {e}", file=sys.stderr)
    
    def run_file(self, filename):
        """Run a SmartLang file"""
        try:
            with open(filename, 'r') as f:
                code = f.read()
                self.run(code)
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found", file=sys.stderr)
        except Exception as e:
            print(f"Error reading file: {e}", file=sys.stderr)
    
    def repl(self):
        """Interactive REPL"""
        print("SmartLang Interpreter v1.0")
        print("Type 'exit()' to quit, 'help()' for help, 'verbose' to toggle debug")
        
        while True:
            try:
                code = input("\n>>> ")
                if code.strip() == 'exit()':
                    break
                elif code.strip() == 'help()':
                    self.show_help()
                elif code.strip() == 'verbose':
                    self.verbose = not self.verbose
                    print(f"Verbose mode: {'ON' if self.verbose else 'OFF'}")
                elif code.strip():
                    # Add newline for proper parsing
                    if not code.endswith('\n'):
                        code += '\n'
                    self.run(code)
            except KeyboardInterrupt:
                print("\nUse exit() to quit")
            except EOFError:
                break
    
    def show_help(self):
        """Show help information"""
        print("""
SmartLang Help
==============

Statements:
  let var = expression;    - Assign a variable
  print expression;        - Print a value
  if condition { ... }     - Conditional execution
  while condition { ... }  - While loop

Expressions:
  Numbers: 42, 3.14
  Strings: "hello", 'world'
  Booleans: true, false
  Variables: x, y, name

Operators:
  Arithmetic: +, -, *, /, %, **
  Comparison: ==, !=, <, >, <=, >=
  Logical: and, or, not

REPL Commands:
  help()   - Show this help
  verbose  - Toggle debug output
  exit()   - Exit the interpreter
""")


def main():
    """Main entry point"""
    interpreter = SmartLangInterpreter()
    
    if len(sys.argv) > 1:
        # Run file mode
        interpreter.run_file(sys.argv[1])
    else:
        # REPL mode
        interpreter.repl()


if __name__ == "__main__":
    main()