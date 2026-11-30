# These are experiments with basic Python syntax.
#experiments cover:
#   1. Removing a quote -> SyntaxError (unterminated string literal)
#   2. Using single quotes vs. double quotes (both work)
#   3. Removing a parenthesis -> SyntaxError (parenthesis never closed)
#   4. Whitespace around the = operator (Python doesn't care, but recommended for readability)
#   5. Writing two expressions on the same line -> error (one expression per line)

user_prompt = "Enter a todo: "
todo1 = input(user_prompt)
todo2 = input(user_prompt)
todo3 = input(user_prompt)

todos = [todo1, todo2, todo3]
print(todos)
