import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
import pandas as pd
a1=pd.Series(eval(input()))
a2=pd.Series(eval(input()))
print("Addition of two Series:")
print(a1+a2)
print()
print("Subtraction of two Series:")
print(a1-a2)
