import pandas as pd
import matplotlib.pyplot as plt
##import numpy as np
df = pd.read_csv('data.csv')


df.plot()
##plt.show()
df[["Durata","Puls","Calorii"]].head(7).plot()
##print(df[["Durata","Puls","Calorii"]].head(7))

df[["Durata","Puls"]].tail(9).plot(marker='^',color=['b','y'])


##print(df[["Durata","Puls","Calorii"]].head(7))

plt.show()
