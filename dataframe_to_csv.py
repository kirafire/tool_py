# 将dataframe在本地生成csv文件
import pandas as pd

def dataframe_to_csv(df, path):
    # 导出文件名称
    n = '\\' + input('导出文件命名：') + '.csv'
    df.to_csv(path + n, index = False, encoding="utf-8-sig")