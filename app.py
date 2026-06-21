import streamlit as st

# --- Page Configuration ---
st.set_page_config(page_title="Baba's Biography Chatbot", page_icon="🤖", layout="centered")

# --- App Header ---
st.title("================================")
st.title("             CHATBOT")
st.title("================================")
st.caption("Type **'help'** to see what you can ask, or **'bye'** to clear the chat.")

# --- Initialize Chat History ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Ask something about my Baba: (Type 'help' for suggestions)"}
    ]

# --- Display Existing Chat History ---
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# --- Chat Input & Logic ---
if question := st.chat_input("Type your question here..."):
    
    # 1. Display user message in chat message container
    with st.chat_message("user"):
        st.write(question)
    st.session_state.messages.append({"role": "user", "content": question})
    
    # 2. Process logic based on user input
    q_lower = question.lower()
    response = ""

    if "help" in q_lower:
        response = "You can ask about: name, job, experience, education, work, personality, routine, team, goal, or advice."

    elif "name" in q_lower:
        response = "My Baba's name is Muhammad Younas."

    elif "job" in q_lower or "work" in q_lower:
        response = "He works as a Foreman at Mumtaz Goods and Transport."

    elif "experience" in q_lower or "years" in q_lower:
        response = "He has been working in this field for many years. He is an expert in logistics and transport."

    elif "education" in q_lower:
        response = "He completed his FA education and has gained vast experience on the ground."

    elif "trucks" in q_lower or "loading" in q_lower:
        response = "His main responsibility is the supervision of truck loading. He ensures that everything is packed safely and efficiently."

    elif "personality" in q_lower or "polite" in q_lower or "honest" in q_lower:
        response = "He is very polite and deeply honest. People trust him because of his fair and kind nature."

    elif "routine" in q_lower:
        response = "He is very punctual. Being a foreman, he is usually the first one at the transport yard to supervise the day's operations."

    elif "team" in q_lower or "labor" in q_lower:
        response = "He manages his team with great respect. He believes that a happy team is the key to getting the work done right."

    elif "goal" in q_lower:
        response = "His goal is to make sure every shipment reaches its destination safely and on time."

    elif "advice" in q_lower:
        response = "He always says: 'Honesty is your best tool.' He believes that if you work with a clear heart, you will always succeed."

    elif "transport" in q_lower:
        response = "He has seen the transport industry grow and change for many years. He knows every aspect of Mumtaz Goods and Transport."

    elif "stress" in q_lower:
        response = "Even when there is a rush of trucks, he stays calm. His politeness is his greatest strength when dealing with pressure."

    elif "pride" in q_lower:
        response = "He is proud of his hard work and the reputation for honesty he has built over these many years."

    elif "future" in q_lower:
        response = "He hopes to continue serving with the same integrity and to see his children achieve great things."

    elif "home" in q_lower:
        response = "After a long day at the transport yard, he loves coming home to relax with his family."

    elif "strength" in q_lower:
        response = "His biggest strength is his dedication. He never compromises on the quality of his work."

    elif "bye" in q_lower:
        response = "Goodbye! Take care. (Chat history cleared)"
        st.session_state.messages = [] # Clears history on exit command

    else:
        response = "I'm not sure about that. Try asking 'help' to see what you can ask me!"

    # 3. Display assistant response in chat message container
    if response:
        with st.chat_message("assistant"):
            st.write(response)
        st.session_state.messages.append({"role": "assistant", "content": response})