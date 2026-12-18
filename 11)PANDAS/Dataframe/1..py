#creating  a Dataframe using  a dictionary of lists.

#pandas.DataFrame is a class.

import pandas as pd

nsr_data = {"Course":["DWH","Cloud","Python"],
            "Fees":[35000,20000,36000],
            "Duration":["8 weeeks","4 weeks","10 weeks"]
            }

df_nsr_data = pd.DataFrame(nsr_data)  # converting above data into  dataframe
print(df_nsr_data)

#print(df_nsr_data.to_string(index=False))
