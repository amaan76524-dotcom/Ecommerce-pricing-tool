import streamlit as st
import math
import matplotlib.pyplot as plt

# --- Page setup ---
st.set_page_config(
    page_title="E-Commerce Pricing Calculator",
    page_icon="🛒",
    layout="centered"
)
st.title("🛒 E-Commerce Pricing Calculator with Returns & RTO")
st.write("Enter all parameters to calculate your precise selling price including returns and RTO costs.")

# --- User Inputs ---
st.header("Input Parameters")
cp = st.number_input("Product cost (₹)", min_value=0.0, value=300.0, step=1.0)
pack_ads = st.number_input("Packing + Ads per unit (₹)", min_value=0.0, value=25.0, step=1.0)

return_rate = st.slider("Average Return Rate (%)", 0, 100, 20) / 100
return_fee = st.number_input("Return Fee per Return (₹)", min_value=0.0, value=170.0, step=1.0)

rto_rate = st.slider("Average RTO Rate (%)", 0, 100, 20) / 100
rto_loss_per_unit = st.number_input("RTO Opportunity Loss per unit (₹)", min_value=0.0, value=30.0, step=1.0)

margin = st.slider("Desired Profit Margin (%)", 0, 50, 15) / 100

# --- Calculation ---
if margin >= 1:
    st.error("Profit margin must be less than 100%.")
else:
    numerator = cp + pack_ads + (return_rate * return_fee) + (rto_rate * rto_loss_per_unit)
    sp_exact = numerator / (1 - margin)
    sp_rounded = math.ceil(sp_exact)
    sp_psych_9 = math.ceil(sp_exact / 10) * 10 - 1
    sp_psych_49 = math.ceil(sp_exact / 50) * 50 - 1

    # --- Display results ---
    st.header("💰 Selling Price Results")
    st.write(f"**Exact Price:** ₹{sp_exact:.2f}")
    st.write(f"**Rounded Price (nearest ₹1):** ₹{sp_rounded}")
    st.write(f"**Psychological Price (nearest 10 - 1):** ₹{sp_psych_9}")
    st.write(f"**Psychological Price (nearest 50 - 1):** ₹{sp_psych_49}")

    # --- Calculation details ---
    with st.expander("🔍 Calculation Details"):
        st.write(f"Numerator = Product({cp}) + Packing/Ads({pack_ads}) + Returns({return_rate*return_fee:.2f}) + RTO({rto_rate*rto_loss_per_unit:.2f}) = {numerator:.2f}")
        st.write(f"Denominator = 1 - Margin = {1 - margin:.2f}")
        st.write(f"Formula: SP = Numerator / (1 - Margin) = {numerator:.2f} / {1 - margin:.2f}")

    # --- Interactive graph: Selling Price vs Profit Margin ---
    st.header("📈 Selling Price vs Profit Margin")
    margins = [i/100 for i in range(0, 51, 1)]  # 0% to 50%
    prices = [(cp + pack_ads + (return_rate * return_fee) + (rto_rate * rto_loss_per_unit)) / (1 - m) for m in margins]

    plt.figure(figsize=(8,4))
    plt.plot([m*100 for m in margins], prices, marker='o')
    plt.xlabel("Profit Margin (%)")
    plt.ylabel("Selling Price (₹)")
    plt.title("Selling Price vs Profit Margin")
    plt.grid(True)
    st.pyplot(plt)

st.caption("Note: RTO is optional cost; returns are charged by Meesho. All values are fully customizable.")

