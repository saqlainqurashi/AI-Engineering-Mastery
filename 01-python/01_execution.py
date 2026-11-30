import sys
import platform
import tokenize
import io

source_code = "result = 10 + 20"

#How python tokenizes the source code
tokens = tokenize.generate_tokens(
    io.StringIO(source_code).readline
)

for token in tokens:
    print(tokenize.tok_name[token.type], token.string)

print("Implementation:", platform.python_implementation())
print("Python version:", platform.python_version())
print("Executable:", sys.executable)
print("Platform:", platform.system())
print("Architecture:", platform.machine())
print("Version information:", sys.version_info)