from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from models.groqmodel import model
from prompts import profile_summary_prompt

roadmap_prompt_parser = StrOutputParser()
roadmap_prompt = PromptTemplate(
    template = """ You are career counslour and expert in identifying career roadmap for given career paths.
    Based on the provided profile and career interest, identify the most suitable career roadmap for the student.just give a roadmap to be job ready in one month
    profile : {profile}
    """
)

roadmap_prompt_chain = roadmap_prompt | model | roadmap_prompt_parser