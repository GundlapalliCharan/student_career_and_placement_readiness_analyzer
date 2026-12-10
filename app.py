import streamlit as st
import StudentProfile
from output import generate_output
st.set_page_config(
    page_title = "Student Career Analyzer",
    layout = "wide"
)
st.title("AI Student career Analyzer")
name = st.text_input("Student Name")
email = st.text_input("Email", type="email")
education = st.text_input("Education")
branch = st.text_input("Branch")
graduation_year = st.text_input("Graduation Year")
academic_score = st.number_input("Academic Score", min_value=0.0, max_value=100.0, step=0.1)
skills  = st.text_area("Technical Skills")
projects = st.text_area("Projects")
career_interest = st.text_input("Career Interest")
profile = StudentProfile.StudentProfile(
        name=name,
        email=email,
        education=education,
        branch=branch,
        graduation_year=graduation_year,
        academic_score=academic_score,
        skills=skills,
        projects=projects,
        career_interest=career_interest
)
st.session_state['student_profile'] = profile
#if st.button("Start"):
#    generate_output()
with st.container(horizontal=True):
    if st.button("Analyze Profile"):
        if 'student_profile' not in st.session_state:
            st.write("!Fill The Details")
            st.switch_page('app.py')
        else:
            st.switch_page("pages/analyze_profile.py")
    if st.button("Get Required Skills"):
        st.switch_page("pages/get_required_skills.py")
    if st.button("Get Suitable Job Roles"):
        st.switch_page("pages/get_required_skills.py")
    if st.button("Get Career Roadmap"):
        st.switch_page("pages/career_roadmap.py")