import pandas as pd

class DataFrameProcessor: # Имя класса по PEP 8
    def __init__(self, file_name):
        self.file_name = file_name 
        self.kolonki = [
            'Участники гражданского оборота', 'Тип операции', 'Сумма операции', 
            'Вид расчета', 'Место оплаты', 'Терминал оплаты', 'Дата оплаты', 
            'Время оплаты', 'Результат операции', 'Cash-back', 'Сумма cash-back'
        ]
        
        self.types = { 
            'Участники гражданского оборота': object, 'Тип операции': object, 'Сумма операции': float, 
            'Вид расчета': object, 'Место оплаты': object, 'Терминал оплаты': object, 'Дата оплаты': object,
            'Время оплаты': object, 'Результат операции': object, 'Cash-back': object, 'Сумма cash-back': float
        }

    def process_dataframe(self): 
        try: 
            # Читаем файл с помощью pandas
            table = pd.read_csv(self.file_name, encoding='utf-8-sig') 

            # Проверка на пустой файл
            if table.empty: 
                print("Возникла следующая ошибка: датафрейм пуст.")
                return None 
        
            # Проверка структуры колонок
            correct_k = list(table.columns) 
            if correct_k != self.kolonki: 
                print("Ошибка: Структура файла не совпадает с ожидаемой!")
                print(f"Ожидали: {self.kolonki}") 
                print(f"Получили: {correct_k}") 
                return None

            # Приведение типов данных
            table = table.astype(self.types) 
            print("Сверка структуры пройдена успешно.")
            return table
            
        except FileNotFoundError: 
            print(f"Возникла следующая ошибка: [Errno 2] No such file or directory: '{self.file_name}'") 
            return None
        
        except Exception as e: 
            print(f"Произошла непредвиденная ошибка: {e}")
            return None