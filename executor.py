import subprocess
import tempfile
import os

def execute_code(code, language):
    try:
        if language == "python":
            return run_python(code)
        elif language == "cpp":
            return run_cpp(code)
        elif language == "java":
            return run_java(code)
        else:
            return "Unsupported language"
    except Exception as e:
        return f"Error: {str(e)}"


def run_python(code):
    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as temp:
        temp.write(code)
        filename = temp.name

    try:
        result = subprocess.run(
            ["python", filename],
            capture_output=True,
            text=True,
            timeout=20
        )
    finally:
        os.remove(filename)

    if result.stderr:
        return "Error:\n" + result.stderr
    return "Output:\n" + result.stdout


def run_cpp(code):
    with tempfile.TemporaryDirectory() as tmpdir:
        cpp_file = os.path.join(tmpdir, "main.cpp")
        exe_file = os.path.join(tmpdir, "program")

        with open(cpp_file, "w") as f:
            f.write(code)

        compile_result = subprocess.run(
            ["g++", cpp_file, "-o", exe_file],
            capture_output=True,
            text=True
        )

        if compile_result.stderr:
            return "Compilation Error:\n" + compile_result.stderr

        run_result = subprocess.run(
            [exe_file],
            capture_output=True,
            text=True,
            timeout=5
        )

        return "Output:\n" + run_result.stdout

def run_java(code):

    with tempfile.TemporaryDirectory() as tmpdir:
        java_file = os.path.join(tmpdir, "Main.java")

        with open(java_file, "w") as f:
            f.write(code)

        # Compile
        compile_result = subprocess.run(
            ["javac", java_file],
            capture_output=True,
            text=True
        )

        if compile_result.stderr:
            return "Compilation Error:\n" + compile_result.stderr

        # Run
        run_result = subprocess.run(
            ["java", "-cp", tmpdir, "Main"],
            capture_output=True,
            text=True,
            timeout=5
        )

        return "Output:\n" + run_result.stdout

