import streamlit as st

st.set_page_config(page_title="CGPA Calculator", page_icon="🎓")

# Heading
st.title("🎓 Pioneer Buddies")

st.markdown("""
### Team Members
- Muhammad Sohail
- Muhammad Uzair
- Muhammad Hafeez
- Abdul Wahab Khan
""")

st.markdown("---")

st.header("CGPA Calculator")

grade_points = {
    "A": 4.00,
    "A-": 3.67,
    "B+": 3.33,
    "B": 3.00,
    "B-": 2.67,
    "C+": 2.33,
    "C": 2.00,
    "C-": 1.67,
    "D+": 1.33,
    "D": 1.00,
    "F": 0.00,
}

num_courses = st.number_input(
    "Enter Number of Courses",
    min_value=1,
    max_value=20,
    value=5,
    step=1,
)

total_quality_points = 0.0
total_credit_hours = 0

st.subheader("Enter Course Details")

for i in range(int(num_courses)):
    st.markdown(f"### Course {i+1}")

    col1, col2 = st.columns(2)

    with col1:
        credit = st.number_input(
            f"Credit Hours {i+1}",
            min_value=1,
            max_value=6,
            value=3,
            key=f"credit_{i}",
        )

    with col2:
        grade = st.selectbox(
            f"Grade {i+1}",
            options=list(grade_points.keys()),
            key=f"grade_{i}",
        )

    total_quality_points += credit * grade_points[grade]
    total_credit_hours += credit

st.markdown("---")

if st.button("Calculate CGPA"):
    if total_credit_hours == 0:
        st.error("Please enter valid credit hours.")
    else:
        cgpa = total_quality_points / total_credit_hours

        st.success(f"🎓 Your CGPA is: **{cgpa:.2f}**")

        if cgpa >= 3.70:
            st.balloons()
            st.info("Excellent Performance! 🌟")
        elif cgpa >= 3.00:
            st.info("Good Job! 👍")
        elif cgpa >= 2.00:
            st.warning("Keep Working Hard! 💪")
        else:
            st.error("You need improvement. 📚")
