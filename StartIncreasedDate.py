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

dir = '../04NDVI_PredictYield/'
cropinfor = pd.read_csv('/Users/liyunan/Data/04NDVI_PredictYield/Field_information_winter_wheat.csv',index_col = 0)

cropinfor = cropinfor[['CTFieldID','Cropping_years','Station_name']]

print(cropinfor)


filelist = getfile_name('DailyData')
filelist  = [x for x in filelist if 'csv' in x]
NDMI_check_point = []
GVMI_check_point = []
# for f in filelist:
for f in ['169144_2018.csv']:
    if 'csv' in f:
        df = pd.read_csv('./DailyData/'+ f,index_col=0)
        df['Date'] = pd.to_datetime(df['Date'])

        GVMIcheckpoint = []
        checkpoint = []
        for i in range( len(df)-1):
            if df['NDMI_increased'][i]>0.1 and df['NDMI_increased'][i+1]<0 and abs(df['NDMI_increased'][i+1])/df['NDMI_increased'][i] >0.5:
                checkpoint.append(1)
            else:
                checkpoint.append(0)
            if df['GVMI_increased'][i] > 0.1 and df['GVMI_increased'][i + 1] < 0 and abs(
                    df['GVMI_increased'][i + 1]) / df['GVMI_increased'][i] > 0.5:
                GVMIcheckpoint.append(1)
            else:
                GVMIcheckpoint.append(0)
        checkpoint.append(0)
        GVMIcheckpoint.append(0)
        df['NDMIcheckpoint'] = checkpoint
        df['GVMIcheckpoint'] = GVMIcheckpoint
        df.to_csv('./DailyData/'+ f)



