import pandas as pd
import numpy as np

examdata={'name': ['Anastasia','Prantik','Kartik','Shreyas','Yash','Rishi','Shashvat','Ansh','Harsh','Aarav'],
          'score':[18,5,15,np.nan,20,14,7,16,20,19],
          'attempts':[1,2,3,1,3,2,1,3,1,2],
          'qualify':['yes','yes','no','yes','no','no','no','yes','yes','no']}
labels=['a','b','c','d','e','f','g','h','i','j']

df=pd.DataFrame(examdata,index=labels)
print("Summary of the basic information about this dataframe and its data :")
print(df.info())
print(df)