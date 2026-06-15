import streamlit as st

st.set_page_config(
    page_title="Support Chatbot",
    page_icon="💬"
)

st.title("💬 MiniStore Support Assistant")

# ------------------------
# CHAT HISTORY
# ------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------------
# DISPLAY HISTORY
# ------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ------------------------
# RULE-BASED BOT
# ------------------------
def chatbot_response(user_input):

    text = user_input.lower()

    products = [
        "wireless headphones",
        "smart watch",
        "running shoes",
        "backpack",
        "coffee maker",
        "bluetooth speaker"
    ]

    # Product Questions
    for product in products:
        if product in text:
            return (
                f"{product.title()} is available in our store. "
                "You can find it on the homepage with pricing and details."
            )

    # Delivery
    if any(word in text for word in [
        "delivery",
        "shipping",
        "ship"
    ]):
        return (
            "Orders are usually delivered within "
            "3-7 business days."
        )

    # Refund
    if "refund" in text:
        return (
            "Refunds are processed within "
            "5-10 business days after approval."
        )

    # Return
    if "return" in text:
        return (
            "Products can be returned within "
            "30 days of delivery."
        )

    # Payment
    if any(word in text for word in [
        "payment",
        "card",
        "upi",
        "paypal"
    ]):
        return (
            "We accept Credit Cards, Debit Cards, "
            "UPI, Net Banking, and PayPal."
        )

    # Order Status
    if any(word in text for word in [
        "order",
        "track",
        "status"
    ]):
        return (
            "Please provide your order number. "
            "This demo store currently simulates order tracking."
        )

    return (
        "I can help with products, delivery, "
        "returns, refunds, payments, and order status."
    )

# ------------------------
# CHAT INPUT
# ------------------------
if prompt := st.chat_input(
    "Ask me about products, delivery, refunds..."
):

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    response = chatbot_response(prompt)

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":response
        }
    )