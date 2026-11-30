import json
from openai import OpenAI
client = OpenAI()
MODEL = "gpt-4.1-mini"
def calculate_average(numbers):
    return sum(numbers) / len(numbers)

TOOLS=[{
    "type":"function",
    "function":{
        "name":"calculate_average",
        "description":"Calculat the average of numbers",
        "parameters":{
            "type":"object",
            "properties":{
                "numbers":{
                    "type":"array",
                    "items":{"type":"number"}
                }
            },
            "required":["numbers"]
        }
    }
}]



messages=[{
    "role":"user",
    "content":"Average of 120,135,150 and 160?"
}]





response=client.chat.completions.create(
    model=MODEL,
    messages=messages,
    tools=TOOLS
)


message=response.choices[0].message
# this etracts the message from OpenAI and make the first choice

if message.tool_calls:
    call=message.tool_calls[0]
    # call stores the request and message.tool_calls contains the tool requests
    print("Tool name", call.function.name)
    print("Arguments", call.function.arguments)

    args=json.load(call.function.arguments)

    result=calculate_average(**args)
    print("Tool result:", result)
    messages.append(message.model_dump(exclude_none=True))

    messages.append({
        "role":"tool",
        "tool_call_id":call.id,
        "content":json.dumps({"average":result})
    })

    final=client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=TOOLS
    )
    print("Final Answer")
    print(final.choice[0].message.content)
else:
    print(message.content)


