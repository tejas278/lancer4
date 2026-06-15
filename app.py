import streamlit as st

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="MiniStore",
    page_icon="🛒",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown("""
<style>

.main {
    background-color: #f8f9fa;
}

.hero {
    background: linear-gradient(135deg, #4F46E5, #7C3AED);
    padding: 35px;
    border-radius: 15px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}

.product-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
    margin-bottom: 20px;
    height: 320px;
}

.product-title {
    font-size: 20px;
    font-weight: bold;
    color: #111827;
}

.product-category {
    color: #6B7280;
    font-size: 14px;
}

.product-price {
    color: #16A34A;
    font-size: 22px;
    font-weight: bold;
}

.featured-title {
    text-align: center;
    font-size: 32px;
    font-weight: bold;
    margin-bottom: 20px;
}

.sidebar-title {
    font-size: 20px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SAMPLE PRODUCTS
# --------------------------------------------------
products = [
    {
        "name": "Wireless Headphones",
        "price": 89.99,
        "category": "Electronics",
        "description": "Premium noise-cancelling headphones with 30-hour battery life."
    },
    {
        "name": "Smart Watch",
        "price": 129.99,
        "category": "Electronics",
        "description": "Track fitness, heart rate, notifications, and daily activity."
    },
    {
        "name": "Running Shoes",
        "price": 74.99,
        "category": "Fashion",
        "description": "Lightweight and comfortable shoes designed for everyday running."
    },
    {
        "name": "Backpack",
        "price": 49.99,
        "category": "Accessories",
        "description": "Durable backpack with multiple compartments and laptop sleeve."
    },
    {
        "name": "Coffee Maker",
        "price": 59.99,
        "category": "Home",
        "description": "Brew rich and flavorful coffee with one-touch operation."
    },
    {
        "name": "Bluetooth Speaker",
        "price": 39.99,
        "category": "Electronics",
        "description": "Portable speaker delivering powerful sound and deep bass."
    }
]

# --------------------------------------------------
# SESSION STATE FOR CART
# --------------------------------------------------
if "cart" not in st.session_state:
    st.session_state.cart = []

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
st.sidebar.markdown("## 🛍 Product Categories")

categories = ["All"] + sorted(list(set(
    product["category"] for product in products
)))

selected_category = st.sidebar.selectbox(
    "Choose a category",
    categories
)

# Cart Summary
st.sidebar.markdown("---")
st.sidebar.markdown("## 🛒 Shopping Cart")

cart_count = len(st.session_state.cart)

cart_total = sum(item["price"] for item in st.session_state.cart)

st.sidebar.write(f"Items: **{cart_count}**")
st.sidebar.write(f"Total: **${cart_total:.2f}**")

# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------
st.markdown("""
<div class='hero'>
    <h1>🛒 MiniStore</h1>
    <h3>Your One-Stop Online Shopping Destination</h3>
    <p>Discover amazing products at unbeatable prices.</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# WELCOME SECTION
# --------------------------------------------------
st.markdown("## Welcome to MiniStore")

st.write("""
Browse our featured products and find exactly what you need.
Enjoy a modern shopping experience with carefully selected items.
""")

# --------------------------------------------------
# FILTER PRODUCTS
# --------------------------------------------------
if selected_category == "All":
    filtered_products = products
else:
    filtered_products = [
        product
        for product in products
        if product["category"] == selected_category
    ]

# --------------------------------------------------
# FEATURED PRODUCTS
# --------------------------------------------------
st.markdown(
    "<div class='featured-title'>Featured Products</div>",
    unsafe_allow_html=True
)

# Display products in 3 columns
cols = st.columns(3)

for index, product in enumerate(filtered_products):

    with cols[index % 3]:

        st.markdown(f"""
        <div class='product-card'>
            <div class='product-title'>{product['name']}</div>
            <div class='product-category'>{product['category']}</div>
            <br>
            <div>{product['description']}</div>
            <br>
            <div class='product-price'>${product['price']}</div>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            f"Add to Cart",
            key=f"cart_{index}"
        ):
            st.session_state.cart.append(product)
            st.success(f"{product['name']} added to cart!")

# --------------------------------------------------
# CART DETAILS
# --------------------------------------------------
st.markdown("---")
st.subheader("Cart Details")

if st.session_state.cart:

    for item in st.session_state.cart:
        st.write(
            f"✅ {item['name']} - ${item['price']:.2f}"
        )

    total = sum(
        item["price"]
        for item in st.session_state.cart
    )

    st.markdown(
        f"### Total Amount: ${total:.2f}"
    )

else:
    st.info("Your cart is currently empty.")