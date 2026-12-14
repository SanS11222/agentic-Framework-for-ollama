import datetime
from UserDB import Add_User,Update_User_Desc,Fetch_User
from ChromaDB_Memory_Longterm import Make_Longterm_Memory,Retrieve_Longterm_Memory
import json
#tool Functions
Model = "agha:latest"
def get_current_time():
    #Gets Current Time
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


#Schema Defination For Ollama

retrieve_Longterm_Memory = {
        'type': 'function',
        'function': {
        'name': 'Retrieve_Longterm_Memory',
        'description': (
            """Searches the Agha_Memories ChromaDB collection to retrieve relevant historical 
               context and past decisions based on a semantic query."""
        ),
        'parameters': {
            'type': 'object',
            'properties': {
                'user_Query': {
                    'type': 'string',
                    'description': 'Search Up what the user is talking about in your memory',
                },
            },
            'required': ['user_Query'],
        },
    },

}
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


add_user_tool = {
    'type': 'function',
    'function': {
        'name': 'Add_User',
        'description': (
            'Add a brand new person to the identity database. Only use this when the '
            'person does NOT already exist in the database. If the person already '
            'exists, use Update_User_Desc instead to add a new fact about them — '
            'do not call Add_User again for someone already known.'
        ),
        'parameters': {
            'type': 'object',
            'properties': {
                'User_Name': {
                    'type': 'string',
                    'description': 'The person\'s name.',
                },
                'User_Description': {
                    'type': 'string',
                    'description': (
                        'A single stated fact about this person, in their own words '
                        'or as close to verbatim as possible — not a paraphrase or '
                        'inference. Example: "told agha he loves him".'
                    ),
                },
            },
            'required': ['User_Name', 'User_Description'],
        },
    },
}

fetch_user_tool = {
    'type': 'function',
    'function': {
        'name': 'Fetch_User',
        'description': (
            'Look up everything currently known about a specific person by name. '
            'Use this whenever you need to recall who someone is or what has been '
            'said about them before responding.'
        ),
        'parameters': {
            'type': 'object',
            'properties': {
                'User_Name': {
                    'type': 'string',
                    'description': 'The person\'s name to look up.',
                },
            },
            'required': ['User_Name'],
        },
    },
}

update_user_desc_tool = {
    'type': 'function',
    'function': {
        'name': 'Update_User_Desc',
        'description': (
            'Add a new fact about a person who already exists in the identity '
            'database. Only use this for people who are already known — if the '
            'person is new, use Add_User instead. Each fact should be a single, '
            'concise, stated piece of information, not a summary or a merged '
            'combination of multiple facts.'
        ),
        'parameters': {
            'type': 'object',
            'properties': {
                'User_Name': {
                    'type': 'string',
                    'description': 'The existing person\'s name.',
                },
                'Updated_Desc': {
                    'type': 'string',
                    'description': (
                        'The new fact to add about this person, stated as plainly '
                        'and verbatim as possible.'
                    ),
                },
            },
            'required': ['User_Name', 'Updated_Desc'],
        },
    },
}

make_longterm_memory = {
    "type" : "function",
    "function":{
        "name": "Make_Longterm_Memory",
        "description": (
            'Persists session summaries, decisions, past project events, '
            'or procedural logs into the ChromaDB vector memory store for long-term semantic retrieval. '
            'Keep memory_text clean, concise, and focused strictly on historical context or event facts.'
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "Point_Sum":{
                    "type":"string",
                    "description":(
                        'A clear, dense summary string describing the event, past conversation details, '
                        'or session milestone to be embedded and saved.'
                    )
                },
                "category": {
                    "type": "string",
                    "description": "The general TECHNICAL DOMAIN or skill type. Must be broad and reusable across multiple builds. Examples: 'game_dev', 'ai_dev', 'sysadmin', 'hardware', 'personal'."
                },
                "project": {
                    "type": "string",
                    "description": "The specific WORKSPACE, REPOSITORY, or named build target. Use 'general' if no specific project applies. Examples: 'Agha', 'Horror_Game', 'Honda_70', 'Home_Server'."
                },
                "session_id": {
                    "type": "string",
                    "description": "The exact active session ID string copied directly from your system prompt (e.g., 'sess_20260923_014239'). Do not invent a fake ID."
                }
            },
            "required": ['Point_Sum','category','project','session_id'],
        },
    },
}

tool_options = [time_tool,add_user_tool,fetch_user_tool,update_user_desc_tool,retrieve_Longterm_Memory]

def Longterm_Mem_Maker(tool_args=None):
    if tool_args is None:
        tool_args = {}
    elif isinstance(tool_args, str):
        tool_args = json.loads(tool_args)
    return Make_Longterm_Memory(
        Point_Sum=tool_args.get("Point_Sum",""),
        category=tool_args.get("category",""),
        project=tool_args.get("project",""),
        session_id=tool_args.get("session_id","")
    )

# Central Tool Calling with Argument Handling
def Tool_Selection(tool_name, tool_args=None):

    if tool_args is None:
        tool_args = {}

    if tool_name == "get_current_time":
        return get_current_time()
    
    elif tool_name == "Add_User":
        return Add_User(
            User_Name=tool_args.get("User_Name", ""),
            User_Description=tool_args.get("User_Description", "")
        )
        
    elif tool_name == "Fetch_User":
        return Fetch_User(
            User_Name=tool_args.get("User_Name", "")
        )
        
    elif tool_name == "Update_User_Desc":
        return Update_User_Desc(
            User_Name=tool_args.get("User_Name", ""),
            Updated_Desc=tool_args.get("Updated_Desc", "")
        )
    elif tool_name == "Retrieve_Longterm_Memory":
        
        return Retrieve_Longterm_Memory(
            user_Query= tool_args.get("user_Query", "")
        )
        
    else:
        return "tool not found"