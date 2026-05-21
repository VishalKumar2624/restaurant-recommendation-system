import pandas as pd
import streamlit as st

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Restaurant Recommendation System",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

h1, h2, h3, h4 {
    color: white;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
}

.stButton>button {
    background-color: #ff4b4b;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------

df = pd.read_csv("Dataset.csv", encoding='latin-1')

# ---------------- CLEAN DATA ----------------

df = df[[
    'Restaurant Name',
    'City',
    'Cuisines',
    'Aggregate rating',
    'Average Cost for two',
    'Has Online delivery',
    'Votes'
]]

df.dropna(inplace=True)

# ---------------- TITLE ----------------

st.title("🍽 Smart Restaurant Recommendation System")

st.write(
    "Discover the best restaurants based on cuisine, ratings, city and delivery preferences."
)

# ---------------- SIDEBAR ----------------

st.sidebar.header("Choose Your Preferences")

# CITY FILTER

selected_city = st.sidebar.selectbox(
    "📍 Select City",
    ["All"] + sorted(df['City'].dropna().unique())
)

# CUISINE FILTER

selected_cuisine = st.sidebar.selectbox(
    "🍜 Select Cuisine",
    sorted(df['Cuisines'].dropna().unique())
)

# RATING FILTER

min_rating = st.sidebar.slider(
    "⭐ Minimum Rating",
    0.0,
    5.0,
    3.5
)

# ONLINE DELIVERY FILTER

online_delivery = st.sidebar.selectbox(
    "🚚 Online Delivery",
    ['Yes', 'No']
)

# ---------------- FILTER DATA ----------------

filtered_df = df[
    (df['Cuisines'].str.contains(selected_cuisine, case=False)) &
    (df['Aggregate rating'] >= min_rating) &
    (df['Has Online delivery'] == online_delivery)
]

# APPLY CITY FILTER

if selected_city != "All":
    filtered_df = filtered_df[
        filtered_df['City'] == selected_city
    ]

# ---------------- SORT RESULTS ----------------

filtered_df = filtered_df.sort_values(
    by=['Aggregate rating', 'Votes'],
    ascending=False
)

# ---------------- RESULTS ----------------

st.subheader("🍴 Recommended Restaurants")

if filtered_df.empty:

    st.warning("No restaurants found based on selected preferences.")

else:

    for index, row in filtered_df.head(10).iterrows():

        with st.container():

            col1, col2 = st.columns([1, 3])

            # IMAGE

            with col1:

                st.image(
                    "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4",
                    width=220
                )

            # DETAILS

            with col2:

                st.markdown(f"## {row['Restaurant Name']}")

                st.write(f"📍 City: {row['City']}")

                st.write(f"🍜 Cuisine: {row['Cuisines']}")

                st.write(f"⭐ Rating: {row['Aggregate rating']}")

                st.write(f"💰 Average Cost for Two: ₹{row['Average Cost for two']}")

                st.write(f"🗳 Votes: {row['Votes']}")

                st.write(f"🚚 Online Delivery: {row['Has Online delivery']}")

            st.markdown("---")

# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    "Developed by Vishal Kumar | Cognifyz Technologies Internship Project"
)