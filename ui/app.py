import streamlit as st

st.title("Autonomous Email Agent")

email = st.text_area("Enter Email")

if st.button("Process Email"):

    if "meeting" in email.lower():
        category = "Meeting"
        reply = "Sure, I am available for the meeting."

    elif "job" in email.lower():
        category = "Work"
        reply = "Thank you. I will review the details."

    else:
        category = "General"
        reply = "Thank you for your message."

    st.success("Email Processed Successfully")

    st.write("Category:", category)
    st.write("Reply:", reply)