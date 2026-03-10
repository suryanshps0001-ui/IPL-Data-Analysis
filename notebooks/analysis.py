import pandas as pd
matches = pd.read_csv("data/matches.csv")
print(matches.head())
print(matches.shape)
print(matches.columns)
print(matches.isnull().sum())
print(matches['winner'].value_counts().head(10))
print(matches['player_of_match'].value_counts().head(10))

import seaborn as sns
import matplotlib.pyplot as plt
sns.countplot(x='winner',data=matches)
plt.xticks(rotation=90)
plt.show()