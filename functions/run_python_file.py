import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs a python file function, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file that will be run, relative to the working directory. If not provided, don't execute anything.",
            ),
            "args": types.Schema(
                 type=types.Type.STRING,
                 description="additional arguments to pass to the python file's function."
            )
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
     working_directory_path = os.path.abspath(working_directory)
     path = os.path.abspath(os.path.join(working_directory,file_path))
     if not path.startswith(working_directory_path):
          return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
     if not os.path.exists(path):
          return f'Error: File "{file_path}" not found.'
     if not path.endswith(".py"):
          return f'Error: "{file_path}" is not a Python file.'
     else:
          try:
               process_output = subprocess.run(["python", path] + args,cwd=working_directory_path,timeout=30,capture_output=True)
               if process_output.check_returncode != 0:
                    return f"STDOUT: {process_output.stdout}\nSTDERR: {process_output.stderr}\nProcess exited with code {process_output.check_returncode}"
               if not process_output:
                    return "No Output produced"
               else:
                    return f"STDOUT: {process_output.stdout}\nSTDERR: {process_output.stderr}"
          except Exception as e:
               return f"Error: executing Python file: {file_path}, Args: {args} Exception: {e}"
     