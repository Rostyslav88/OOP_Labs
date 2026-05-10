import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import re

class DatasetHandler:
    def __init__(self, file_path):
        self.file_path = file_path
        self.dataframe = None

    def load_and_preprocess(self):
        self.dataframe = pd.read_csv(self.file_path)
        self.dataframe['Average Salary'] = self.dataframe['Salary Range'].apply(self._extract_average_salary)
        self.dataframe['Date Posted'] = pd.to_datetime(self.dataframe['Date Posted'])
        self.dataframe['Year'] = self.dataframe['Date Posted'].dt.year
        return self.dataframe

    def _extract_average_salary(self, salary_string):
        extracted_nums = re.findall(r'\d+', str(salary_string))
        if len(extracted_nums) >= 2:
            return (float(extracted_nums[0]) + float(extracted_nums[1])) / 2
        elif len(extracted_nums) == 1:
            return float(extracted_nums[0])
        return np.nan

class SeabornVisualizer:
    def __init__(self, df):
        self.df = df
        sns.set_theme(style="whitegrid")

    def render_bar_chart(self):
        plt.figure(figsize=(10, 6))
        sns.barplot(x='Experience Level', y='Average Salary', data=self.df, palette='muted', errorbar=None)
        plt.title('Середня зарплата залежно від рівня досвіду')
        plt.xticks(rotation=15)
        plt.tight_layout()
        plt.show()

    def render_box_chart(self):
        plt.figure(figsize=(14, 7))
        sns.boxplot(x='Industry', y='Average Salary', data=self.df, palette='pastel')
        plt.title('Розподіл зарплат за галузями')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()

    def render_heat_map(self):
        plt.figure(figsize=(12, 8))
        contingency_table = pd.crosstab(self.df['Industry'], self.df['Experience Level'])
        sns.heatmap(contingency_table, annot=True, cmap='YlGnBu', fmt='d')
        plt.title('Кількість вакансій на перетині галузей та рівня досвіду')
        plt.tight_layout()
        plt.show()

    def render_scatter_chart(self):
        plt.figure(figsize=(10, 6))
        sns.scatterplot(x='Year', y='Average Salary', hue='Experience Level', data=self.df, alpha=0.7, palette='deep')
        plt.title('Динаміка зміни зарплат по роках')
        plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.tight_layout()
        plt.show()

    def render_pair_plot(self):
        target_columns = self.df[['Average Salary', 'Year', 'Experience Level']]
        sns.pairplot(target_columns, hue='Experience Level', palette='husl')
        plt.suptitle('Парні графіки для аналізу взаємозв\'язків', y=1.02)
        plt.show()

if __name__ == "__main__":
    handler = DatasetHandler('Job opportunities.csv')
    processed_data = handler.load_and_preprocess()

    visualizer = SeabornVisualizer(processed_data)
    visualizer.render_bar_chart()
    visualizer.render_box_chart()
    visualizer.render_heat_map()
    visualizer.render_scatter_chart()
    visualizer.render_pair_plot()