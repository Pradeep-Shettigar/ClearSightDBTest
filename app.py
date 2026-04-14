from supabase import create_client
import streamlit as st

# Connect to Supabase
supabase = create_client(
    st.secrets["SUPABASE_URL"],
    st.secrets["SUPABASE_KEY"]
)

st.title("ClearSight Login")
st.write("Please log in to access the dashboard.")

# Login inputs
email = st.text_input("Email")
password = st.text_input("Password", type="password")

# Login button
if st.button("Login"):
    try:
        user = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })

        st.session_state["user"] = user.user
        st.success("Login successful!")
        st.write(f"Welcome, {email}!")

    except Exception:
        st.error("Login failed")