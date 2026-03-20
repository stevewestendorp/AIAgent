import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions

def main():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY not found in environment variables. Please set it in the .env file.")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Generate content with GEMINI API")
    parser.add_argument("user_prompt", type=str, help="The user's prompt for the AI model")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    response = client.models.generate_content(model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))

    if response.usage_metadata is None:
      raise RuntimeError("Usage metadata is missing from the response. Cannot retrieve token counts.")
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    if response.function_calls:
        print("Function Calls:")
        for call in response.function_calls:
            print(f"Calling function: {call.name}({call.args})")
    if not response.function_calls:
        print("Response:")
        print(response.text)

if __name__ == "__main__":
    main()
