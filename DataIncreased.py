import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import ruptures as rpt

def getfile_name(file_dir):
    for root, dirs, files in os.walk(file_dir):
        #  print(root) #当前目录路径
        #  print(dirs) #当前路径下所有子目录
        #  print(files) #当前路径下所有非目录子文件
        return files

filelist = getfile_name('DailyData')
filelist  = [x for x in filelist if 'csv' in x]
NDMI_check_point = []
GVMI_check_point = []
# for f in filelist:
for f in ['169144_2018.csv']:
    if 'csv' in f:
        df = pd.read_csv('./DailyData/'+ f,index_col=0)
        df['Date'] = pd.to_datetime(df['Date'])

        df['RainyDays'] = df['Rainfall']
        df.loc[df['RainyDays'] > 0, 'RainyDays'] = 1

        Nincrease = [0]
        Gincre = [0]
        for i in range(1, len(df)):
            Nincrease.append(df['NDMI'][i] - df['NDMI'][i - 1])
            Gincre.append(df['GVMI'][i] - df['GVMI'][i - 1])
        df['NDMI_increased'] = Nincrease
        df['GVMI_increased'] = Gincre

        df.to_csv('./DailyData/'+ f)
        ### plot ###########################################################
#         values = np.array(df['GVMI'])
#         algo = rpt.Dynp(model="l2", min_size=1, jump=1).fit(values)
#         result = algo.predict(n_bkps=1)
#         result = result[:-1]
#         # df['GVMI Check Point'] = 0
#         # for bkp in result:
#         GVMI_check_point.append(result[0])
#             # df.loc[bkp, 'GVMI Check Point']=1
#         # plt.plot(values, label='GVMI')
#         # for bkp in result:
#         #     plt.axvline(x=bkp, color='r', linestyle='--')
#
#         values = np.array(df['NDMI'])
#         algo = rpt.Dynp(model="l2", min_size=1, jump=1).fit(values)
#         result = algo.predict(n_bkps=1)
#         result = result[:-1]
#         # df['NDMI Check Point'] = 0
#         # for bkp in result:
#             # df.loc[bkp, 'NDMI Check Point']=1
#         NDMI_check_point.append(result[0])
#
# checkpointdf = {'filelist':filelist,'GVMI check point':GVMI_check_point,'NDMI check point':NDMI_check_point}
# checkpointdf = pd.DataFrame(checkpointdf)
# checkpointdf.to_csv('check point.csv')
#         # df.to_csv('./DailyData/' + f)
#         # plt.plot(values, label='NDMI')
#         # for bkp in result:
#         #     plt.axvline(x=bkp, color='r', linestyle='--')
#         # plt.legend(loc='upper right')
#         # plt.bar(df.index, df['RainyDays'], alpha=0.4, color='orange', width=1)
#         #
#         # f = f.replace('csv','png')
#         # plt.savefig('DailyImageRainyDays/'+f)
#         # plt.clf()
#         # df = df[(df['Date'].dt.month>=1)&(df['Date'].dt.month<=6)]