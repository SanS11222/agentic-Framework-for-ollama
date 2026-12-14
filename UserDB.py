import json
import datetime



def Load_UserDB():
    info = []
    try:
        with open("User_DB.json","r") as file:
            for line in file:
                if line.strip():
                    info.append(json.loads(line))
        return info
    except (IOError,FileNotFoundError):
        return []





def Add_User(User_Name,User_Description):
    Identity_Skeleton ={
    "User":"",
    "User_Defination": [],
    "Last_Updated":""
    }
    if User_Exists(User_Name) == False:
        Identity_Skeleton["User"] = User_Name.lower()
        Identity_Skeleton["User_Defination"].append(User_Description.lower())
        Identity_Skeleton["Last_Updated"] = str(datetime.datetime.now())
        with open("User_DB.json","a") as file:
            file.write(json.dumps(Identity_Skeleton)+ "\n")
        return f"User {Identity_Skeleton.get("User")} is added"
    else:
        return "User Already Exists"


def User_Exists(User_Name):
    UserDB = Load_UserDB()
    for items in UserDB:
        if items["User"] == User_Name.lower():
            return True
            break
    return False



def Fetch_User(User_Name):
    UserDB = Load_UserDB()
    if UserDB is not None:
        for items in UserDB:
            if items["User"] == User_Name.lower():
                return f"Quried User is: {items.get("User")} || User Description is: {items.get("User_Defination")} "
                break
        return False
    else:
        return None


def Update_User_Desc(User_Name,Updated_Desc):
    UserDB = Load_UserDB()
    if UserDB is not None:
        for items in UserDB:
            if items["User"] == User_Name.lower():
                if Updated_Desc.lower() not in items["User_Defination"]:
                    items["User_Defination"].append(Updated_Desc.lower())
                    items["Last_Updated"] = str(datetime.datetime.now())
                    with open("User_DB.json","w") as file:
                        for item in UserDB:
                            file.write(json.dumps(item)+ "\n")
                    return "User defination updated"
                    break
                else:
                    return "Info is already in the UserDB"
        return False
    else:
        return None





