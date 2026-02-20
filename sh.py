import streamlit as st

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(page_title="Women's Dress Shop", layout="wide")

st.title("👗 Women's Dress Shopping App")

# ----------------------------
# SAMPLE DRESS DATA
# ----------------------------
dresses = [
    {
        "id": 1,
        "name": "Red Floral Dress",
        "price": 79,
        "image": "https://images.unsplash.com/photo-1520975922203-b9b15d0a8f5e"
    },
    {
        "id": 2,
        "name": "Elegant Black Gown",
        "price": 149,
        "image": "https://images.unsplash.com/photo-1503342217505-b0a15cf70489"
    },
    {
        "id": 3,
        "name": "Summer Yellow Dress",
        "price": 65,
        "image": "https://images.unsplash.com/photo-1495121605193-b116b5b09a73"
    },
    {
        "id": 4,
        "name": "Casual Blue Maxi",
        "price": 95,
        "image": "https://images.unsplash.com/photo-1529139574466-a303027c1d8b"
    }
]

# ----------------------------
# SESSION STATE
# ----------------------------
if "cart" not in st.session_state:
    st.session_state.cart = {}

# ----------------------------
# PRODUCT DISPLAY
# ----------------------------
st.header("🛍 Available Dresses")

cols = st.columns(2)

for index, dress in enumerate(dresses):
    with cols[index % 2]:
        st.image(dress["image"], use_container_width=True)
        st.subheader(dress["name"])
        st.write(f"💲 ${dress['price']}")

        qty = st.number_input(
            "Quantity",
            min_value=1,
            max_value=10,
            value=1,
            key=f"qty_{dress['id']}"
        )

        if st.button("Add to Cart 🛒", key=f"add_{dress['id']}"):
            if dress["id"] in st.session_state.cart:
                st.session_state.cart[dress["id"]]["quantity"] += qty
            else:
                st.session_state.cart[dress["id"]] = {
                    "name": dress["name"],
                    "price": dress["price"],
                    "quantity": qty
                }
            st.success(f"{dress['name']} added to cart!")

# ----------------------------
# CART SECTION
# ----------------------------
st.header("🧾 Your Cart")

if not st.session_state.cart:
    st.info("Your cart is empty.")
else:
    total = 0

    for item_id in list(st.session_state.cart.keys()):
        item = st.session_state.cart[item_id]
        item_total = item["price"] * item["quantity"]
        total += item_total

        col1, col2, col3 = st.columns([4, 2, 1])

        col1.write(f"**{item['name']}**")
        col2.write(f"{item['quantity']} x ${item['price']} = ${item_total}")

        if col3.button("❌", key=f"remove_{item_id}"):
            del st.session_state.cart[item_id]
            st.rerun()

    st.markdown("---")
    st.subheader(f"Total Amount: 💰 ${total}")

    if st.button("Checkout ✅"):
        st.success("🎉 Order placed successfully!")
        st.session_state.cart = {}