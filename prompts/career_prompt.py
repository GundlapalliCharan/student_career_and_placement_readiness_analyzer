from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from models.groqmodel import model

career_prompt_parser = StrOutputParser()
career_prompt = PromptTemplate(
    template = """ You are an expert in identifying job roles .
    Based on the provided skills and projects in the profile, identify the most suitable job roles for the student.
    mention the most suitable job roles in priority order.
    profile : {profile} 
    """
)

career_prompt_chain = career_prompt | model | career_prompt_parser