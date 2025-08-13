function_schemas = [
    {
        "name": "get_current_datetime",
        "description": "Returns the current date and time as a string.",
        "parameters": {
            "type": "object",
            "properties": {}
        }
    },
    {
        "name": "calculator",
        "description": "Performs calculation based on the operation (add, subtract, multiply, divide).",
        "parameters": {
            "type": "object",
            "properties": {
                "operation": {
                    "type": "string",
                    "enum": ["add", "subtract", "multiply", "divide"]
                },
                "a": {"type": "number"},
                "b": {"type": "number"}
            },
            "required": ["operation", "a", "b"]
        }
    },
     {
        "name": "get_weather",
        "description": "Fetches the current weather for a given city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "City to get the weather for (e.g., 'Berlin')."
                }
            },
            "required": ["city"]
        }
    }
]
