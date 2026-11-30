{
    "name": "calculate_average",  #name of the fucntion
    "description": "Calculate the average of a list of numbers.", # explains what the function does
    "parameters": {
        "type": "object",       # this defines the input that function is willing to take object containing key-value pairs
        "properties": {         #defines the input fields
            "numbers": {        # name of the input field given by user
                "type": "array", # input type of list
                "items": { "type": "number" },  #it tells that every element must be a number
            }
        },
        "required": ["numbers"]      #this shows that input field with the name "numbers" is required
    }
}