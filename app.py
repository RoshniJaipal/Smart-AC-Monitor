
import streamlit as st

st.set_page_config(
    page_title="Smart AC Monitor",
    page_icon="❄️",
    layout="wide"
)

st.title("❄️ Smart AC Usage Monitoring System")
st.write("Monitor AC usage and reduce environmental impact.")

st.sidebar.header("Enter AC Usage Details")

hours = st.sidebar.slider(
    "Daily AC Usage (Hours)", 0, 24, 8
)

power = st.sidebar.number_input(
    "AC Power Rating (kW)", 0.1, 5.0, 1.5
)

temperature = st.sidebar.slider(
    "AC Temperature (°C)", 16, 30, 22
)

days = st.sidebar.number_input(
    "Number of Usage Days", 1, 31, 30
)

rate = st.sidebar.number_input(
    "Electricity Cost per Unit (₹)", 0.0, 50.0, 8.0
)

# Energy calculations
daily_energy = power * hours
energy = daily_energy * days
cost = energy * rate
carbon = energy * 0.7

if st.sidebar.button("Analyze AC Usage"):

    st.header("Energy Consumption Analysis")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Energy Consumption",
        f"{energy:.2f} kWh"
    )

    c2.metric(
        "Electricity Cost",
        f"₹{cost:.2f}"
    )

    c3.metric(
        "Carbon Emissions",
        f"{carbon:.2f} kg CO2"
    )

    st.subheader("Consumption Classification")

    if daily_energy <= 4:
        st.success("LOW ENERGY CONSUMPTION")

    elif daily_energy <= 8:
        st.warning("MODERATE ENERGY CONSUMPTION")

    else:
        st.error("HIGH ENERGY CONSUMPTION")

    st.subheader("Energy Saving Recommendations")

    if temperature < 24:
        st.warning(
            "Consider setting AC temperature to "
            "24-26°C when comfortable."
        )

    if hours > 4:
        st.warning(
            "Reduce AC usage when cooling is unnecessary."
        )

    st.info("Switch off AC in unoccupied rooms.")
    st.info("Clean AC filters regularly.")
    st.info("Use fans and natural ventilation when suitable.")

    # Optimized usage calculation
    optimized_hours = max(0, hours - 2)
    optimized_energy = power * optimized_hours * days

    energy_saved = energy - optimized_energy
    money_saved = energy_saved * rate
    carbon_saved = energy_saved * 0.7

    st.header("Potential Energy Savings")

    st.write("Scenario: Reducing AC usage by 2 hours per day.")

    a, b, c = st.columns(3)

    a.metric(
        "Energy Saved",
        f"{energy_saved:.2f} kWh"
    )

    b.metric(
        "Money Saved",
        f"₹{money_saved:.2f}"
    )

    c.metric(
        "CO2 Reduction",
        f"{carbon_saved:.2f} kg"
    )

    st.subheader("Current vs Optimized Consumption")

    st.bar_chart({
        "Current Usage": [energy],
        "Optimized Usage": [optimized_energy]
    })

    st.success(
        "Save Energy, Reduce Pollution, Protect the Environment!"
    )

st.divider()
st.caption("Smart AC Usage Monitoring and Energy Optimization System")
