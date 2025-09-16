# 将dataframe按照80万一个sheet在本地生成excel文件
def dataframe_to_excel(df, path):
    import os
    import pandas as pd
    import math as m

    # 导出文件名称
    n = '\\' + input('导出文件命名：')
    ## 获取桌面路径
    #path = os.path.join(os.path.expanduser("~"), 'Desktop')
    # 在指定路径创建一个excel文件
    excel_file = pd.ExcelWriter(path + n + '.xlsx')

    # 以80万行为一个sheet，用SQL结果除80万后向上取整，判断需要几个sheet
    sheet_num = m.ceil(df.iloc[:, 0].size / 800000)
    print('需要拆分sheet数量：' + str(sheet_num))

    # 循环切割80万数据入每一个sheet
    rs = 0
    re = 800000
    for i in range(0, sheet_num):
        sn = 'sheet' + str(i + 1)
        print(sn + '获取中...')
        df[rs:re].to_excel(excel_file, sheet_name=sn, index=False)
        rs = re
        re = re + 800000

    print('数据获取完成，开始传入excel...')

    excel_file._save()

    print('已完成！')