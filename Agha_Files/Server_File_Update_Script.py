import paramiko
from scp import SCPClient  
import time
from Credentials import server_Home_IP,server_Password,server_Username

SERVER_IP = server_Home_IP
USERNAME = server_Username
PASSWORD = server_Password

# Files to upload
FILES_TO_SYNC = ["Hyppocampus.py", "Tools.py"]
REMOTE_PATH = "./"

def upload_files():
    print("Connecting to server...")
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(SERVER_IP, username=USERNAME, password=PASSWORD)
    channel = ssh.invoke_shell()
    transport = ssh.get_transport()
    if transport == None:
        print("transport error")
    else:
        with SCPClient(transport) as scp:
            for file in FILES_TO_SYNC:
                print(f"Uploading {file} -> {REMOTE_PATH}...")
                scp.put(file, remote_path=REMOTE_PATH)
                time.sleep(.5)
                stin,stout,sterr = ssh.exec_command(f"echo {PASSWORD} | sudo -S mv {file} '/nextcloud-server/AI_Files'")
                stout.channel.recv_exit_status()

    ssh.close()
    print("All files updated successfully on server!")

if __name__ == "__main__":
    upload_files()

