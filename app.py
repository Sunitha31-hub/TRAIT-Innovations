
import streamlit as st
import json
import os
import random
from datetime import datetime

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Aurellia Grand",
    page_icon="🤖",
    layout="wide"
)

# ---------------- FILE HANDLING ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_data(filename):
    path = os.path.join(BASE_DIR, filename)

    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []

    return []

def save_data(filename, data):
    path = os.path.join(BASE_DIR, filename)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

# ---------------- CSS DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #F7F0E4;
    color: #291B1B;
}

h1, h2, h3 {
    color: #4A1728 !important;
}

section[data-testid="stSidebar"] {
    background-color: #4A1728;
}

section[data-testid="stSidebar"] * {
    color: #F7F0E4 !important;
}

.stButton button {
    background-color: #4A1728;
    color: white;
    border: 1px solid #C6A15B;
    border-radius: 8px;
}

.stButton button:hover {
    background-color: #C6A15B;
    color: #291B1B;
}

div[data-testid="stChatMessage"] {
    border-radius: 12px;
    padding: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- FAQ DATA ----------------

faqs = {
    "What are your hotel timings?":
        "Our reception is available 24 hours a day.",

    "How can I book a room?":
        "You can book a room through our reception or booking portal.",

    "Do you provide free Wi-Fi?":
        "Yes, complimentary Wi-Fi is available for our guests.",

    "Do you have a restaurant?":
        "Yes, our hotel provides restaurant services.",

    "How can I contact support?":
        "You can contact our customer support team through this chatbot."
}

# ---------------- SENTIMENT ANALYSIS ----------------

def analyse_sentiment(message):

    positive_words = [
        "good", "great", "excellent", "happy",
        "thank", "wonderful", "amazing", "nice"
    ]

    negative_words = [
        "bad", "poor", "worst", "angry",
        "problem", "issue", "complaint", "unhappy"
    ]

    message = message.lower()

    if any(word in message for word in positive_words):
        return "Positive"

    elif any(word in message for word in negative_words):
        return "Negative"

    return "Neutral"

# ---------------- CHATBOT RESPONSE ----------------

def chatbot_response(message):

    msg = message.lower()

    if any(word in msg for word in ["hello", "hi", "hey"]):
        return "Welcome to Aurellia Grand! How may I assist you today?"

    if "book" in msg or "reservation" in msg:
        return "You can book your room through our booking portal or reception."

    if "wifi" in msg:
        return "Yes, complimentary Wi-Fi is available for our guests."

    if "restaurant" in msg or "food" in msg:
        return "Our hotel provides restaurant services for guests."

    if "room" in msg:
        return "We offer comfortable rooms. Please contact reception for availability."

    if "timing" in msg or "time" in msg:
        return "Our reception is available 24 hours a day."

    if "complaint" in msg or "problem" in msg:
        return "Please visit the Register Complaint page to submit your complaint."

    if "thank" in msg:
        return "You're most welcome! Thank you for choosing Aurellia Grand."

    if "contact" in msg or "support" in msg:
        return "You can contact our support team through this chatbot."

    return "Thank you for contacting Aurellia Grand. Could you please provide more details so I can assist you?"

# ---------------- BANNER ----------------

def show_banner(title, subtitle):

    st.markdown(f"""
    <div style="
        background:linear-gradient(120deg,#35101D,#641F36);
        padding:25px;
        border:1px solid #C6A15B;
        border-radius:15px;
        text-align:center;
        margin-bottom:25px;
    ">
        <h1 style="color:#F7F0E4;">{title}</h1>
        <p style="color:#C6A15B;">{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("AURELLIA GRAND")
st.sidebar.caption("Customer Support System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Chat with Us",
        "FAQ",
        "Track Order",
        "Register Complaint",
        "Feedback",
        "Chat History",
        "Admin Dashboard"
    ]
)

# ---------------- HOME ----------------

if page == "Home":

    show_banner(
        "AURELLIA GRAND",
        "EXCELLENCE IN CUSTOMER CARE"
    )

    st.subheader("Welcome to Aurellia Grand")
    
    st.info("""
            customer care: +91 98765 43210
            Email: suppot@chatbot.com
            Support hrs:24/7
            """)

    st.write(
        "Experience premium customer support through "
        "our intelligent customer assistance system."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Support", "24/7")
    col2.metric("Assistance", "Online")
    col3.metric("Service", "Premium")

# ---------------- CHAT ----------------


elif page == "Chat with Us":

    show_banner(
        "CHAT WITH US",
        "Your personal customer assistance"
    )

    st.success("Welcome to chatbot! your virtual assistant is here to help you 24/7.")

    st.markdown("### Quick Questions")

    col1, col2, col3 = st.columns(3)

    user_message = None

    with col1:
        if st.button("Room Booking"):
            user_message = "How can I book a room?"

    with col2:
        if st.button("Wi-Fi"):
            user_message = "Do you provide free Wi-Fi?"

    with col3:
        if st.button("Restaurant"):
            user_message = "Do you have a restaurant?"

    for chat in st.session_state.messages:

        with st.chat_message(chat["role"]):
            st.write(chat["content"])
            
    st.write("** Quick Questions:**")
    col1, col2, col3 = st.columns(3)
    
    if col1.button("Track order"):
        st.session_state.quick_message = "where is my order ?"
    
    if col2.button(" Delivery"):
        st.session_state.quick_message = "how long does delivery take ?"
        
    if col3.button(" Refund"):
        st.session_state.quick_message = "I want a refund."                 
            
    typed_message = st.chat_input("Type your message here...")
    
    if "quick_message" in st.session_state:
        user_message = st.session_state.quick_message
        del st.session_state.quick_message

    if typed_message:
        user_message = typed_message

    if user_message:

        st.session_state.messages.append({
            "role": "user",
            "content": user_message
        })

        with st.chat_message("assistant"):
            with st.spinner("chatbot is typing....."):
                reply = chatbot_response(user_message)
            st.write(reply)

        st.session_state.messages.append({
            "role": "assistant",
            "content": reply
        })

        history = load_data("chat_history.json")

        history.append({
            "message": user_message,
            "response": reply,
            "sentiment": analyse_sentiment(user_message),
            "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })

        save_data("chat_history.json", history)

        st.rerun()

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


# ---------------- FAQ ----------------

elif page == "FAQ":

    show_banner("FREQUENTLY ASKED QUESTIONS", "Find answers to common questions")

    for question, answer in faqs.items():

        with st.expander(question):
            st.write(answer)

# ---------------- TRACK ORDER ----------------

elif page == "Track Order":

    show_banner("TRACK YOUR ORDER", "Check your order status")

    order_id = st.text_input("Enter Order ID")

    if st.button("Track Order"):

        orders = {
            "ORD101": "Confirmed",
            "ORD102": "Processing",
            "ORD103": "Delivered"
        }

        order_id = order_id.strip().upper()

        if order_id in orders:
            st.success("Order Status: " + orders[order_id])
        else:
            st.error("Order ID not found. Please check again.")

    st.caption("Demo order IDs: ORD101, ORD102, ORD103")

# ---------------- REGISTER COMPLAINT ----------------


elif page == "Register Complaint":

    show_banner(
        "REGISTER COMPLAINT",
        "We are committed to resolving your concerns"
    )

    st.subheader("Submit Your Complaint")

    st.write("Please fill in the details below.")

    with st.form("complaint_form", clear_on_submit=True):

        name = st.text_input("Full Name")

        email = st.text_input("Email Address")

        category = st.selectbox(
            "Complaint Category",
            [
                "Room Service",
                "Food and Restaurant",
                "Booking",
                "Payment",
                "Staff Behaviour",
                "Other"
            ]
        )

        complaint = st.text_area(
            "Describe Your Complaint",
            placeholder="Please explain your issue here..."
        )

        submit = st.form_submit_button("Submit Complaint")

        if submit:

            if name.strip() and email.strip() and complaint.strip():

                complaints = load_data("complaints.json")

                ticket = "TKT" + str(random.randint(1000, 9999))

                new_complaint = {
                    "ticket": ticket,
                    "name": name,
                    "email": email,
                    "category": category,
                    "complaint": complaint,
                    "status": "Pending",
                    "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                }

                complaints.append(new_complaint)

                save_data("complaints.json", complaints)

                st.success("Your complaint has been submitted successfully!")

                st.info("Your Ticket ID: " + ticket)

            else:

                st.error("Please fill in all the required fields.")

    st.divider()

    st.caption(
        "Aurellia Grand Customer Care | Your concerns matter to us."
    )


# ---------------- FEEDBACK ----------------

elif page == "Feedback":

    show_banner("CUSTOMER FEEDBACK", "Your opinion matters to us")

    with st.form("feedback_form"):

        name = st.text_input("Your Name")

        rating = st.select_slider(
            "Rate our service",
            options=[1, 2, 3, 4, 5],
            value=5
        )

        comments = st.text_area("Your Comments")

        submitted = st.form_submit_button("Submit Feedback")

        if submitted:

            if name.strip():

                feedback = load_data("feedback.json")

                feedback.append({
                    "name": name,
                    "rating": rating,
                    "comments": comments,
                    "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                })

                save_data("feedback.json", feedback)

                st.success("Thank you for your feedback!")

            else:
                st.error("Please enter your name.")

# ---------------- CHAT HISTORY ----------------

elif page == "Chat History":

    show_banner("CHAT HISTORY", "Previous customer conversations")

    history = load_data("chat_history.json")

    search = st.text_input("Search conversations")

    sentiment_filter = st.selectbox(
        "Filter by Sentiment",
        ["All", "Positive", "Negative", "Neutral"]
    )

    filtered = history

    if search:
        filtered = [
            item for item in filtered
            if search.lower() in item.get("message", "").lower()
        ]

    if sentiment_filter != "All":
        filtered = [
            item for item in filtered
            if item.get("sentiment") == sentiment_filter
        ]

    if filtered:

        for item in reversed(filtered):

            with st.expander(item.get("message", "Conversation")):

                st.write("**Customer:**", item.get("message", ""))
                st.write("**Bot:**", item.get("response", ""))
                st.write("**Sentiment:**", item.get("sentiment", "Neutral"))
                st.caption(item.get("date", ""))

    else:
        st.info("No chat history available.")

# ---------------- ADMIN DASHBOARD ----------------

elif page == "Admin Dashboard":

    show_banner("ADMIN DASHBOARD", "Customer Support Management")

    if not st.session_state.admin_logged_in:

        username = st.text_input("Admin Username")
        password = st.text_input("Admin Password", type="password")

        if st.button("Login"):

            if username == "admin" and password == "Aurellia@123":
                st.session_state.admin_logged_in = True
                st.rerun()
            else:
                st.error("Invalid username or password.")

    else:

        st.success("Admin Login Successful")

        if st.button("Logout"):
            st.session_state.admin_logged_in = False
            st.rerun()

        complaints = load_data("complaints.json")
        feedback = load_data("feedback.json")
        history = load_data("chat_history.json")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Complaints", len(complaints))
        col2.metric("Total Feedback", len(feedback))
        col3.metric("Total Chats", len(history))

        st.subheader("Complaint Management")

        if complaints:

            for index, item in enumerate(complaints):

                with st.expander(item.get("ticket", "Complaint")):

                    st.write("**Name:**", item.get("name", ""))
                    st.write("**Email:**", item.get("email", ""))
                    st.write("**Complaint:**", item.get("complaint", ""))

                    status_options = ["Pending", "In Progress", "Resolved"]

                    current_status = item.get("status", "Pending")

                    if current_status not in status_options:
                        current_status = "Pending"

                    new_status = st.selectbox(
                        "Complaint Status",
                        status_options,
                        index=status_options.index(current_status),
                        key=f"status_{index}"
                    )

                    if st.button("Update Status", key=f"update_{index}"):

                        complaints[index]["status"] = new_status
                        save_data("complaints.json", complaints)

                        st.success("Status updated!")
                        st.rerun()

        else:
            st.info("No complaints registered.")

        st.subheader("Customer Feedback")

        if feedback:

            for item in feedback:

                st.write("**Name:**", item.get("name", ""))
                st.write("**Rating:**", str(item.get("rating", "")) + "/5")
                st.write("**Comments:**", item.get("comments", ""))
                st.divider()

        else:
            st.info("No feedback received.")

        st.subheader("Sentiment Analysis")

        sentiments = [
            item.get("sentiment", "Neutral")
            for item in history
        ]

        if sentiments:

            st.bar_chart({
                "Positive": sentiments.count("Positive"),
                "Negative": sentiments.count("Negative"),
                "Neutral": sentiments.count("Neutral")
            })

        else:
            st.info("No sentiment data available.")
