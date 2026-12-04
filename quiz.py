import streamlit as st

st.title("A PHISHY QUIZ")
st.write("Welcome to A PHISHY QUIZ! This quiz is designed for students to test their knowledge of scams and phishing attempts. Read each scenario and selecting the answer you think is correct. Good luck!")

questions = [
    {
        "text": "You receive an email from your bank asking you to transfer money to a new account.",
        "is_scam": True,
        "explanation": "A real bank would never ask you to transfer money, passwords, or personal information. This is called email phishing."
    },
    {
        "text": "You receive a text message from a random number, claiming to be your friend's new number, asking for your national insurance number to help them with a job application.",
        "is_scam": True,
        "explanation": "Scammers often pose as friends or family members to gain your trust and obtain sensitive information. Never share your national insurance number or other personal details via text message. This is called smishing, phishing by text message."
    },
    {
        "text": "You check your phone and see a notification from the official KeeleSU app, claiming that the student union are offering free pizza from 10am to 2pm today, and asking you to click a link to claim your free pizza.",
        "is_scam": False,
        "explanation": "This is a legitimate notification from the official KeeleSU app.",
    },
    {
         "text": "You receive an email from Amazon, claiming you need to log back into your account to verify your payment information, and asking you to click a link to do so, after opening the link you are asked to enter your card details and password.",
         "question": "Do you put your details in the form?",
         "options": ["Yes", "I'm not too sure", "No, I'm reporting it"],
         "answer": "No, I'm reporting it",
         "explanation": "This is a classic example of phishing. Amazon will never ask you to provide sensitive information through email links. Always verify the sender and access your account directly through the official website or app.",
    },
    {
         "text": "You receive an email from the University's official email address, which confirms a timetable change. It does not ask for passwords or personal information.",
         "is_scam": False,
         "explanation": "This is a legitimate/official email from the University. It does not ask for any personal information or passwords, and is just an informative email about a timetable change.",
    },
    {
         "text": "You receive a notification from your bank account confirming a payment you recognise, it simply informs you without asking you to do anything.",
         "question": "Is this likely to be genuine?",
         "options": ["Likely Genuine", "Not too sure", "This is a scam, I will report it"],
         "answer": "Likely Genuine",
         "explanation": "This could be a legitimate notification from your bank, however it's always wise to be cautious and check your official banking app. It is simply informing of a reminder of a payment you have made, and does not ask for any personal information or passwords.",
    },
    {
         "text": "You receive a job offer from a company you have never heard of, asking you to make a payment to secure a position.",
         "question": "What should you do?",
         "options": ["Make the payment, I can't wait to start my new job!", "I'm not too sure, I should ask for more information", "This is a scam, I'm going to report it and block the sender"],
         "answer": "This is a scam, I'm going to report it and block the sender",
         "explanation": "Legitimate job offers will never ask for payment to secure a position. This is a common scam tactic. Always research the company and verify the job offer before providing anything.",

    },
    {
         "text": "You post on Facebook complaining about a recent product you've purchased, and a stranger comments on your post offering to help you get a refund, asking you to provide your bank account details.",
         "question": "What should you do?",
         "options": ["Provide my bank details, I want a refund!", "I'm not too sure, I'll message them and ask for more information", "This is a scam, I'm going to report it and make the company aware of this"],
         "answer": "This is a scam, I'm going to report it and make the company aware of this",
         "explanation": "Scammers often pose as helpful strangers on social media to gain a person's trust and obtain any sensitive information. This is called angler phishing. Never share your bank account details or other personal information with strangers online. Always report suspicious activity to the platform and company involved.",

    },
    {
         "text": "You received an email from Nike a couple days ago, and everything looked fine. However, today you receive an email from Nike asking you to click a link to verify your account, and when you click the link it takes you to a page that looks like the Nike website, but asks for your password and card details.",
         "question": "What should you do?",
         "options": ["Enter my details, it's the same email", "This is a scam, I'm going to report it and block the email address", "I'm going to reply to them and ask if it's real."],
         "answer": "This is a scam, I'm going to report it and block the email address",
         "explanation": "This is a classic example of clone phishing. Scammers copy a real email you've already received and swap in a malicious link or attachment. Always verify the sender and access your account directly through the official website or app, never click on links in emails that ask for sensitive information.",
    },
    {
         "text": "A text message comes through from your local bank to tell you they're switching locations",
         "is_scam": False,
         "explanation": "This is a legitimate and informative text message from your bank. It does not ask for any personal information or passwords and is letting you know about a location change.",
         
    }
]

answers = []

for i, q in enumerate(questions):
    st.write(f"QUESTION {i + 1}")
    st.info(q["text"])
    if "options" in q:
        choice = st.radio(q["question"], q["options"], key=i, index=None)
    else:
        choice = st.radio("Is this a scam or genuine?", ["Scam/Suspicious", "Genuine"], key=i, index=None)
    answers.append(choice)

if st.button("Check my answer"):
        score = 0
        for i, q in enumerate(questions):
            if "answer" in q:
                 correct = q["answer"]
            else:
                 correct = "Scam/Suspicious" if q["is_scam"] else "Genuine"
            if answers[i] == correct:
                score += 1
                st.success(f"QUESTION {i + 1}: Correct! Well done! {q['explanation']}")
            else:
                st.error(f"QUESTION {i + 1}: Sorry, try again! {q['explanation']}")
        st.write(f"Total Score: {score} out of {len(questions)}")
        if score == len(questions):
             st.balloons()
             st.success("Congratulations! You have completed the quiz and scored full marks! You are now more aware of scams and phishing attempts. Keep up the good work and stay vigilant online!")
        elif score >= len(questions) / 2:
             st.info("Good job! You have a good understanding of scams and phishing, but there is still room for improvement. Keep learning and stay vigilant online!")
        else:
             st.warning("Try again! You have a lot to learn about scams and phishing.")
