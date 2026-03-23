import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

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

    for _ in range(20):
        response = client.models.generate_content(model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        function_results = []

        if response.usage_metadata is None:
            raise RuntimeError("Usage metadata is missing from the response. Cannot retrieve token counts.")
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        if response.function_calls:
            print("Function Calls:")
            for call in response.function_calls:
                function_call_result = call_function(call, args.verbose)
                if not function_call_result.parts:
                    raise Exception("Function call result is empty. Expected at least one part in the response.")
                if function_call_result.parts[0].function_response is None:
                    raise Exception("Function response is missing in the function call result. Expected a function response in the first part.")
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("Function response is empty in the function call result. Expected a response in the function response.")
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                function_call_response = function_call_result.parts[0].function_response.response
                result_text = function_call_response.get("result")
                error_text = function_call_response.get("error")
                if result_text is not None:
                    print(result_text)
                elif error_text is not None:
                    print(error_text)
            messages.append(types.Content(role="user", parts=function_results))
        if not response.function_calls:
            print("Response:")
            print(response.text)
            break
    else:
        print("Reached maximum number of iterations without a final response.")
        exit(1)

if __name__ == "__main__":
    main()
