import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("Data.csv")

data["Average"] = (data["Maths"] + data["Science"] + data["English"]) /3
data["Status"] = (data["Average"].apply(lambda x : "pass" if x>40 else "fail"))

Topper = data.loc[data["Average"].idxmax() ]
Lowest = data.loc[data["Average"].idxmin() ]

print("---Final Student Report---")
print(data.to_string(index=False))

print(f"\n🌟 Topper: {Topper['Name']} with {Topper['Average']:.2f}%")
print(f"📉 Lowest: {Lowest['Name']} with {Lowest['Average']:.2f}%")

print("\nGenerating Graph...")

data.plot(kind='bar', x = 'Name' , y = 'Average' , color = 'skyblue' )
plt.title("Student Performance")
plt.xlabel(" Student Names")
plt.ylabel("Average Marks")
plt.show()