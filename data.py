import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df = pd.read_csv('data.csv')


df.plot()
##plt.show()
df[["Durata","Puls","Calorii"]].head(7).plot()
print(df[["Durata","Puls","Calorii"]].head(7))

df[["Durata","Puls"]].head(7).plot(marker='^',color=['b','y'])

##plt.plot(df["Durata"].tail(9),marker='^',color='b')
##plt.plot(df["Puls"].tail(9),marker='^',color='y')
print(df[["Durata","Puls","Calorii"]].head(7))

plt.show()
