import json
import openai
import config

from utils.functions import get_current_datetime, calculator, get_weather
from utils.schemas import function_schemas

function_map = {
    "get_current_datetime": get_current_datetime,
    "calculator": calculator,
    "get_weather": get_weather
}

def chat(messages, context=None):   
    if context:
        if messages[-1]["role"] == "user":
            messages[-1]["content"] += f"\n\nContext:\n{context}"

    response = openai.ChatCompletion.create(
        model=config.OPENAI_MODEL,
        messages=messages,
        functions=function_schemas,
        function_call="auto",
        temperature=config.TEMPERATURE,
        max_tokens=config.MAX_TOKENS,
        top_p=config.TOP_P,
        frequency_penalty=config.FREQUENCY_PENALTY,
        presence_penalty=config.PRESENCE_PENALTY,
        stop=config.STOP,
    )
    message = response['choices'][0]['message']

    if message.get("function_call"):
        fn_name = message["function_call"]["name"]
        args_json = message["function_call"]["arguments"]
        args = json.loads(args_json)
        result = function_map[fn_name](**args)
        #print(f"[Function call] {fn_name}({args}) => {result}")

        messages.append({
            "role": "function",
            "name": fn_name,
            "content": str(result)
        })
 
        response = openai.ChatCompletion.create(
            model=config.OPENAI_MODEL,
            messages=messages,
            functions=function_schemas
        )
        assistant_message = response['choices'][0]['message']['content']
        print(f"Assistant: {assistant_message}")
        messages.append({"role": "assistant", "content": assistant_message})
    else:
        print(f"Assistant: {message['content']}")
        messages.append({"role": "assistant", "content": message['content']})

    return messages