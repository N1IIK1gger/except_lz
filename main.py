from df_processor import DataFrameProcessor 

def main(): 
    processor = DataFrameProcessor('var2.csv') 
    df = processor.process_dataframe() 
    
    if df is not None: 
        print("Чтение датафрейма завершено успешно.")
        print("Первые 5 строк таблицы:")
        print(df.head()) 
    else: 
        print("Не удалось обработать данные.")

if __name__ == "__main__":
    main()