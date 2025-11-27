from langchain_core.prompts import PromptTemplate
from groq import Groq
from app.config import get_groq_client
from pathlib import Path                       #It handles file and folder paths

client = get_groq_client()

def load_prompt_template():
    path = Path(__file__).parent / "prompts" / "chatbot_prompt.txt"
    return path.read_text()

def run_chatbot(user_message: str):                                    #Defines a function that takes a user message and returns the chatbot’s response.
    template_text = load_prompt_template()                             #Load the template from file
    prompt_template = PromptTemplate.from_template(template_text)      #Creates a PromptTemplate object

    final_prompt = prompt_template.format(user_message=user_message)   #Fills in {user_message} in the template with the actual user message. 
    
    response = client.chat.completions.create(                        #Send to Groq LLM
        model="llama3-8b-8192",
        messages=[
            {"role": "user", "content": final_prompt}
        ],
        stream=False  ## Whether to stream the reply or get it all at once

    )
    #  Return only the text of the LLM’s reply (trimmed of whitespace)
    return response.choices[0].message.content.strip()
