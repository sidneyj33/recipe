import streamlit as st
import random
from datetime import datetime

# Set page configuration
st.set_page_config(
    page_title="Daily Recipe App",
    page_icon="🍳",
    layout="wide"
)

# Recipe database
RECIPES = {
    "Breakfast": [
        {
            "name": "Avocado Toast",
            "prep_time": "10 mins",
            "ingredients": ["2 slices bread", "1 avocado", "Salt & pepper", "Red pepper flakes", "Olive oil"],
            "instructions": "Toast bread. Mash avocado with salt and pepper. Spread on toast. Drizzle with olive oil and sprinkle red pepper flakes."
        },
        {
            "name": "Greek Yogurt Parfait",
            "prep_time": "5 mins",
            "ingredients": ["1 cup Greek yogurt", "1/2 cup granola", "1/2 cup mixed berries", "1 tbsp honey"],
            "instructions": "Layer yogurt, granola, and berries in a glass. Drizzle with honey. Enjoy immediately."
        },
        {
            "name": "Scrambled Eggs with Herbs",
            "prep_time": "15 mins",
            "ingredients": ["3 eggs", "2 tbsp milk", "Fresh herbs (chives, parsley)", "Butter", "Salt & pepper"],
            "instructions": "Whisk eggs with milk. Melt butter in pan. Pour eggs and stir gently. Add herbs, salt, and pepper. Cook until just set."
        }
    ],
    "Lunch": [
        {
            "name": "Caprese Sandwich",
            "prep_time": "10 mins",
            "ingredients": ["Ciabatta bread", "Fresh mozzarella", "Tomatoes", "Fresh basil", "Balsamic glaze", "Olive oil"],
            "instructions": "Slice bread and drizzle with olive oil. Layer mozzarella, tomato slices, and basil. Drizzle with balsamic glaze. Season with salt and pepper."
        },
        {
            "name": "Chicken Caesar Salad",
            "prep_time": "20 mins",
            "ingredients": ["Romaine lettuce", "Grilled chicken breast", "Parmesan cheese", "Croutons", "Caesar dressing"],
            "instructions": "Chop lettuce and place in bowl. Add sliced grilled chicken, parmesan, and croutons. Toss with Caesar dressing."
        },
        {
            "name": "Mediterranean Wrap",
            "prep_time": "15 mins",
            "ingredients": ["Whole wheat tortilla", "Hummus", "Cucumber", "Tomatoes", "Red onion", "Feta cheese", "Olives"],
            "instructions": "Spread hummus on tortilla. Add chopped vegetables, feta, and olives. Roll tightly and slice in half."
        }
    ],
    "Dinner": [
        {
            "name": "Lemon Herb Salmon",
            "prep_time": "25 mins",
            "ingredients": ["Salmon fillet", "Lemon", "Fresh dill", "Garlic", "Olive oil", "Salt & pepper"],
            "instructions": "Preheat oven to 400°F. Place salmon on baking sheet. Drizzle with olive oil, lemon juice, minced garlic, and dill. Bake for 15-20 minutes."
        },
        {
            "name": "Spaghetti Aglio e Olio",
            "prep_time": "20 mins",
            "ingredients": ["Spaghetti", "Garlic cloves", "Olive oil", "Red pepper flakes", "Parsley", "Parmesan"],
            "instructions": "Cook pasta. Sauté sliced garlic in olive oil. Add red pepper flakes. Toss with pasta and parsley. Top with parmesan."
        },
        {
            "name": "Chicken Stir-Fry",
            "prep_time": "30 mins",
            "ingredients": ["Chicken breast", "Mixed vegetables", "Soy sauce", "Ginger", "Garlic", "Sesame oil", "Rice"],
            "instructions": "Cook rice. Stir-fry chicken until cooked. Add vegetables, garlic, and ginger. Add soy sauce and sesame oil. Serve over rice."
        }
    ],
    "Dessert": [
        {
            "name": "Chocolate Mug Cake",
            "prep_time": "5 mins",
            "ingredients": ["4 tbsp flour", "4 tbsp sugar", "2 tbsp cocoa", "1 egg", "3 tbsp milk", "3 tbsp oil", "Vanilla"],
            "instructions": "Mix all ingredients in a mug. Microwave for 90 seconds. Let cool for 1 minute. Enjoy warm!"
        },
        {
            "name": "Berry Compote with Ice Cream",
            "prep_time": "15 mins",
            "ingredients": ["Mixed berries", "Sugar", "Lemon juice", "Vanilla ice cream"],
            "instructions": "Cook berries with sugar and lemon juice until syrupy. Let cool slightly. Serve over vanilla ice cream."
        }
    ]
}

# Title and welcome message
st.title("🍳 Daily Recipe Generator")
st.markdown("### Discover delicious recipes every day!")

# Sidebar for user preferences
with st.sidebar:
    st.header("👤 Welcome!")
    user_name = st.text_input("Your Name", placeholder="Enter your name")
    
    if user_name:
        st.success(f"Hello, {user_name}! 👋")
    
    st.markdown("---")
    st.header("⚙️ Preferences")
    meal_type = st.selectbox("Choose Meal Type", ["Random", "Breakfast", "Lunch", "Dinner", "Dessert"])

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader(f"📅 Today's Date: {datetime.now().strftime('%B %d, %Y')}")

with col2:
    if st.button("🎲 Get New Recipe", type="primary"):
        st.rerun()

# Generate recipe
if meal_type == "Random":
    category = random.choice(list(RECIPES.keys()))
else:
    category = meal_type

recipe = random.choice(RECIPES[category])

# Display recipe
st.markdown("---")
st.markdown(f"## 🍽️ {category}: {recipe['name']}")
st.markdown(f"**⏱️ Prep Time:** {recipe['prep_time']}")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📝 Ingredients")
    for ingredient in recipe['ingredients']:
        st.markdown(f"• {ingredient}")

with col2:
    st.markdown("### 👨‍🍳 Instructions")
    st.write(recipe['instructions'])

# Footer
st.markdown("---")
st.markdown("💡 **Tip:** Click 'Get New Recipe' to discover a different recipe!")

if user_name:
    st.markdown(f"Happy cooking, {user_name}! 🎉")