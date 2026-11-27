
import re
from collections import Counter

# Keywords
KEYWORDS = {"if", "else", "while", "int", "float"}

# Token patterns
TOKEN_SPECIFICATION = [
    ("COMMENT", r"//[^\n]*"),
    ("NUMBER", r"\d+(\.\d+)?"),
    ("IDENTIFIER", r"[A-Za-z_][A-Za-z0-9_]*"),
    ("OPERATOR", r"==|!=|<=|>=|[+\-*/<>]"),
    ("ASSIGNMENT", r"="),
    ("SEPARATOR", r"[;,(){}]"),
    ("WHITESPACE", r"\s+"),
    ("INVALID", r"."),
]


def lexical_analysis(source_code):

    tokens = []
    errors = []

    # Build the regular expression pattern
    pattern = "|".join(
        f"(?P<{name}>{regex})"
        for name, regex in TOKEN_SPECIFICATION
    )

    line = 1
    column = 1

    # Analyze the source code
    for match in re.finditer(pattern, source_code):

        token_type = match.lastgroup
        lexeme = match.group()

        # Save starting position
        start_line = line
        start_column = column

        # Ignore comments and whitespace
        if token_type not in ("COMMENT", "WHITESPACE"):

            # Detect invalid characters
            if token_type == "INVALID":

                errors.append(
                    f"Lexical error: {lexeme!r} "
                    f"at line {start_line}, column {start_column}"
                )

            else:

                # Classify keywords
                if token_type == "IDENTIFIER" and lexeme in KEYWORDS:
                    token_type = "KEYWORD"

                # Classify numbers
                if token_type == "NUMBER":

                    if "." in lexeme:
                        token_type = "REAL"

                    else:
                        token_type = "INTEGER"

                # Save token
                tokens.append(
                    (token_type, lexeme, start_line)
                )

        # Update line and column
        if "\n" in lexeme:

            line += lexeme.count("\n")
            column = len(lexeme.rsplit("\n", 1)[-1]) + 1

        else:
            column += len(lexeme)

    # Count tokens
    statistics = Counter(token[0] for token in tokens)

    return tokens, errors, statistics


# ==============================
# Example input
# ==============================

source = """int x = 10; // initialize x
float y = 2.5;

if (x >= 5) {
    x = x + 1;
}
@"""


# Run lexical analysis
tokens, errors, statistics = lexical_analysis(source)


# ==============================
# Display tokens
# ==============================

print("TOKENS:")

for token in tokens:
    print(token)


# ==============================
# Display lexical errors
# ==============================

print("\nLEXICAL ERRORS:")

if errors:

    for error in errors:
        print(error)

else:
    print("No lexical errors.")


# ==============================
# Display statistics
# ==============================

print("\nTOKEN STATISTICS:")

print("Total tokens:", len(tokens))

for token_type, count in sorted(statistics.items()):
    print(f"{token_type}: {count}")
