from functions.run_python_file import run_python_file

print("Result for calculator usage instructions:")
print(run_python_file("calculator", "main.py"))

print("Result for 'main.py' file with arguments:")
print(run_python_file("calculator", "main.py", ["3+5"]))

print("Result for 'tests.py' file:")
print(run_python_file("calculator", "tests.py"))

print("Result for '../main.py' file:")
print(run_python_file("calculator", "../main.py"))

print("Result for non-existent file:")
print(run_python_file("calculator", "nonexistent.py"))

print("Result for non-Python file:")
print(run_python_file("calculator", "lorem.txt"))