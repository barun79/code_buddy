from dotenv import load_dotenv
from langchain_groq import ChatGroq

from pydantic import BaseModel, Field

user_prompt =  "create a simple calculator web application"

prompt = f"""
You are the Planner agent. Convert the user prompt into a complete engineering project plan. 
User request: {user_prompt}
"""
class File(BaseModel):
    path: str = Field(..., description="Path of the file")
    purpose: str = Field(..., description="Purpose of the file")

class Plan(BaseModel):
    name: str = Field(..., description="Name of the project")
    description: str = Field(..., description="Description of the project")
    technologies: list[str] = Field(..., description="List of technologies to be used")
    features: list[str] = Field(..., description="List of features to be implemented")
    files: list[File] = Field(..., description="List of files to be created")

load_dotenv()
llm = ChatGroq(model="openai/gpt-oss-120b")
resp = llm.with_structured_output(Plan).invoke(prompt)
print(resp)
