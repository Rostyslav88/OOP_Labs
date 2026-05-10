import sqlite3
import pandas as pd

class DatabaseManager:
    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)

    def load_data(self, csv_file, table_name):
        df = pd.read_csv(csv_file)
        
        df[['Min Salary', 'Max Salary']] = df['Salary Range'].str.replace('£', '').str.replace(',', '').str.split('-', expand=True).astype(float)
        df['Year'] = pd.to_datetime(df['Date Posted']).dt.year
        
        df.to_sql(table_name, self.conn, if_exists='replace', index=False)

        skills = df[['Job Title', 'Required Skills']].copy()
        skills['Required Skills'] = skills['Required Skills'].astype(str).str.split(',')
        skills = skills.explode('Required Skills')
        skills['Required Skills'] = skills['Required Skills'].str.strip()
        
        skills.to_sql('skills_table', self.conn, if_exists='replace', index=False)

    def close_connection(self):
        self.conn.close()

class QueryExecutor:
    def __init__(self, connection):
        self.conn = connection

    def fetch_data(self, query):
        print(pd.read_sql(query, self.conn))
        print("-" * 60)

    def task_2_basic(self):
        self.fetch_data("SELECT * FROM jobs LIMIT 10")
        self.fetch_data("SELECT * FROM jobs WHERE `Required Skills` LIKE '%SQL%'")
        self.fetch_data("SELECT DISTINCT Location, Company FROM jobs")

    def task_3_analytical(self):
        self.fetch_data("SELECT `Experience Level`, AVG(`Min Salary`) as Avg_Salary FROM jobs GROUP BY `Experience Level`")
        self.fetch_data("SELECT `Experience Level`, COUNT(*) as Job_Count FROM jobs GROUP BY `Experience Level`")
        self.fetch_data("SELECT MIN(`Min Salary`) as Min_Sal, MAX(`Max Salary`) as Max_Sal FROM jobs")

    def task_4_aggregate(self):
        self.fetch_data("SELECT Industry, COUNT(*) as Jobs_Over_50k FROM jobs WHERE `Min Salary` > 50000 GROUP BY Industry")
        self.fetch_data("SELECT Industry, AVG(`Min Salary`) as Avg_Ind_Salary FROM jobs GROUP BY Industry")

    def task_5_complex(self):
        self.fetch_data("SELECT Location, `Experience Level`, COUNT(*) as Total_Jobs FROM jobs GROUP BY Location, `Experience Level`")
        self.fetch_data("SELECT Industry, `Job Type`, COUNT(*) as Total_Jobs FROM jobs GROUP BY Industry, `Job Type`")
        self.fetch_data("SELECT Location, `Experience Level`, AVG(`Min Salary`) as Avg_Salary FROM jobs GROUP BY Location, `Experience Level`")

    def task_6_extra(self):
        self.fetch_data("SELECT `Job Title`, Company, `Max Salary` FROM jobs ORDER BY `Max Salary` DESC LIMIT 5")
        self.fetch_data("SELECT `Required Skills`, COUNT(*) as Demand FROM skills_table GROUP BY `Required Skills` ORDER BY Demand DESC")
        self.fetch_data("SELECT Company, COUNT(*) as Postings FROM jobs WHERE Year = 2023 GROUP BY Company ORDER BY Postings DESC")


if __name__ == "__main__":
    db = DatabaseManager('jobs_data.db')
    db.load_data('Job opportunities.csv', 'jobs')

    executor = QueryExecutor(db.conn)
    
    print("ЗАВДАННЯ 2:")
    executor.task_2_basic()
    
    print("ЗАВДАННЯ 3:")
    executor.task_3_analytical()
    
    print("ЗАВДАННЯ 4:")
    executor.task_4_aggregate()
    
    print("ЗАВДАННЯ 5:")
    executor.task_5_complex()
    
    print("ЗАВДАННЯ 6:")
    executor.task_6_extra()

    db.close_connection()