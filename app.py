import streamlit as st # type: ignore
import os
import json
import uuid
from datetime import datetime

DATA_DIR = "recipes_data"
os.makedirs(DATA_DIR, exist_ok=True)

st.set_page_config(page_title="My Mother’s Recipe 🇮🇳", layout="centered")
st.title("👩‍🍳 My Mother’s Recipe")
st.markdown("Preserve your family's heritage by sharing a recipe in your **own language**. 🌾")

with st.form("recipe_form", clear_on_submit=True):
    recipe_name = st.text_input("🍲 Recipe Name")
    language = st.selectbox("🈳 Language", [
        "Telugu", "Hindi", "Tamil", "Kannada", "Malayalam",
        "Bengali", "Gujarati", "Marathi", "Punjabi", "Urdu", "Other"
    ])
    region = st.text_input("📍 Region (e.g., Srikakulam, Odisha, Malabar, etc.)")
    ingredients = st.text_area("🧂 Ingredients (one per line)")
    steps = st.text_area("📝 Preparation Steps")
    image = st.file_uploader("📸 Optional Image (Photo of Dish or Notes)", type=["jpg", "jpeg", "png"])
    submitted = st.form_submit_button("📤 Submit Recipe")

if submitted:
    recipe_id = str(uuid.uuid4())
    filename = os.path.join(DATA_DIR, f"{recipe_id}.json")
    data = {
        "id": recipe_id,
        "name": recipe_name,
        "language": language,
        "region": region,
        "ingredients": ingredients,
        "steps": steps,
        "timestamp": datetime.utcnow().isoformat(),
    }
    if image:
        img_path = os.path.join(DATA_DIR, f"{recipe_id}.jpg")
        with open(img_path, "wb") as f:
            f.write(image.read())
        data["image_filename"] = img_path
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    st.success("✅ Recipe submitted successfully! Thank you for contributing 🌍")
    st.balloons()

st.markdown("---")
st.markdown("🔐 *All your data is stored safely and will help build open AI models that understand Indian languages and culture.*")
