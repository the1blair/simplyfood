import streamlit as st
import random
import os

FILENAME = "meal_database.txt"
MEAL_TYPES = ["Breakfast", "Lunch", "Dinner"]

# --- Data Functions ---
def load_data():
    if not os.path.exists(FILENAME): return []
    with open(FILENAME, "r") as f:
        return [dict(zip(["name", "tag", "meal", "count"], line.strip().split(","))) for line in f]

def save_data(foods):
    with open(FILENAME, "w") as f:
        for item in foods:
            f.write(f"{item['name']},{item['tag']},{item['meal']},{item['count']}\n")

# --- UI Setup ---
st.title("🥗 Simply Food")
foods = load_data()

# Sidebar: Add New Food
with st.sidebar:
    st.header("➕ Add New Food")
    name = st.text_input("Food Name")
    tag = st.text_input("Category (e.g. Healthy)")
    meal = st.selectbox("Meal Type", MEAL_TYPES)
    if st.button("Save Food"):
        if name:
            foods.append({"name": name, "tag": tag or "General", "meal": meal, "count": 0})
            save_data(foods)
            st.success(f"Added {name}!")
            st.rerun()

# Main Area: Selection
st.header("🎲 What are you in the mood for?")
choice = st.radio("Choose meal time:", ["All"] + MEAL_TYPES, horizontal=True)

if st.button("PICK FOR ME", type="primary"):
    pool = foods if choice == "All" else [f for f in foods if f['meal'] == choice]
    if pool:
        winner = random.choice(pool)
        winner['count'] = int(winner['count']) + 1
        save_data(foods)
        st.balloons()
        st.header(f"✨ YOU SHOULD EAT: {winner['name'].upper()} ✨")
        st.write(f"You've had this {winner['count']} times.")
    else:
        st.warning("No foods found for this category!")

# View & Delete
st.divider()
st.subheader("📋 Your Menu")
for i, f in enumerate(foods):
    cols = st.columns([3, 2, 1])
    cols[0].write(f"**{f['name']}** ({f['meal']})")
    cols[1].write(f"Count: {f['count']}")
    if cols[2].button("🗑️", key=f"del_{i}"):
        foods.pop(i)
        save_data(foods)
        st.rerun()