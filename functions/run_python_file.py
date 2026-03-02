import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a Python file at a specified path relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments to pass to the Python file.",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=None):
    try:
        work_abs_path = os.path.abspath(working_directory)
        target_file = os.path.join(work_abs_path, file_path)
        target_file = os.path.normpath(target_file)

        if work_abs_path != os.path.commonpath([work_abs_path, target_file]):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(target_file):
            return f'Error: "{file_path}" does not exist'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" is not a file'

        if not target_file.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]
        if args:
            command.extend(args)
        
        sub = subprocess.run(command, capture_output=True, text=True, timeout=30)

        output = ""

        if sub.returncode != 0:
            output += f"Error: Failed to execute '{file_path}'.\nProcess exited with code {sub.returncode}\n"
        
        if not sub.stdout and not sub.stderr:
            output += f"No output was produced.\n"

        if sub.stderr:
            output += f"STDERR: {sub.stderr}\n"

        if sub.stdout:
            output += f"STDOUT:{sub.stdout}"
        
        return output

    except Exception as e:
        return f"Error: executing Python file: {str(e)}"