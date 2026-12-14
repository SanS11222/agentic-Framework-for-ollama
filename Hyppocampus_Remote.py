import ollama
import json
import datetime
import os
from Tools import tool_options,Tool_Selection,Longterm_Mem_Maker,make_longterm_memory,Make_Longterm_Memory
from ChromaDB_Memory_Longterm import Retrieve_Longterm_Memory
import chromadb

Chat_History_List = []
# Chat Summarize Function: This functions gives the whole chat to agha and tells him to summarize the chat in a way that he is explaining to himself then deletes the Chat history.
def End_Chat_Summarize():
    Chat = []
    SESSION_ID = f"sess_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
    #basically the summarize commad the summarize chat function give to agha 
    Summarize_Commands ={
    "role" : "user",
    "content" : f"Condense this entire chat into a single paragraph of dense, shorthand notes. Capture all core topics and key decisions. Strip out filler, adjectives, and non-essential grammar to maximize data density per token. Save this via the Longterm_Mem_Maker tool call. Use This Chats Session ID for session ID: {SESSION_ID}."
    
    }


    with open("Chat_History.json","r") as Chat_History:
        for line in Chat_History:
            if line.strip():
                Chat.append(json.loads(line))

    Chat.append(Summarize_Commands) 

    summary = ollama.chat(model="agha:latest",messages=Chat,tools=[make_longterm_memory],think=False)
    print(summary)

    if summary.message.tool_calls:

        for tool in summary.message.tool_calls:
            args = tool.function.arguments
            if isinstance(args, str):
                args = json.loads(args)

            Make_Longterm_Memory(
            Point_Sum=args.get("Point_Sum",""),
            category=args.get("category",""),
            project=args.get("project",""),
            session_id=args.get("session_id","")
            )

    os.remove("Chat_History.json")

def Chat_Compressor(Messages_History):
    Chat = []
    Chat_length = len(Messages_History)
    #Check Chat Length
    if Chat_length > 6:
        Summarize_Commands ={
            "role" : "user",
            "content" : "Condense this entire chat into a single paragraph of dense, shorthand notes. Capture all core topics and key decisions. Strip out adjectives, and non-essential grammar to maximize data density per token.Explicitly distinguish actions taken by the User versus responses/tools handled by the Assistant (Agha). "
            
            }
        #Getting Chat Summary
        with open("Chat_History.json","r") as Chat_History:
            for line in Chat_History:
                if line.strip():
                    Chat.append(json.loads(line))

        Chat.append(Summarize_Commands) 
        summary = ollama.chat(model="agha:latest",messages=Chat, think=False)
        Compresion = {
            "role" : "system",
            "content": f"This is the Summary of What happened till now between you and the user: \n {summary.message.content}"
        }
        #Replacing prev chats With Chat Summary
        with open("Chat_History.json","w") as Chat_History:
            Chat_History.write(json.dumps(Compresion) + "\n")
        #clearing List
        return True



def Hyppocampus(User_Input:str):
    isCalled = False
    global Chat_History_List
    #This is where the Chat code starts
    print("===========================================================================================")
    print("                                 SESSION START                                             ")
    print("===========================================================================================")
    #Boolean that basically runs the while loop
    isFinished = False

    
    #Contains the user Data,question.
    User_Dict ={
    "role" : "user",
    "content": " ",
            }

    messages =[]
    tool_req_msg = ""
    tool_res_msg = ""
    #Takes user imput and puts it in the usr dictionary so that it can be appended to chat history
    user_input = f"you: {User_Input}"
    User_Dict["content"] = user_input
    #This peace of code is for deeper memory context but this is for more high end hardware, I have potato server :p
    relevent_User_inquirey_Data = Retrieve_Longterm_Memory(user_Query=User_Input)
    if "no relevent data found" not in relevent_User_inquirey_Data.lower():
        System_Bag = {
            "role": "system",
            "content": f"Relevant Long-term Memory Context:\n{relevent_User_inquirey_Data}"
        }
        #messages.append(System_Bag)
    with open("Chat_History.json","a") as Chat_History:
        Chat_History.write(json.dumps(User_Dict)+ "\n")

    #Safe rail for stopping agha from using tools if the user didnt ask for them
    if any(kw in user_input.lower() for kw in ["time", "date", "past", "user", "who", "add", "person", "database", "remember"]):
        tools = tool_options
    else:
        tools = []

        
    #this part is wierd, so the chat history.json file gets dumped in to  a list which gets send to agha
    with open("Chat_History.json","r") as Chat_History:
        for line in Chat_History:
            if line.strip():
                messages.append(json.loads(line))
    #Agha's Ability to use tools start here
    response= ollama.chat(model="agha:latest", messages=messages, tools=tools,think=False)
    if response.message.tool_calls:
        for tool in response.message.tool_calls:
            tool_output = Tool_Selection(tool.function.name,tool.function.arguments)
            if tool_output == "tool not found":
                # If the tool doesn't exist, tell the model to respond conversationally
                messages.append(response.message)
                messages.append({
                'role': 'system',
                'content': f"You tried to call {response.message.tool_calls}, but that tool is not available. Please answer directly using text."
                })
            else:

                tool_req_msg = response.message.model_dump()
                tool_res_msg = {"role": "tool", "content": tool_output}

                messages.append(tool_req_msg)
                messages.append(tool_res_msg)
                #This is where the code for the ability ends jic i get confused later on
                #with open("Chat_History.json", "a") as Chat_History:
                # Chat_History.write(json.dumps(tool_req_msg) + "\n")
                # Chat_History.write(json.dumps(tool_res_msg) + "\n")

        #this is where the final response with tool use
        response = ollama.chat(model="agha:latest", messages=messages, stream=True,think=False)
    else:
    # This is for the final response if no tool was used
        response = ollama.chat(model="agha:latest", messages=messages, stream=True,think=False)
    # This part just prints agha's reponse and appends the response to the dictionary
    print("Agha: ", end="", flush=True)
    full_response = ""
    for chunk in response:
        token = chunk.message.content or ""
        print(token,end="",flush=True)
        full_response += token
        yield token
    print()

    
    assist_Dic = {
        "role" : "assistant",
        "content" : full_response,
    }
    with open("Chat_History.json","a") as Chat_History:
        Chat_History.write(json.dumps(assist_Dic)+ "\n")
    Chat_History_List.append(messages)
    # This is actively causing bugs.
    #isCalled = Chat_Compressor(Chat_History_List)
    #if isCalled == True:
        #Chat_History_List = []
    if user_input.lower()=="okay agha goodbye" or user_input.lower()=="goodbye agha":
        isFinished=True
        print("==========================================================================")
        print("                              Session Ended                               ")
        print("==========================================================================")
        End_Chat_Summarize()



