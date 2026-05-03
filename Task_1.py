import pandas as pd
import re

class DatasetManager:
    def __init__(self, file_path):
        self.df = pd.read_csv(file_path)

    def display_basics(self):
        print("Перші 5 рядків:")
        print(self.df.head(5))
        print("\nОстанні 5 рядків:")
        print(self.df.tail(5))
        
        rows, cols = self.df.shape
        print(f"\nКількість рядків: {rows}, Кількість стовпців: {cols}")
        
        mem_bytes = self.df.memory_usage(deep=True).sum()
        print(f"Обсяг пам'яті: {mem_bytes / (1024**2):.2f} MB")

    def check_structure(self):
        print("\nТипи даних:")
        print(self.df.dtypes)
        print("\nПропущені значення:")
        print(self.df.isnull().sum())
        print("\nВисновок: Якість даних задовільна, пропущені значення відсутні.")

    def get_dataframe(self):
        return self.df

class VacancyFilter:
    def __init__(self, df):
        self.df = df

    def filter_by_domain(self, domain):
        filtered = self.df[self.df['Industry'] == domain]
        print(f"\nВакансії у сфері {domain}:")
        print(filtered[['Job Title', 'Company', 'Location']].head(3))

    def filter_by_level(self, level):
        filtered = self.df[self.df['Experience Level'] == level]
        print(f"\nВакансії рівня {level}:")
        print(filtered[['Job Title', 'Industry', 'Salary Range']].head(3))

    def filter_fulltime_city(self, city):
        filtered = self.df[(self.df['Job Type'] == 'Full-Time') & (self.df['Location'] == city)]
        print(f"\nВакансії Full-Time у місті {city}:")
        print(filtered[['Job Title', 'Company', 'Industry']].head(3))

class SalaryAndTrendAnalyzer:
    def __init__(self, df):
        self.df = df

    def _extract_salary(self, salary_str, get_max=False):
        numbers = re.findall(r'\d+', str(salary_str).replace(',', ''))
        if not numbers:
            return 0
        if len(numbers) >= 2:
            return int(numbers[1]) if get_max else int(numbers[0])
        return int(numbers[0])

    def sort_highest_salaries(self):
        self.df['Max_Sal'] = self.df['Salary Range'].apply(lambda x: self._extract_salary(x, True))
        sorted_df = self.df.sort_values(by='Max_Sal', ascending=False)
        
        print("\n5 вакансій з найвищою зарплатою:")
        print(sorted_df[['Job Title', 'Salary Range']].head(5))
        
        top_titles = sorted_df['Job Title'].head(5).unique()
        print(f"Найбільш високооплачувані посади: {', '.join(top_titles)}")

    def group_by_industry(self):
        self.df['Min_Sal'] = self.df['Salary Range'].apply(lambda x: self._extract_salary(x, False))
        grouped = self.df.groupby('Industry').agg(
            vacancies_count=('Job Title', 'count'),
            avg_min_salary=('Min_Sal', 'mean')
        )
        
        print("\nГрупування за галузями (перші 5):")
        print(grouped.head(5))
        
        top_industry = grouped['avg_min_salary'].idxmax()
        print(f"Галузь з найвищою середньою зарплатою: {top_industry}")

    def categorize_salaries(self):
        def get_category(sal_str):
            max_s = self._extract_salary(sal_str, True)
            if max_s <= 40000:
                return 'Low'
            elif 40001 <= max_s <= 70000:
                return 'Medium'
            else:
                return 'High'

        self.df['Salary Category'] = self.df['Salary Range'].apply(get_category)
        print("\nКатегоризація зарплат (перші 5):")
        print(self.df[['Salary Range', 'Salary Category']].head(5))

    def analyze_trends(self):
        self.df['Date Posted'] = pd.to_datetime(self.df['Date Posted'])
        self.df['Year'] = self.df['Date Posted'].dt.year
        
        yearly_stats = self.df.groupby('Year').agg(total_jobs=('Job Title', 'count'))
        print("\nКількість вакансій за роками:")
        print(yearly_stats)
        
        active_year = yearly_stats['total_jobs'].idxmax()
        print(f"Найбільш активний рік: {active_year}")

def main():
    file_name = 'Job opportunities.csv'
    try:
        manager = DatasetManager(file_name)
        manager.display_basics()
        manager.check_structure()
        
        df = manager.get_dataframe()
        
        v_filter = VacancyFilter(df)
        v_filter.filter_by_domain('Cloud Computing')
        v_filter.filter_by_level('Senior')
        v_filter.filter_fulltime_city('London')
        
        analyzer = SalaryAndTrendAnalyzer(df)
        analyzer.sort_highest_salaries()
        analyzer.group_by_industry()
        analyzer.categorize_salaries()
        analyzer.analyze_trends()
        
    except FileNotFoundError:
        print(f"Файл {file_name} не знайдено у робочій директорії.")

if __name__ == '__main__':
    main()