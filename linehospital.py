import pandas as pd
import matplotlib.pyplot as plt
try:
    df = pd.read_csv('hospital_data.csv')
    cost_series = df['Bill']
    date_series = df['Admission_Date']
    print("\n Original Bill series: ")
    print(cost_series)
    print("\n Original Date series: ")
    print(date_series)
    print("\n Fill the Missing Bill value with median before plotting? (yes/no): ")
    fill_confirm = input().strip().lower()
    print("convert ADMISSION DATE to DD/MM/YYYY for display? (yes/no): ")
    data_format_confirm = input().strip().lower()
    if fill_confirm == 'yes':
        median_cost = cost_series.median()
        cleaned_cost_series = cost_series.fillna(median_cost)
        print(cleaned_cost_series)
    else:
        print('\n No changes to medical cost.')
    cleaned_date_series = pd.to_datetime(date_series,format='%Y-%m-%d',errors='coerce')
    if data_format_confirm == 'yes':
        display_dates = cleaned_date_series.dt.strftime('%d-%m-%Y')
    else:
        display_dates = cleaned_date_series
    plt.figure(figsize=(10,6))
    plt.plot(cleaned_date_series,cleaned_cost_series,marker='o',ls='-',color = 'blue')
    plt.title("medical cost over admission dates")
    plt.xlabel("Admission date")
    plt.ylabel("medical cost($)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()                
    if fill_confirm=='yes' or data_format_confirm =='yes':
        df['Bill'] = cleaned_cost_series
        df['Admission_Date'] = display_dates if data_format_confirm =='yes' else cleaned_date_series
        df.to_csv("hospital_data.csv",index=False)
        print("\n Updated csv saved in file")
    else:
        print("\n not updated")
except FileNotFoundError:
    print("Error:file not found")
except ValueError:
    print("error: invalid date format ({e}).")