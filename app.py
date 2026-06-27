import re
import streamlit as st

st.set_page_config(page_title="Customer Support", page_icon="🛒", layout="wide")

# ── Chatbot Logic ──────────────────────────────────────────────────────────────

FAQ = {
    "order_status": {
        "patterns": [
            r"where.*(my|is).*(order|package|parcel|delivery)",
            r"track.*(order|package)",
            r"order.*(status|update|whereabout)",
            r"when.*(deliver|arrive|ship)",
        ],
        "response": (
            "📦 **Order Status**\n\n"
            "To track your order:\n"
            "1. Visit website → **My Account → Orders**\n"
            "2. Use the tracking link sent to your registered email\n"
            "3. Call helpline: **1800-XXX-XXXX** (Mon–Sat, 9 AM–6 PM)\n\n"
            "📌 Orders ship in 1–2 business days and arrive in 3–7 days."
        ),
    },
    "payment_methods": {
        "patterns": [
            r"payment.*(method|option|mode|way)",
            r"how.*(pay|payment)",
            r"(accept|support).*(payment|card|upi|wallet)",
            r"(credit|debit).*(card)",
            r"upi|gpay|phonepay|paytm|netbanking|cod|cash on delivery",
        ],
        "response": (
            "💳 **Accepted Payment Methods**\n\n"
            "- Credit / Debit Cards (Visa, Mastercard, RuPay)\n"
            "- UPI (GPay, PhonePe, Paytm, BHIM)\n"
            "- Net Banking (all major banks)\n"
            "- Digital Wallets (Paytm, Mobikwik)\n"
            "- Cash on Delivery (COD) — select orders\n"
            "- EMI on orders above ₹3,000\n\n"
            "🔒 All transactions secured with 256-bit SSL."
        ),
    },
    "return_refund": {
        "patterns": [
            r"return|refund|exchange|replace",
            r"money.*(back|refund)",
            r"product.*(damaged|broken|wrong|defective)",
        ],
        "response": (
            "🔄 **Returns & Refunds**\n\n"
            "- Returns accepted within **7 days** of delivery\n"
            "- Item must be unused, in original packaging\n"
            "- Refund processed in **5–7 business days** after pickup\n\n"
            "**How to raise a return:**\n"
            "1. My Account → Orders → Select Order → Return Item\n"
            "2. Or email: returns@store.com with your Order ID\n\n"
            "⚠️ COD orders refunded as store credit."
        ),
    },
    "cancel_order": {
        "patterns": [
            r"cancel.*(order|purchase)",
            r"order.*(cancel|stop|abort)",
        ],
        "response": (
            "❌ **Cancel an Order**\n\n"
            "You can cancel before the order is shipped:\n"
            "1. My Account → Orders → Cancel\n"
            "2. Or call within 12 hours of placing the order\n\n"
            "✅ Prepaid: Refund in 3–5 business days\n"
            "✅ COD: Instant cancellation, no charge."
        ),
    },
    "offers": {
        "patterns": [
            r"offer|discount|coupon|promo|deal|sale|voucher",
            r"(any|current).*(offer|deal|discount)",
        ],
        "response": (
            "🏷️ **Current Offers**\n\n"
            "| Code | Benefit |\n"
            "|---|---|\n"
            "| `WELCOME10` | 10% off your first order |\n"
            "| `SAVE100` | ₹100 off on orders above ₹999 |\n"
            "| `FREESHIP` | Free shipping above ₹499 |\n\n"
            "📬 Subscribe to our newsletter for exclusive deals!"
        ),
    },
    "contact_support": {
        "patterns": [
            r"contact.*(support|help|team|agent|human)",
            r"speak.*(agent|person|human)",
            r"customer.*(care|service|support)",
            r"helpline",
        ],
        "response": (
            "🎧 **Contact Customer Support**\n\n"
            "- 📞 **Phone:** 1800-XXX-XXXX (Mon–Sat, 9 AM–6 PM, Free)\n"
            "- 📧 **Email:** support@store.com (reply within 24 hrs)\n"
            "- 💬 **Live Chat:** On our website (9 AM–9 PM)\n"
            "- 🐦 **Twitter:** @StoreSupport\n\n"
            "We resolve all issues within **48 hours**."
        ),
    },
}

GREETINGS = r"^(hi|hello|hey|good morning|good evening|namaste)"
GOODBYE   = r"bye|goodbye|exit|quit|see you"
THANKS    = r"thank(s| you)|ty$"


def match_intent(text: str):
    t = text.lower().strip()
    if re.search(GREETINGS, t): return "greeting"
    if re.search(GOODBYE, t):   return "bye"
    if re.search(THANKS, t):    return "thanks"
    for key, data in FAQ.items():
        for pattern in data["patterns"]:
            if re.search(pattern, t):
                return key
    return None


def get_response(intent):
    if intent == "greeting":
        return (
            "👋 **Hello! Welcome to Store Support.**\n\n"
            "I can help you with:\n"
            "- 📦 Order tracking\n"
            "- 💳 Payment methods\n"
            "- 🔄 Returns & refunds\n"
            "- ❌ Order cancellation\n"
            "- 🏷️ Offers & discounts\n"
            "- 🎧 Contacting our team\n\n"
            "How can I assist you today?"
        )
    if intent == "bye":
        return "👋 Thanks for reaching out! Have a great day. 😊"
    if intent == "thanks":
        return "😊 You're welcome! Anything else I can help with?"
    if intent and intent in FAQ:
        return FAQ[intent]["response"]
    return (
        "🤔 I didn't quite understand that.\n\n"
        "Try asking about:\n"
        "- Order status / tracking\n"
        "- Payment methods\n"
        "- Returns & refunds\n"
        "- Cancelling an order\n"
        "- Current offers\n"
        "- Contacting support"
    )


# ── UI ─────────────────────────────────────────────────────────────────────────

st.markdown("""
<style>
.stChatMessage { border-radius: 12px; }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("## 🛒 Store Support")
    st.markdown("---")
    st.markdown("**Quick Topics**")

    topics = {
        "📦 Where is my order?"       : "where is my order",
        "💳 Payment methods"          : "what are the payment methods",
        "🔄 Return a product"         : "I want to return my product",
        "❌ Cancel my order"          : "I want to cancel my order",
        "🏷️ Offers & discounts"      : "any discount offers available",
        "🎧 Contact support"          : "how do I contact customer support",
    }

    for label, query in topics.items():
        if st.button(label, use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": query})
            intent  = match_intent(query)
            response = get_response(intent)
            st.session_state.messages.append({"role": "assistant", "content": response})
            st.rerun()

    st.markdown("---")
    st.caption("📞 1800-XXX-XXXX  \n📧 support@store.com")

    if st.button("🗑️ Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Chat header
st.markdown("### 💬 Customer Support Chat")
st.caption("Ask me anything about your orders, payments, returns, and more.")
st.divider()

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": get_response("greeting")}
    ]

# Render chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input box
if user_input := st.chat_input("Type your question here..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    intent   = match_intent(user_input)
    response = get_response(intent)

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
