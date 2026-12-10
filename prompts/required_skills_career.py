from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from models.groqmodel import model

required_skills_career_parser = StrOutputParser()
required_skills_career_prompt = PromptTemplate(
    template = """ You are an expert in identifying required Technical skills for given career paths.
    Based on the provided profile
    profile : {profile1} 
    just mention the skills in bullet points without any other text.
    """
)

required_skills_career_chain = required_skills_career_prompt | model | required_skills_career_parser