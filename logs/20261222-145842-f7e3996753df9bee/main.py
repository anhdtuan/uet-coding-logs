import ast
nested = ast.literal_eval(input())
print([item for sublist in nested for item in sublist])