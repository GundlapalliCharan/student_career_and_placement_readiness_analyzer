import streamlit as st
from prompts.roadmap_prompt import roadmap_prompt_chain

st.set_page_config(
    page_title = "Analyze Student Profile",
    layout = "wide"
)
profile = st.session_state['student_profile']
career_roadmap = roadmap_prompt_chain.invoke({
    "profile": profile.print_profile()
})
st.write("Career Roadmap:")
st.write(career_roadmap)
#result = st.session_state['prompt_output']
#st.write(result['career_roadmap'])