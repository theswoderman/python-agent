import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """
    if len(sys.argv) < 2:
        raise Exception("No prompt provided")
    
    messages = [
        types.Content(role="user", parts=[types.Part(text=sys.argv[1])])
    ]
    for i in range(20):
        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash-001",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions], system_instruction=system_prompt
                )
            )
            # python
            made_tool_call = False
            for candidate in response.candidates:
                messages.append(candidate.content)
                for part in candidate.content.parts:
                    if getattr(part, "function_call", None):
                        function_call_part = part.function_call
                        # optional: print the function name and args
                        # print(f" - Calling function: {function_call_part.name}")

                        tool_msg = call_function(function_call_part)
                        # Append the tool message directly
                        messages.append(tool_msg)
                        made_tool_call = True

                        if len(sys.argv) == 3:
                            print(f"-> {tool_msg.parts[0].function_response.response}")
            # After scanning all candidates/parts:
            if not made_tool_call:
                if response.text:
                    print(response.text)
                else:
                    print("no function call and no final text. Stopping")
                break

        except Exception as e:
            print(f"Error:{e}")
            break
    if len(sys.argv) <3:
        return
    else: 
        print(f"User prompt: {sys.argv[1]}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
