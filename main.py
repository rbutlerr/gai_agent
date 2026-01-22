import os, argparse, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.call_function import available_functions, call_function
from prompts import system_prompt

def load_api():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API Key Not Found")
    return genai.Client(api_key=api_key)

def verbose_output(prompt, response):
    print(f"User prompt: {prompt}") 
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    return 


def main():
    
    parser = argparse.ArgumentParser(description="Agent")
    parser.add_argument("user_prompt", type=str, help="User input")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    client = load_api()


    for _ in range(20):
        response = client.models.generate_content(
                model = "gemini-2.5-flash",
                contents = messages,
                config = types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt,
                    temperature=0
                )
        )

        if response.usage_metadata == None:
            raise RuntimeError("API Request Failed")



        if response.candidates:
            for model_response in response.candidates:
                messages.append(model_response)


        if args.verbose:
            verbose_output(args.user_prompt, response)
        function_results = []
        if response.function_calls:
            for obj in response.function_calls:
                func_response = call_function(obj)
                if not func_response.parts:
                    raise Exception("function call returned invalid response")
                if func_response.parts[0].function_response is None:
                    raise Exception("function call returned invalid response")
                if func_response.parts[0].function_response.response is None:
                    raise Exception("function call returned no response")
                function_results.append(func_response.parts[0])
                if args.verbose:
                    print(f"-> {func_response.parts[0].function_response.response}")
            messages.append(func_response)
            
        else:
            print(f"Response: {response.text}")
            return
    sys.exit(1)



if __name__ == "__main__":
    main()
