import sys
import ollama
import os
from google import genai
from dotenv import load_dotenv
import markdown


def getLogs(filename):
    s = ""
    
    if not os.path.exists(filename):
        print("Logs file not found")
        return ""

    with open(filename,'r') as f:
        s = f.read()

    return s


def getOllamaResponse(logs: str):
    print("Ollama local response::")
    res = ollama.chat(model="qwen2.5-coder:7b", messages=[
        {
            'role': 'user',
            'content': f"Answer in 100 words-  While buildig/ deploying this project , why is this failing, here are some logs that will help, now give me in json with two fields Likely Cause:... , Hints:... and Suggested fix:... that can help , all under 150-words , in plain points labelling hints and solutions explicitely: {logs}.",
        },
    ])
    # html = markdown.markdown(res.message.content)
    # print(html)
    print(res.message.content)

def getGeminiResponse(logs: str):
    print("Gemini response::")
    key = os.getenv('API_KEY')

    if not key:
        print("Missing API_KEY")
        return
    client = genai.Client(api_key=key);
    

    res = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        # contents = f"While buildig/ deploying this project , why is this failing, here are some logs that will help, now give me 2 hints and one solution that can help , all under 150-words , in plain points labelling hints and solutions explicitely: {logs}."
        contents=f"Answer in 100 words-  While buildig/ deploying this project , why is this failing, here are some logs that will help, now give me in json with two fields Likely Cause:... , Hints:... and Suggested fix:... that can help , all under 150-words , in plain points labelling hints and solutions explicitely: {logs}."
    )

    # html = markdown.markdown(res.text)
    # print(html)
    print(res.text)

def main():
    load_dotenv()
    n = len(sys.argv)

    print("Arguments passed:", n)
    print("First arg:" , sys.argv[0])
    print("Second arg:" , sys.argv[1])
    
    log = getLogs(sys.argv[1])

    if not log == "":
        getGeminiResponse(log)

if __name__ == "__main__":
    main()