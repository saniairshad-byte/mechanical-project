import streamlit as st

# Page Settings
st.set_page_config(page_title="Mechanical Unit Converter", layout="centered")

# Title
st.title("⚙ Mechanical Unit Converter & Material Density Checker")

# Student Information
st.subheader("Student Information")
name = st.text_input("Enter Full Name")
roll = st.text_input("Enter Roll Number")

st.markdown("---")

# UNIT CONVERTER
st.header("📏 Mechanical Unit Converter")

conversion_type = st.selectbox(
    "Select Conversion Type",
    ["Length", "Weight", "Temperature"]
)

value = st.number_input("Enter Value", value=0.0)

# Length
if conversion_type == "Length":

    option = st.selectbox(
        "Choose Conversion",
        [
            "Meters to Centimeters",
            "Centimeters to Meters",
            "Meters to Kilometers",
            "Kilometers to Meters"
        ]
    )

    if st.button("Convert Length"):

        if option == "Meters to Centimeters":
            result = value * 100

        elif option == "Centimeters to Meters":
            result = value / 100

        elif option == "Meters to Kilometers":
            result = value / 1000

        else:
            result = value * 1000

        st.success(f"Converted Value: {result}")

# Weight
elif conversion_type == "Weight":

    option = st.selectbox(
        "Choose Conversion",
        [
            "Kilograms to Grams",
            "Grams to Kilograms"
        ]
    )

    if st.button("Convert Weight"):

        if option == "Kilograms to Grams":
            result = value * 1000

        else:
            result = value / 1000

        st.success(f"Converted Value: {result}")

# Temperature
elif conversion_type == "Temperature":

    option = st.selectbox(
        "Choose Conversion",
        [
            "Celsius to Fahrenheit",
            "Fahrenheit to Celsius"
        ]
    )

    if st.button("Convert Temperature"):

        if option == "Celsius to Fahrenheit":
            result = (value * 9/5) + 32

        else:
            result = (value - 32) * 5/9

        st.success(f"Converted Value: {result}")

st.markdown("---")

# MATERIAL DENSITY CHECKER
st.header("🧱 Material Density Checker")

materials = {
    "Aluminum": 2700,
    "Iron": 7870,
    "Copper": 8960,
    "Gold": 19300,
    "Wood": 700,
    "Plastic": 950
}

material = st.selectbox("Select Material", list(materials.keys()))

st.write(f"Density of {material}: {materials[material]} kg/m³")

mass = st.number_input("Enter Mass (kg)", value=1.0)
volume = st.number_input("Enter Volume (m³)", value=1.0)

if st.button("Check Density"):

    density = mass / volume

    st.info(f"Calculated Density: {density:.2f} kg/m³")

    actual_density = materials[material]

    if abs(density - actual_density) < 500:
        st.success("Material density is close to selected material.")

    else:
        st.warning("Material density does NOT match selected material.")

st.markdown("---")
st.caption("Made with Python & Streamlit")