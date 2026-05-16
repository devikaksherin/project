import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


data = pd.read_excel("students.xlsx")

print("Original Data")
print(data)

print("\nMissing Values")
print(data.isnull().sum())


data = data.drop_duplicates()

print("\nAfter Removing Duplicates")
print(data)


average = data["Marks"].mean()

print("\nAverage Marks:", average)


sns.barplot(x="Name", y="Marks", data=data)

plt.title("Student Marks")
plt.savefig('my_chart.png',dpi=300,bbox_inches='tight')
plt.show()

sns.scatterplot(x="StudyHours", y="Marks", data=data)

plt.title("Study Hours vs Marks")
plt.savefig('scatter_plot.png',dpi=300,bbox_inches='tight')
plt.show()