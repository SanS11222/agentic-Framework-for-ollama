import datetime
#tool Functions
Model = "agha:latest"
def get_current_time():
    #Gets Current Time
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def retrieve_past_conversation_logs():

    try:
        with open("Conversation_Summaries.json","r") as file:
            return file.read().strip()

    except IOError:
        return "File not Found"


    
    


#Schema Defination For Ollama
time_tool = {
    'type': 'function',
    'function': {
        'name': 'get_current_time',
        'description': 'Get the current local system date and time',
        'parameters': {
            'type': 'object',
            'properties': {},
            'required': [],
        },
    },
}

Past_Memory_Retrieval_Tool = {
    'type': 'function',
    'function': {
        'name':'retrieve_past_conversation_logs',
        'description': 'Retrieve long-term memory logs from past days ONLY when explicitly requested. Takes NO arguments or parameters',
        'parameters':{
            'type': 'object',
            'properties': {},
            'required': [],
        },
    },
}

tool_options = [time_tool,Past_Memory_Retrieval_Tool]


#Central Tool Calling

def Tool_Selection(tool_name):
    if tool_name == "get_current_time":
        return get_current_time()
    elif tool_name == "retrieve_past_conversation_logs":
        return retrieve_past_conversation_logs()
    else:
        return "tool not found"