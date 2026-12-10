import streamlit as st
from prompts.required_skills_career import required_skills_career_chain

st.set_page_config(
    page_title = "Analyze Student Profile",
    layout = "wide"
)
profile = st.session_state['student_profile']
required_skills = required_skills_career_chain.invoke({
    "profile": profile.career_interest
})
st.write("Required Skills:")
st.write(required_skills)
#result = st.session_state['prompt_output']
#st.write(result['get_required_skills'])