import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
import pandas as pd
d1=pd.DataFrame(eval(input()))
d2=pd.DataFrame(eval(input()))
print("Original DataFrames:")
print(d1)
print("--------------------")
print(d2)
print()
print("Merged Data (keys from data1):")
print(pd.merge(d1,d2, how="left", on=["key2","key1"]))
print()
print("Merged Data (keys from data2):")
print(pd.merge(d2,d1,how="left",on=["key2","key1"]))
