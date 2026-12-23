import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
import ast
arr=np.array(ast.literal_eval(input()))
print(np.where(arr%2!=0,-1,arr))
