#1- define a Python function to extract information from this table given a customer's name
#2- convert this function into a tool that's compatible with LangChain agents.
import pandas as pd
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from langchain.tools import tool

data = {
    "name": ["Mohammed", "Anas", "Ali", "Nedaa", "Ismail"],
    "city": ["Dubai", "Abu Dhabi", "Sharjah", "Al Ain", "Fujairah"],
    "phone": [
        "+971501234567",
        "+971507777777",
        "+971509999999",
        "+971508888888",
        "+971506666666",
    ],
    "total_purchases": [8, 12, 5, 7, 3],
}
customers = pd.DataFrame(data)
@tool
def retrieve_customer_info(name:str) -> str:
    """Retrieve customer information based on their name."""
    # Filter customers for the customer's name
    customer_info = customers[customers['name'] == name]
    return customer_info.to_string()
  
# Call the function on Peak Performance Co.
print(retrieve_customer_info("Anas"))
# Create an OpenAI chat LLM
llm = ChatOpenAI(model="gpt-4o-mini", api_key="<OPENAI_API_TOKEN>")
# Create a ReAct agent
agent = create_react_agent(llm,[retrieve_customer_info])

# Invoke the agent on the input
messages = agent.invoke({"messages": [("human", "Create a summary of our customer: Peak Performance Co.")]})
print(messages['messages'][-1].content)


