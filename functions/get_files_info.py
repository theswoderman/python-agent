import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
     abs_working_directory_path = os.path.abspath(working_directory)
     try:
          path = os.path.abspath(os.path.join(working_directory,directory))
     except:
          return f'Error: could not construct full path for {directory}'
     if not path.startswith(abs_working_directory_path):
          return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
     if not os.path.isdir(path):
          return f'Error: "{directory}" is not a directory'
     path_contents_list = os.listdir(path)
     file_list = list(filter(lambda x: os.path.isfile(os.path.join(path,x)) and not x.startswith('__'),path_contents_list))
     file_list.sort()
     folder_list = list(filter(lambda x: os.path.isdir(os.path.join(path,x)) and not x.startswith('__'),path_contents_list))
     folder_list.sort()
     full_list = file_list + folder_list
     files_info = []
     for filename in full_list:
          file_size = os.path.getsize(os.path.join(path,filename))
          is_dir = os.path.isdir(os.path.join(path,filename))
          files_info.append(f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}")

     return "\n".join(files_info)  # ← This returns all files joined together