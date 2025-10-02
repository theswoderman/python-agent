import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="creates or updates a given file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to return contents from, relative to the working directory. If not provided, don't execute anything.",
            ),
            "content":types.Schema(
                 type=types.Type.STRING,
                 description="the content to be written in the file that is being created or updated"
            )
        },
    ),
)

def write_file(working_directory, file_path, content):
     working_directory_path = os.path.abspath(working_directory)
     path = os.path.abspath(os.path.join(working_directory,file_path))
     if not path.startswith(working_directory_path):
          return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

     if not os.path.exists(path):
          try:
               with open(path,"x") as file:
                    file.write(content)
                    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
          except:
               return f"Error: unable to create file"
          
     else:
          try:
               with open(path,"w") as file:
                    file.write(content)
                    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
          except:
               return f"Error: unable to update file"