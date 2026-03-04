import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import MODEL, SYS_PROMPT, MAX_THINKING_DEPTH
from tools import TOOLS, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Error: GEMINI_API_KEY not found in environment variables.")
    client = genai.Client(api_key=api_key)
    config = types.GenerateContentConfig(tools=[TOOLS], system_instruction=SYS_PROMPT)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for depth in range(MAX_THINKING_DEPTH):
        response =client.models.generate_content(
            model= MODEL, 
            contents=messages,
            config=config,)
        
        if response.candidates:
            for candidate in response.candidates:
                if not candidate.content:
                    raise RuntimeError("Error: candidate content is None.")
                messages.append(candidate.content)

        if args.verbose == True:
            if response.usage_metadata == None:
                raise RuntimeError("Error: usage_metadata is None.")

            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        
        if response.function_calls:
            function_results = []
            for call in response.function_calls:
                call_response = call_function(call, verbose=args.verbose)
                if not call_response.parts:
                    raise RuntimeError("Error: call_response.parts is empty.")
                if not call_response.parts[0].function_response or not call_response.parts[0].function_response.response:
                    raise RuntimeError("Error: function result is empty.")
                function_results.append(call_response.parts[0])
                if args.verbose:
                    print(f"-> {call_response.parts[0].function_response.response}")
            messages.append(types.Content(role="tool", parts=function_results))
        else:
            print("Response:")
            print(response.text)
            break

if __name__ == "__main__":
    main()
