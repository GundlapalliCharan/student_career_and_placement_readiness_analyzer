from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from models.groqmodel import model

profile_smmary_parser = StrOutputParser()
profile_summary_prompt = PromptTemplate(
    template = """ You are expert summarizer based on the give profile make a professional summary.
    Summary should include the following details:
    highest qualification,academic score,skills,projects and career interest.
    profile : {profile}
    """
)

profile_summary_chain = profile_summary_prompt | model | profile_smmary_parser