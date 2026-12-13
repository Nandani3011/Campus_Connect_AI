import streamlit as st
from app import generate_opportunities

st.set_page_config(
    page_title="CampusConnect AI",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 CampusConnect AI")

st.write(
    "Discover internships, jobs, hackathons, competitions, "
    "scholarships and startup opportunities that match your profile."
)

st.divider()

st.subheader("Student Profile")

with st.form("student_profile_form"):

    name = st.text_input("Full Name")

    course = st.text_input(
        "Course",
        placeholder="e.g. MCA, BCA, B.Tech"
    )

    academic_year = st.selectbox(
        "Academic Year",
        [
            "First Year",
            "Second Year",
            "Third Year",
            "Fourth Year",
            "Graduate",
            "Postgraduate"
        ]
    )

    skills = st.text_area(
        "Your Skills",
        placeholder="e.g. Python, C++, SQL, HTML, CSS"
    )

    interests = st.multiselect(
        "Areas of Interest",
        [
            "Artificial Intelligence",
            "Machine Learning",
            "Web Development",
            "App Development",
            "Data Science",
            "Cybersecurity",
            "Cloud Computing",
            "Entrepreneurship",
            "Research"
        ]
    )

    opportunity_types = st.multiselect(
        "What opportunities are you looking for?",
        [
            "Internships",
            "Jobs",
            "Hackathons",
            "Competitions",
            "Scholarships",
            "Startup Opportunities"
        ]
    )

    location = st.selectbox(
        "Preferred Location",
        [
            "Remote",
            "New Delhi",
            "Delhi NCR",
            "Bangalore",
            "Mumbai",
            "Hyderabad",
            "Any Location"
        ]
    )

    experience = st.selectbox(
        "Experience Level",
        [
            "Beginner",
            "Intermediate",
            "Experienced"
        ]
    )

    submitted = st.form_submit_button(
        "Find Opportunities",
        use_container_width=True
    )


if submitted:

    if not name or not course or not skills:
        st.warning("Please fill in your name, course and skills.")

    elif not interests:
        st.warning("Please select at least one area of interest.")

    elif not opportunity_types:
        st.warning("Please select at least one opportunity category.")

    else:

        student_profile = {
            "name": name,
            "course": course,
            "academic_year": academic_year,
            "skills": skills,
            "interests": interests,
            "opportunity_types": opportunity_types,
            "preferred_location": location,
            "experience_level": experience
        }

        with st.spinner("Finding opportunities for you..."):

            try:

                result = generate_opportunities(student_profile)

                st.success("Your opportunity analysis is ready!")

                st.divider()

                st.subheader("📋 Student Profile Analysis")

                st.write(result["student_summary"])

                st.divider()

                st.subheader("🚀 Recommended Opportunities")

                for opportunity in result["recommendations"]:

                    with st.expander(
                        opportunity["opportunity_name"]
                    ):

                        st.write(
                            "**Category:**",
                            opportunity["category"]
                        )

                        st.write(
                            "**Description:**",
                            opportunity["description"]
                        )

                        st.write(
                            "**Why it matches you:**",
                            opportunity["match_reason"]
                        )

                        st.write(
                            "**Eligibility:**",
                            opportunity["eligibility"]
                        )

                        st.write("**Preparation Tips:**")

                        for tip in opportunity["preparation_tips"]:
                            st.write(f"- {tip}")

                        st.write(
                            "**Where to find it:**",
                            opportunity["where_to_find"]
                        )

                st.divider()

                st.subheader("💡 Career Advice")

                for advice in result["career_advice"]:
                    st.write(f"- {advice}")

                st.info(
                    "Note: These are AI-generated recommendations. "
                    "Verify current availability, eligibility and "
                    "deadlines on official websites before applying."
                )

            except Exception as e:

                st.error(
                    f"Opportunity analysis failed: {str(e)}"
                )