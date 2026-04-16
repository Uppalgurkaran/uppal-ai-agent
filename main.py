import os
from prompt import system_prompt as prompt 
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import available_functions, call_function
import sys

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("API not connected")
    
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(prog="Gemini-AI-Agent",description="This chatbot answer your questions",epilog="YOHOHOHOHO")
    parser.add_argument("user_prompt",type=str,help="User Prompt")
    parser.add_argument("--verbose", action="store_true",help="Enable verbose output")
 
    args = parser.parse_args()

    messages = [types.Content(role="user",parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        response = client.models.generate_content(
            model = "gemini-2.5-flash" , contents = messages,
            config=types.GenerateContentConfig(tools=[available_functions],system_instruction=prompt),
        )
        
        # Candidate Property
        model_responses = response.candidates
        if model_responses != []:
            for model_answer in model_responses:
                messages.append(model_answer.content)


        usage = response.usage_metadata
        
        if not response.usage_metadata:
            raise RuntimeError("Gemini API response appears to be malformed")
        
        if not response.function_calls:
            print(f"User prompt:{response.text}\nPrompt tokens: {usage.prompt_token_count}\nResponse tokens: {usage.candidates_token_count}")
            return
        
        else:
            function_response = []
            for function_call in response.function_calls:
                result = call_function(function_call, args.verbose)
                if result.parts == []:
                    raise Exception("Error")
                if result.parts[0].function_response is None:
                    raise Exception("Error")
                if result.parts[0].function_response.response is None:
                    raise Exception("error")
                if args.verbose is True:
                    print(f"-> {result.parts[0].function_response.response}")
                function_response.append(result.parts[0])
            messages.append(types.Content(role="user", parts=function_response))

    sys.exit("Max iterations reached without a final response") 

if __name__ == "__main__":
    main()
