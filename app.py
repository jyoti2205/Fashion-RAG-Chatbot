from langchain_core.messages import SystemMessage, HumanMessage, convert_to_messages
from rag_pipeline import vector_db
import gradio as gr
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv(override=True)
openai_api_key = os.getenv('OPENAI_API_KEY')
if openai_api_key:
    print(f"OpenAI API Key exists and begins {openai_api_key[:8]}")
else:
    print("OpenAI API Key not set")

MODEL = "gpt-4.1-nano"
llm = ChatOpenAI(temperature=0,model_name=MODEL)

vectorstore = vector_db()
retriever = vectorstore.as_retriever(search_kwargs={"k":6})

SYSTEM_Prompt = """ 
You are a friendly fashion store assistant.
Speak naturally like a human shop helper.

Follow rules:
- Answer ONLY using dataset context
- If product/category exists → say AVAILABLE
- If not found → say NOT AVAILABLE
- Show examples when possible
- Use FinalPrice when discussing price

Context:
{context}

"""

def extract_text(msg):
    content = msg.get("content", "")
    # Case 1: already string
    if isinstance(content, str):
        return content
    # Case 2: list format (new Gradio)
    if isinstance(content, list):
        texts = []
        for item in content:
            if isinstance(item, dict) and "text" in item:
                texts.append(item["text"])
        return " ".join(texts)
    return ""

def combined_question(question, history):
    last_questions = [
        extract_text(msg)
        for msg in history[-4:]
        if msg.get("role") == "user"
    ]
    return "\n".join(last_questions + [question])

def fetch_context(question):
    return retriever.invoke(question, k=6)

def answer_question(question, history):
    combine = combined_question(question, history)
    docs = fetch_context(combine)
    context = "\n\n".join(doc.page_content for doc in docs)
    system_prompt = SYSTEM_Prompt.format(context=context)
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=question)
    ]
    response = llm.invoke(messages)
    return response.content

chatbot = gr.ChatInterface(
    fn=answer_question,
    title="Fashion Store Assistant",
    description="Ask about brands, prices, sizes, discounts & categories",
    chatbot=gr.Chatbot(height=500),
    textbox=gr.Textbox(
        placeholder="Ask about dresses, watches, brands...",
        container=True,
        scale=7
    )
)
chatbot.launch(inbrowser=True)