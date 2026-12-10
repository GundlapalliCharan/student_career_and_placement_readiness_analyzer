class StudentProfile:
    def __init__(self, name, email, education, branch, graduation_year, academic_score, skills, projects, career_interest):
        self.name = name
        self.email = email
        self.education = education
        self.branch = branch
        self.graduation_year = graduation_year
        self.academic_score = academic_score
        self.skills = skills
        self.projects = projects
        self.career_interest = career_interest
    def print_profile(self):
        return f"Name: {self.name}\nEmail: {self.email}\nEducation: {self.education}\nBranch: {self.branch}\nGraduation Year: {self.graduation_year}\nAcademic Score: {self.academic_score}\nSkills: {self.skills}\nProjects: {self.projects}\nCareer Interest: {self.career_interest}"
