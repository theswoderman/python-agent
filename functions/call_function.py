import os
from google.genai import types
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_file import write_file

def call_function(function_call_part, verbose=False):
     working_directory = "./calculator"
     function_call_part.args["working_directory"] = working_directory
     function_name = function_call_part.name
     if verbose==True:
          print(f"Calling function: {function_call_part.name}({function_call_part.args})")
     else:
          print(f" - Calling function: {function_call_part.name}")
     if function_call_part.name == "get_files_info":
          result = get_files_info(**function_call_part.args)
     else:
          if function_call_part.name == "get_file_content":
               result = get_file_content(**function_call_part.args)
          else:
               if function_call_part.name == "run_python_file":
                    result = run_python_file(**function_call_part.args)
               else:
                    if function_call_part.name == "write_file":
                         result = write_file(**function_call_part.args)
                    else:
                         return types.Content(
                              role="tool",
                              parts=[
                                   types.Part.from_function_response(
                                        name=function_name,
                                        response={"error": f"Unknown function: {function_name}"},
                                   )
                              ],
                              )
     return types.Content(
          role="tool",
          parts=[
               types.Part.from_function_response(
                    name=function_name,
                    response={"result": result},
               )
          ],
)