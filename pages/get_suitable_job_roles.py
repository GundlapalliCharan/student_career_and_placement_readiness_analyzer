import streamlit as st
from prompts.career_prompt import career_prompt_chain


st.set_page_config(
    page_title = "Get Suitable Job Roles",
    layout = "wide"
)
profile = st.session_state['student_profile']
suitable_job_roles = career_prompt_chain.invoke({
    "profile": profile.print_profile()
})
st.write("Suitable Job Roles:")
st.write(suitable_job_roles)
#st.write(result['get_suitable_job_role'])