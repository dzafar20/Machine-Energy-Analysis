import pandas as pd
import matplotlib.pyplot as plt

m1 = pd.read_excel("Machine 1.xlsx")
m2 = pd.read_excel("Machine 2.xlsx")
m3 = pd.read_excel("Machine 3.xlsx")



#Machine 1 Analysis
print(m1.head(20))
print(m1.columns)

# M1 Energy Consumption
total_energy = m1["Total Load"].sum()
print("M1 Total Load", total_energy)

# M1 Production in kg
total_production = m1["Production (kg)"].sum()
print("M1 Production (kg):", total_production)

# M1 Production in pcs
total_production = m1["Production (pcs)"].sum()
print("M1 Production (pcs):", total_production)

# M1 Energy Efficiency
energy_efficiency = total_production / total_energy
print("M1 Energy Efficiency (pcs/kWh):", energy_efficiency)

# M1 Average Load
average_load = m1["Total Load"].mean()
print("M1 Average Load (kW):", average_load)

#M1 Carbon Emissions
emission_factor = 0.35  # kg CO2 per kWh
carbon_emissions = total_energy * emission_factor
print("M1 Carbon Emissions (kg CO2):", carbon_emissions)

#Machine 2 Analysis


print(m2.head(20))
print(m2.columns)

# M2 Energy Consumption
total_energy = m2["Total Load"].sum()
print("M2 Total Load", total_energy)

# M2 Production in kg
total_production = m2["Production (kg)"].sum()
print("M2 Production (kg):", total_production)

# M2 Production in pcs
total_production = m2["Production (pcs)"].sum()
print("M2 Production (pcs):", total_production)

# M2 Energy Efficiency
energy_efficiency = total_production / total_energy
print("M2 Energy Efficiency (pcs/kWh):", energy_efficiency)

# M2 Average Load
average_load = m2["Total Load"].mean()
print("M2 Average Load (kW):", average_load)

#M2 Carbon Emissions
emission_factor = 0.35  # kg CO2 per kWh
carbon_emissions = total_energy * emission_factor
print("M2 Carbon Emissions (kg CO2):", carbon_emissions)


#Machine 3 Analysis


print(m3.head(20))
print(m3.columns)

# M3 Energy Consumption
total_energy = m3["Total Load"].sum()
print("M3 Total Load", total_energy)

# M3 Production in kg
total_production = m3["Production (kg)"].sum()
print("M3 Production (kg):", total_production)

# M3 Production in pcs
total_production = m3["Production (pcs)"].sum()
print("M3 Production (pcs):", total_production)

# M3 Energy Efficiency
energy_efficiency = total_production / total_energy
print("M3 Energy Efficiency (pcs/kWh):", energy_efficiency)

# M3 Average Load
average_load = m3["Total Load"].mean()
print("M3 Average Load (kW):", average_load)

#M3 Carbon Emissions
emission_factor = 0.35  # kg CO2 per kWh
carbon_emissions = total_energy * emission_factor
print("M3 Carbon Emissions (kg CO2):", carbon_emissions)

#Merge and summarize the data from all machines
summary = pd.DataFrame({
    "Machine": ["M1", "M2", "M3"],

    "Total Load (kWh)": [m1["Total Load"].sum(), m2["Total Load"].sum(), m3["Total Load"].sum()],

    "Production (kg)": [m1["Production (kg)"].sum(), m2["Production (kg)"].sum(), m3["Production (kg)"].sum()],

    "Production (pcs)": [m1["Production (pcs)"].sum(), m2["Production (pcs)"].sum(), m3["Production (pcs)"].sum()],

    "Energy Efficiency (pcs/kWh)": [m1["Production (pcs)"].sum() / m1["Total Load"].sum(), m2["Production (pcs)"].sum() / m2["Total Load"].sum(), m3["Production (pcs)"].sum() / m3["Total Load"].sum()],

    "Average Load (kW)": [m1["Total Load"].mean(), m2["Total Load"].mean(), m3["Total Load"].mean()],

    "Carbon Emissions (kg CO2)": [m1["Total Load"].sum() * 0.35, m2["Total Load"].sum() * 0.35, m3["Total Load"].sum() * 0.35]
})  

summary = summary.round(2)  # Round values to 2 decimal places
print(summary.to_string())

# Comparative Visualization

summary.plot(x="Machine", y=["Total Load (kWh)"], kind="bar", title="Total Energy Consumption", ylabel="KWh")
plt.title("Total Energy Consumption by Machine")
plt.xlabel("Machine")
plt.ylabel("KWh")   
plt.savefig("graphs/energy.png")
plt.show()


summary.plot(
    x="Machine",
    y="Production (kg)",
    kind="bar"
)

plt.title("Production Comparison")
plt.ylabel("kg")
plt.savefig("graphs/production_kg.png")
plt.show()


summary.plot(
    x="Machine",
    y="Production (pcs)",
    kind="bar"
)

plt.title("Production Pieces Comparison")
plt.ylabel("Pieces")
plt.savefig("graphs/production_pcs.png")
plt.show()

summary.plot(
    x="Machine",
    y="Energy Efficiency (pcs/kWh)",
    kind="bar"
)

plt.title("Energy Efficiency Comparison")
plt.ylabel("pcs/kWh")
plt.savefig("graphs/energy_efficiency.png")
plt.show()

summary.plot(
    x="Machine",
    y="Average Load (kW)",
    kind="bar"
)

plt.title("Average Load Comparison")
plt.ylabel("kW")
plt.savefig("graphs/average_load.png")
plt.show()


summary.plot(
    x="Machine",
    y="Carbon Emissions (kg CO2)",
    kind="bar"
)

plt.title("Carbon Emissions Comparison")
plt.ylabel("kg CO2")
plt.savefig("graphs/carbon_emissions.png")
plt.show()