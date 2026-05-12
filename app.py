import streamlit as st

st.set_page_config(page_title="Xiangqi Learning Survey")

st.title("Chinese Chess Learning System Questionnaire")

st.write("Please answer the following questions based on your experience using the system.")

# Part A
st.header("Part A: Usability")

q1 = st.slider("Q1: The system interface is clear and easy to understand.",1,5,3)
q2 = st.slider("Q2: The system is easy to navigate.",1,5,3)
q3 = st.slider("Q3: The layout of different modules is well organized.",1,5,3)

# Part B
st.header("Part B: Learning Effectiveness")

q4 = st.slider("Q4: The system helps users understand chess rules.",1,5,3)
q5 = st.slider("Q5: Visual demonstrations support learning.",1,5,3)
q6 = st.slider("Q6: The system improves chess strategy understanding.",1,5,3)

# Part C
st.header("Part C: Interaction Experience")

q7 = st.slider("Q7: The dialogue module is helpful.",1,5,3)
q8 = st.slider("Q8: The system provides useful feedback.",1,5,3)
q9 = st.slider("Q9: The quiz module reinforces learning.",1,5,3)

# Part D
st.header("Part D: Engagement")

q10 = st.slider("Q10: The system is interesting to use.",1,5,3)
q11 = st.slider("Q11: The system motivates continued learning.",1,5,3)

# Part E
st.header("Part E: Overall Evaluation")

q12 = st.slider("Q12: Overall satisfaction with the system.",1,5,3)

# Open Questions
st.header("Part F: Open-ended Questions")

q13 = st.text_area("Q13: Most useful features?")
q14 = st.text_area("Q14: Suggestions for improvement?")

if st.button("Submit"):
    st.success("Thank you for your feedback!")