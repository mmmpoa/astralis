import os
def lex(fl: str):
    script_dir = os.path.dirname(__file__)  # folder where lexer.py lives
    file_path = os.path.join(script_dir, fl)    
    with open(file_path, "r") as f:
        data = f.read()
        print(data)


lex()