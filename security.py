def is_safe_code(code, language):
    blocked_common = [
        "system(",
        "fork(",
        "exec",
        "__import__",
        "subprocess"
    ]

    blocked_python = [
        "import os",
        "import sys",
        "open(",
        "eval(",
        "while True"
    ]

    blocked_cpp = [
        "#include <unistd.h>",
        "system(",
        "fork("
    ]

    blocked_java = [
        "Runtime.getRuntime",
        "ProcessBuilder",
        "System.exit"
    ]

    for word in blocked_common:
        if word in code:
            return False

    if language == "python":
        return not any(w in code for w in blocked_python)

    if language == "cpp":
        return not any(w in code for w in blocked_cpp)

    if language == "java":
        return not any(w in code for w in blocked_java)

    return True
