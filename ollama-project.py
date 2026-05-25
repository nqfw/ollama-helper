import json
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

with open(r"C:\Users\lenovo\OneDrive\Desktop\ollama\ollama.json", "r") as f: # update path to be dynamic and not hard coded
    data = json.load(f)

llm = ChatOllama(model="deepseek-r1:8b")
print("Agent is thinking...")

# grab specific user_id within the json file -> pass to LLM model

try:
    user = input("Enter user ID (e.g., user_104): ")
    students = data.get("students", [])
    user_data = next((s for s in students if s.get("user_id") == user.lower()), None)
    
    if user_data:
        print(f"User {user} found. Processing...")
    else:
        print(f"User {user} not found. Please check the ID and try again.")

except Exception as e:
    print(f"An error occurred: {e}") 
    exit()  

# now that our user has been found, we can gather data related to the user and pass it to the LLM for guidance.
if user_data:

    print("Data for user:", user_data) # this is mainly used for reference, can be polished later to only show summary points.

    system_instruction = '''

    IMPORTANT: If the question is unrelated to the student's career or education goals, politely redirect the conversation back to those topics.

    You are an expert career and education consultant. 
    You are responsible for analyzing student data and providing actionable 
    guidance to help them reach their goals. Always be professional, concise, and encouraging.
    Be concise with responses, and provide actionable advice. Avoid unnecessary details and focus on clear, practical recommendations.
    
    '''

    while True:
        print("="*50)
        print("Enter a new query or type 'exit' to quit:")
        query = input("> ")
        
        if query.lower() == 'exit':
            print("Exiting the program. Goodbye!")
            break

        messages = [
            SystemMessage(content=system_instruction), #sys prompt
            HumanMessage(content=r"{query}" + f"User: {user}, Data: {user_data}") # human prompt for invoking model + query submitted by user.
        ]

        print("Agent is thinking...")
        response = llm.invoke(messages)
        print(response.content.encode('utf-8', 'replace').decode('utf-8'))



