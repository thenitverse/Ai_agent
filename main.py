import os
import argparse
import sys
import time
from google import genai
from google.genai import types
from dotenv import load_dotenv
from prompts import system_prompt
from functions.call_functions import available_functions
from functions.call_functions import call_function

def main():
    load_dotenv()
    
    parser = argparse.ArgumentParser(description="gemini")
    parser.add_argument("user_prompt", type=str, help="contents")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    
    args = parser.parse_args()
    

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
  

    api_key = os.environ.get("GEMINI_API_KEY")
    
    if api_key is None:
        raise RuntimeError("key not found")
    
    client = genai.Client(api_key=api_key)
    for _ in range(20):
        try:
            response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents = messages,config=types.GenerateContentConfig(tools = [available_functions],system_instruction=system_prompt,temperature = 0),)
        except Exception as e:
            print(f"Error in generate_content: {type(e).__name__}: {e}")
            time.sleep(60)
            continue
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
            
            
            
        metadata = response.usage_metadata
        if metadata is None:
            raise RuntimeError("no data found.")
        if args.verbose is True:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {metadata.prompt_token_count}")
            print(f"Response tokens: {metadata.candidates_token_count}")
        if response.function_calls:
           
            function_results = []
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose=args.verbose)
                
                if not function_call_result.parts:
                    raise Exception("...")
                if function_call_result.parts[0].function_response is None:
                    raise Exception("...")
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("...")
                
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                function_results.append(function_call_result.parts[0])                      # 3. collect

            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(response.text)
            break
    else:
        print("Max iterations reached without a final response.")
        sys.exit(1)  
    
    
 
    


if __name__ == "__main__":
    main()