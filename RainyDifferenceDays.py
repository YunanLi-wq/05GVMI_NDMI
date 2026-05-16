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

# print(cropinfor)

for i in range(len(cropinfor)):
    station  = cropinfor['Station_name'][i]
    filename = str(cropinfor['CTFieldID'][i])+'_'+str(cropinfor['Cropping_years'][i])+'.csv'
    print(filename)
    df = pd.read_csv('./DailyData/' + filename, index_col=0)
    df['Date'] = pd.to_datetime(df['Date'])

    df['GVMIDifferenceDays'] = np.nan
    df['GVMIDifferenceDate'] = ''
    df.loc[(df['GVMIcheckpoint']==1)&(df['RainyDays']==1),'GVMIDifferenceDays'] = 0

    dateindex = df[(df['GVMIcheckpoint']==1)&(df['RainyDays']!=1)]['Date'].index
    for d in dateindex:
        y = df['Date'][d].year
        m = df['Date'][d].month
        if y != 2020:
            dirs = '/Users/liyunan/Data/02weather_data/AdconData/Rainfall/'
            file = dirs + station + '/' + 'Data' + str(y) + '.csv'
            weather = pd.read_csv(file, index_col=0)
            weather['Date'] = pd.to_datetime(weather['Date'])
            weather = weather[(weather['Date'].dt.month<=(m+1))&(weather['Date'].dt.month>=(m-1))]
            raindate = weather[weather['Rainfall']>0]['Date']
        else:
            dirs = '/Users/liyunan/Data/02weather_data/IterisData/Rainfall/'
            file = dirs + station + '/' + 'Data' + str(y) + '.csv'
            weather = pd.read_csv(file, index_col=0)
            weather['Date'] = pd.to_datetime(weather['Date'])
            weather = weather[(weather['Date'].dt.month <= (m + 1)) & (weather['Date'].dt.month >= (m - 1))]
            raindate = weather[weather['Rainfall']>0]['Date']

        # if weather[weather['Date']== df['Date'][d]]['Rainfall'].values[0]>0:
        #     rfall = weather[weather['Date']== df['Date'][d]]['Rainfall'].values[0]
        #     df.loc[(df.index == d), 'Rainfall'] = rfall
        #     df.loc[(df.index == d), 'Rainfall']
        DD =300
        Date = df['Date'][d]
        for rd in raindate:
            da = abs(rd-df['Date'][d]).days
            if da < DD:
                DD = da
                Date = rd
        df.loc[(df.index == d), 'GVMIDifferenceDays'] = DD
        df.loc[(df.index == d), 'GVMIDifferenceDate'] = str(Date)[0:10]

    df.to_csv('./DailyData/'+filename)


