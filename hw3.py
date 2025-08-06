import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('titanic.csv')

gender = df['Sex'].value_counts()
genderfare = df.groupby('Sex')['Fare'].mean()
class_counts = df['Pclass'].value_counts().sort_index()

plt.figure(figsize=(17, 17))

plt.subplot(1, 3, 1)
plt.bar(gender.index, gender.values, color="b")
plt.title('Total Number of Men and Women')
plt.xlabel('Gender')
plt.ylabel('Count')

plt.subplot(1, 3, 2)
plt.bar(genderfare.index, genderfare.values, color='y')
plt.title('Average Fare by Gender')
plt.xlabel('Gender')
plt.ylabel('Average Fare')

plt.subplot(1, 3, 3)
plt.pie(class_counts.values,autopct='%1.1f%%', startangle=90)
plt.title('Passenger Class Distribution')

plt.tight_layout()
plt.show()
