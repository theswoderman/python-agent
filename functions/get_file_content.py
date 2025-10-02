import os
from functions.config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the contents of a given file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to return contents from, relative to the working directory. If not provided, don't execute anything.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
     working_directory_path = os.path.abspath(working_directory)
     path = os.path.abspath(os.path.join(working_directory,file_path))
     if not path.startswith(working_directory_path):
          return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
     if not os.path.isfile(path):
          return f'Error: File not found or is not a regular file: "{file_path}"'
     try:
          with open(path, "r") as f:
               file_content_string = f.read(MAX_CHARS)
     except:
          return f'Error: Could not read file at {path}'
     return file_content_string
     