from langchain_community.llms import Ollama

llm = Ollama(model="qwen2.5:0.5b")

def run_llm(prompt):
    response = llm.invoke(prompt)
    return response