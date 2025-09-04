import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from prompts import system_prompt
from call_function import available_functions


def get_prompt():
    if len(sys.argv) <= 1:
        # print("Missing prompt")
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I build a calculator app?"')
        sys.exit(1)
    elif len(sys.argv) >= 3 and sys.argv[2] == "--verbose":
        return sys.argv[1], True
    else:
        return sys.argv[1], False


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)
    # print("Hello from ai-agent!")
    # print("API key loaded?", bool(api_key))

    prompt_text, verbose = get_prompt()

    # print(prompt_text)
    # print(sys.argv)

    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt_text)]),
    ]
    config = types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt,
    )

    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=config,
    )

    if verbose:
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)

    if not response.function_calls:
        return response.text

    for function_call_part in response.function_calls:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    # stop here: don't print response.text if it's a function call
    return
    # if not response.function_calls:
    #     return response.text
    #
    # for function_call_part in response.function_calls:
    #     print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    #
    # print("Response:")
    # print(response.text)


if __name__ == "__main__":
    main()
