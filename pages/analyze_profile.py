import streamlit as st
from prompts.profile_summary_prompt import profile_summary_chain

st.set_page_config(
    page_title = "Analyze Student Profile",
    layout = "wide"
)
profile = st.session_state['student_profile']
summary = profile_summary_chain.invoke({
        "profile": profile.print_profile()
    })
st.write("Profile Summary:")
st.write(summary)
#result = st.session_state['prompt_output']
#st.write(result['analyze_profile'])