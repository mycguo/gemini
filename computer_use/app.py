import streamlit as st
import asyncio
from agent import root_agent

st.set_page_config(page_title="Computer Use Agent", layout="wide")

st.title("Computer Use Agent 🖥️")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("What would you like me to do?"):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        try:
            # Run the agent using Runner
            from google.adk import Runner
            from google.adk.sessions.in_memory_session_service import InMemorySessionService
            from google.genai import types
            
            # Initialize Runner and SessionService if not in session_state
            if "runner" not in st.session_state:
                session_service = InMemorySessionService()
                runner = Runner(
                    agent=root_agent,
                    app_name="agents",
                    session_service=session_service
                )
                st.session_state.runner = runner
                
                # Create the session
                try:
                    loop = asyncio.get_event_loop()
                except RuntimeError:
                    loop = asyncio.new_event_loop()
                    asyncio.set_event_loop(loop)
                
                async def create_session():
                    await session_service.create_session(
                        app_name="agents",
                        user_id="streamlit_user",
                        session_id="streamlit_session"
                    )
                
                loop.run_until_complete(create_session())
            
            runner = st.session_state.runner
            
            # Create the content object for the user message
            user_content = types.Content(
                role="user",
                parts=[types.Part(text=prompt)]
            )
            
            # Runner.run returns a generator of events
            events = runner.run(
                user_id="streamlit_user",
                session_id="streamlit_session",
                new_message=user_content
            )
            
            for event in events:
                if event.is_final_response():
                    # Extract text from content parts
                    if event.content and event.content.parts:
                        for part in event.content.parts:
                            if part.text:
                                full_response += part.text
            
            if not full_response:
                full_response = "No response from agent."
                
            message_placeholder.markdown(full_response)
            
            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            
        except Exception as e:
            error_msg = f"Error running agent: {str(e)}"
            message_placeholder.error(error_msg)
            st.session_state.messages.append({"role": "assistant", "content": error_msg})
