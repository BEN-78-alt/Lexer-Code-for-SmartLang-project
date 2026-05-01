SmartLang
Overview
SmartLang is a simple educational programming language project written in Python.
It consists of two main components:

Lexer: Converts SmartLang source code into tokens.

Parser: Consumes tokens and builds an Abstract Syntax Tree (AST).

This project demonstrates the basics of language implementation: lexical analysis and parsing.

Features
Lexer
Recognizes:

Keywords (let, print, if, else, while)

Identifiers

Numbers (integers)

Operators (+, -, *, /, =, >, <)

Delimiters (;, (, ), {, })

Ignores whitespace

Detects invalid characters

Parser
Supports parsing of:

Variable assignments (let x = 10;)

Print statements (print x;)

Arithmetic expressions (+, -, *, /)

Parentheses for grouping ((x + 5))

Builds an AST with nodes for:

Numbers

Identifiers

Binary operations

Assignments

Print statements

Detects syntax errors with clear error messages

Project Structure
Code
smartlang/
│── lexer.py
│── parser.py
│── README.md
How to Run
Lexer
Save the lexer file as lexer.py

Run the program:

bash
python lexer.py
Parser
Save the parser file as parser.py

Run the program:

bash
python parser.py
Example
Input
smartlang
let x = 10;
print x;
let y = x + 5;
print y;
Lexer Output
Code
('KEYWORD', 'let')
('IDENTIFIER', 'x')
('OPERATOR', '=')
('NUMBER', 10)
('DELIMITER', ';')
('KEYWORD', 'print')
('IDENTIFIER', 'x')
('DELIMITER', ';')
('KEYWORD', 'let')
('IDENTIFIER', 'y')
('OPERATOR', '=')
('IDENTIFIER', 'x')
('OPERATOR', '+')
('NUMBER', 5)
('DELIMITER', ';')
('KEYWORD', 'print')
('IDENTIFIER', 'y')
('DELIMITER', ';')
Parser Output (AST)
Code
Assign(Identifier(x), Number(10))
Print(Identifier(x))
Assign(Identifier(y), BinaryOp(Identifier(x), '+', Number(5)))
Print(Identifier(y))
How It Works
Lexer reads source code character by character, grouping them into tokens.

Parser consumes tokens and applies grammar rules to build an AST.

The AST represents the structure of the SmartLang program.

Error Handling
Lexer: Throws SyntaxError: Invalid character if an unknown symbol is found.

Parser: Throws SyntaxError: Unexpected token ... if grammar rules are violated.

Future Improvements
Lexer:

Strings

Floating-point numbers

Comments

Multi-character operators (==, !=)

Parser:

Conditional statements (if, else)

Loops (while)

Comparison operators

Block statements ({ ... })

Functions and scopes

Authors
SmartLang Development Team

License
This project is for educational purposes.