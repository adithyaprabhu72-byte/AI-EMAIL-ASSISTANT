import streamlit as st

st.set_page_config(
    page_title="AI Email Assistant",
    page_icon="✉️",
    layout="centered"
)

st.title("✉️ AI Email Assistant")
st.write("Create clear and professional email drafts easily.")

st.divider()

recipient = st.text_input("Recipient Name")
subject = st.text_input("Email Subject")

purpose = st.text_area(
    "What do you want to write in your email?",
    placeholder="Explain the purpose of your email..."
)

tone = st.selectbox(
    "Choose Email Tone",
    ["Professional", "Friendly", "Formal", "Simple"]
)

if st.button("Generate Email"):
    if not recipient.strip() or not subject.strip() or not purpose.strip():
        st.warning("Please fill in all the fields.")
    else:
        greetings = {
            "Professional": f"Dear {recipient},",
            "Friendly": f"Hello {recipient},",
            "Formal": f"Respected {recipient},",
            "Simple": f"Hi {recipient},"
        }

        closing = {
            "Professional": "Best regards,",
            "Friendly": "Thanks and regards,",
            "Formal": "Yours sincerely,",
            "Simple": "Thank you,"
        }

        email = f"""
{greetings[tone]}

I am writing regarding {subject.lower()}.

{purpose}

{closing[tone]}
Your Name
"""

        st.subheader("Generated Email")
        st.text_area("Your Email Draft", email, height=250)

        st.success("Email draft created successfully!")
