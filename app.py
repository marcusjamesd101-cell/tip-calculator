import streamlit as st
def dollars_to_float(d):
    return float(d.strip("$ "))
def percent_to_float(p):
      return float(p.strip("% ")) / 100
st.title("Family Tip Calculator")

meal_input = st.text_input("How much was your meal?", value="$25.00")
tip_percent = st.slider("What percent tip would you like to leave?", 0, 35, 18)
split_ways = st.number_input("Split between how many people?", min_value=1, value=1, step=1)

if meal_input:
    try:
        dollars = dollars_to_float(meal_input)
        percent = tip_percent / 100
        tip = dollars * percent
        total = dollars + tip
        per_person = total / split_ways
        st.success(f"Leave **${tip:.2f}** tip")
        st.write(f"**Total Bill:** ${total:.2f}")
        if split_ways > 1:
          st.write(f"**Per Person:** ${per_person:.2f}")
    except ValueError:
        st.error("Please enter a valid dollar amount (like 25.00 or $25.00.")
