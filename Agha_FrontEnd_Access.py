import sys
import requests
from Credentials_Example import server_url_chat, server_url_EndSession, access_api

SERVER_URL = server_url_chat
Server_URL_SESSION_END = server_url_EndSession
HEADERS = {
    "Authorization": f"Bearer {access_api}",
    "Content-Type": "application/json"
}

def chat_with_agha():
    print("========= Connected to Agha (Streaming HTTP API) =============")
    
    while True:
        try:
            user_input = input("\nYou: ")
            print()
            if not user_input.strip():
                continue
                
            if user_input.strip().lower() in ["goodbye agha", "okay agha goodbye", "exit", "quit"]:
                print("\nDisconnecting...")
                res = requests.post(Server_URL_SESSION_END, headers=HEADERS, timeout=500)
                if res.status_code == 200:
                    print("Agha: Session summarized and memory archived. Goodbye!")
                else:
                    print(f"Error ending session: {res.text}")
                break

            payload = {
                "user_input": user_input,
            }

            print("Agha: ", end="", flush=True)
            
            # Send HTTP POST request with stream=True enabled
            response = requests.post(
                SERVER_URL, 
                headers=HEADERS, 
                json=payload,
                stream=True, 
                timeout=300
            )

            if response.status_code == 401:
                print("\n[Error 401] Unauthorized: Bearer Token mismatch.")
                break
            elif response.status_code != 200:
                print(f"\n[Error {response.status_code}] Server issue: {response.text}")
                continue
            # Directly iterate over the streaming text chunks from the backend
            for chunk in response.iter_content(chunk_size=None, decode_unicode=True):
                if chunk:
                    print(chunk, end="", flush=True)
            
            print() # Print a final newline when the stream finishes

        except KeyboardInterrupt:
            print("\nSession interrupted.")
            break
        except Exception as e:
            print(f"\n[Connection Error]: {e}")

    print("============= Agha Left The Chat ================")

if __name__ == "__main__":
    chat_with_agha()