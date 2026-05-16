import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

dir = '../04NDVI_PredictYield/'
cropinfor = pd.read_csv('/Users/liyunan/Data/04NDVI_PredictYield/Field_information_winter_wheat.csv',index_col = 0)

cropinfor = cropinfor[['CTFieldID','Cropping_years','Station_name']]
result = pd.DataFrame()
for i in range(1):
    df = pd.read_csv(dir+'Daily/'+str(cropinfor['CTFieldID'][i])+'_'+
                     str(cropinfor['Cropping_years'][i])+'.csv',index_col=0)
    station = cropinfor['Station_name'][i]
    year = cropinfor['Cropping_years'][i]
    df = df[df['cloudy_possible'] <= 0.4].reset_index(drop=True)
    df = df[['Date', 'NDMI', 'GVMI']]

    if year == 2020:
        dirs = '/Users/liyunan/Data/02weather_data/AdconData/Rainfall/'
    else:
        dirs = '/Users/liyunan/Data/02weather_data/IterisData/Rainfall/'


    file = dirs + station + '/' + 'Data' + str(year) + '.csv'
    weather = pd.read_csv(file, index_col=0)
    weather1 = pd.read_csv('/Users/liyunan/Data/02weather_data/AdconData/Rainfall/' + station + '/' + 'Data' + str(
        year - 1) + '.csv', index_col=0)
    weather = pd.concat([weather1,weather])
    weather = weather[weather['Date'].isin(list(df['Date']))]
    print(weather)


    # df['Rainfall'] = rainlist
    # df.to_csv('./DailyData/'+str(cropinfor['CTFieldID'][i])+'_'+
    #                  str(cropinfor['Cropping_years'][i])+'.csv')
    # result = pd.concat([df,result])

# result.to_csv('GVMI_NDMI_Data.csv')