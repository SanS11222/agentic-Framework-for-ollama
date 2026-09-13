import ollama
import json
import datetime
import os
from Agha_Files.Tools import tool_options,Tool_Selection


# Chat Summarize Function: This functions gives the whole chat to agha and tells him to summarize the chat in a way that he is explaining to himself then deletes the Chat history.
def Chat_Summarize():
    Chat = []
    #basically the summarize commad the summarize chat function give to agha 
    Summarize_Commands ={
    "role" : "user",
    "content" : "Summarize this entire chat session so you can recall key context in future conversations."
    }
    with open("Chat_History.json","a") as Chat_History:
        Chat_History.write(json.dumps(Summarize_Commands)+ "\n")
        
    with open("Chat_History.json","r") as Chat_History:
        for line in Chat_History:
            if line.strip():
                Chat.append(json.loads(line))

    summary = ollama.chat(model="agha:latest",messages=Chat)

    with open("Conversation_Summaries.json","a") as Convo_Summary:
        Convo_Summary.write(str(datetime.datetime.now()) + "\n")

    with open("Conversation_Summaries.json","a") as Convo_Summary:
            Convo_Summary.write(json.dumps(summary.message.content) + "\n")

    os.remove("Chat_History.json")
#This is where the Chat code starts
print("===========================================================================================")
print("                                 SESSION START                                             ")
print("===========================================================================================")
#Boolean that basically runs the while loop
isFinished = False
#Contains the user Data,question and the time the question was asked. later maybe add user identification.
User_Dict ={
    "role" : "user",
    "content": "querie",
            }

while isFinished==False:
    messages =[]
    tool_req_msg = ""
    tool_res_msg = ""
    #Takes user imput and puts it in the usr dictionary so that it can be appended to chat history
    user_input = input("You: ")
    User_Dict["content"] = user_input
    with open("Chat_History.json","a") as Chat_History:
        Chat_History.write(json.dumps(User_Dict)+ "\n")

    #Safe rail for stopping agha from using tools if the user didnt ask for them
    if any(kw in user_input.lower() for kw in ["time", "date", "remember", "recall", "previous", "past"]):
        tools = tool_options
    else:
        tools = []

        
    #this part is wierd, so the chat history.json file gets dumped in to a dictionar which gets dumped to a list which gets send to agha
    with open("Chat_History.json","r") as Chat_History:
        for line in Chat_History:
            if line.strip():
                messages.append(json.loads(line))
    #Agha's Ability to use tools start here
    response= ollama.chat(model="agha:latest", messages=messages, tools=tools)
    if response.message.tool_calls:
        for tool in response.message.tool_calls:
            tool_output = Tool_Selection(tool.function.name)
            if tool_output == "tool not found":
                # If the tool doesn't exist, tell the model to respond conversationally
                messages.append(response.message)
                messages.append({
                'role': 'user',
                'content': f"You tried to call {response.message.tool_calls}, but that tool is not available. Please answer directly using text."
                })
            else:

                tool_req_msg = response.message.model_dump()
                tool_res_msg = {"role": "tool", "content": tool_output}

                messages.append(tool_req_msg)
                messages.append(tool_res_msg)
        #This is where the code for the ability ends jic i get confused later on
            with open("Chat_History.json", "a") as Chat_History:
                Chat_History.write(json.dumps(tool_req_msg) + "\n")
                Chat_History.write(json.dumps(tool_res_msg) + "\n")

        #this is where the final response with tool use
        response = ollama.chat(model="agha:latest", messages=messages, stream=True)
    else:
    # This is for the final response if no tool was used
        response = ollama.chat(model="agha:latest", messages=messages, stream=True)
    # This part just prints agha's reponse and appends the response to the dictionary
    print("Agha: ", end="", flush=True)
    full_response = ""
    for chunk in response:
        token = chunk.message.content or ""
        print(token,end="",flush=True)
        full_response += token
    print()

    
    assist_Dic = {
        "role" : "assistant",
        "content" : full_response,
    }
    with open("Chat_History.json","a") as Chat_History:
        Chat_History.write(json.dumps(assist_Dic)+ "\n")
        
    if user_input.lower()=="okay agha goodbye" or user_input.lower()=="goodbye agha":
        isFinished=True
        print("==========================================================================")
        print("                              Session Ended                               ")
        print("==========================================================================")
        Chat_Summarize()








