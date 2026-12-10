from prompts.profile_summary_prompt import profile_summary_chain
from prompts.roadmap_prompt import roadmap_prompt_chain
from prompts.required_skills_career import required_skills_career_chain
from prompts.career_prompt import career_prompt_chain
from langchain_core.runnables import RunnableParallel
import streamlit as st

def generate_output():
    parallel_chain = RunnableParallel(
        analyze_profile = profile_summary_chain,
        career_roadmap = roadmap_prompt_chain,
        get_required_skills = required_skills_career_chain,
        get_suitable_job_role = career_prompt_chain
    )

    profile = st.session_state['student_profile']

    result = parallel_chain.invoke({
        "profile":profile.print_profile(),
        "profile1":profile.career_interest
    },
    config={"max_concurrency": 1})

    st.session_state['prompt_output'] = result