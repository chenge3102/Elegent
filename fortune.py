import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

s=pd.Series([1,3,5,np.nan,7,8])
#help(pd.Series)

dates=pd.date_range('20250914',periods=9)

df=pd.DataFrame(np.random.randn(9,4),index=dates,columns=list('ABCD'))