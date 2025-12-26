import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from datetime import date

df=pd.read_csv("fitness_activities.csv")


df["date"]=df["date"].astype(date)

print(df)

date1=date(input("Enter date(In formate yyyy-mm-dd)".split("-")))

activity= input("Enter Activity Type")

duration=int(input("Enter duration"))

calories=int(input("Enter calories Burned"))

if duration and calories >=0:
     new_row = {
     "Activity Types":activity, 
     "Duration (Minutes)":duration ,
     "Calories Burned": calories
      }
     df.loc[len(df)]=new_row
     df.to_csv("fitness_activities.csv", index=False)

else:

 print("invalid input!")

class FitnessTracker:

    def log_activity(self, activity_types, duration, calories):
        new_activity = {
            "date": date.today().strftime("%Y-%m-%d"),
            "Activity Types": activity_types,
            "Duration (Minutes)": duration,
            "Calories Burned": calories
        }
        df.loc[len(df)] = new_activity
        df.to_csv(df, index=False)
        print(" New fitness activity logged into dataset")

    def calculate_metrics(self):
        self.csv=df
        self.csv.describe()


    def filter_activities(self, condition):
        self.df=df
        df=self.df.copy()
        if "type" in condition:
            df = df[df["Activity Types"].str.lower() == condition["type"].lower()]
        if "start_date" in condition and "end_date" in condition:
            df["date"] = pd.to_datetime(df["date"])
            start = pd.to_datetime(condition["start_date"])
            end = pd.to_datetime(condition["end_date"])
            df = df[(df["date"] >= start) & (df["date"] <= end)]
        return df

    def generate_report(self):
        self.df=df
        if self.df.empty:
            print(" No fitness data available.")
            return
        total_activities = len(self.df)
        total_duration = self.df["Duration (Minutes)"].sum()
        total_calories = self.df["Calories Burned"].sum()
        activity_summary = (
            self.df.groupby("Activity Types")
            .agg(
                Sessions=("Activity Types", "count"),
                Total_Duration_Min=("Duration (Minutes)", "sum"),
                Total_Calories=("Calories Burned", "sum")
            )
            .reset_index()
        )
        print("\nFITNESS ACTIVITY REPORT")
        print("-" * 35)
        print(f"Total Activities Logged : {total_activities}")
        print(f"Total Duration (min)    : {total_duration}")
        print(f"Total Calories Burned  : {total_calories}")
        print("\nActivity-wise Summary")
        print(activity_summary.to_string(index=False))

act_type=input("Enter type of activity")
start_date=input("enter start_date ")
end_date=input("Enter end date")

obj=FitnessTracker()
obj.log_activity()
obj.generate_report()
class Pandas :
  def data_check(self):  
    self.df=df
    print("Checking Null values",self.df.isna().sum())
  def datefill(self):
      self.date=date(input("enter date to fill null dates "))
      self.df=df
      if self.df["date"].isna.sum() > 0:
         self.df["date"].fillna(self.date)
      else:
        print(self.df["date"],"Has no null values")
  def calories_fill(self):
    self.df=df
    if self.df["calories"].isna.sum() > 0:
      self.df.fillna(df["calories"].mean(),inplace=True)
      print("calories Filled by Mean")
    else:
       print("Calories have no null value")
  def group_data(self):
     self.df=df
     duration_by_act=self.df.groupby("Activity Types")["Duration (Minutes)"].sum()
     print(duration_by_act)
     duration_by_date=self.df.groupby("date")["Calories Burned"].sum()
     print(duration_by_date)

class DataVisualization(Pandas):
    def plot_grouped_bar_chart(self, metric="Calories Burned"):
        self.df=df
        if self.df.empty:
            print("No data available to plot.")
            return
        grouped_data = (
            self.df
            .groupby("Activity Types")[metric]
            .sum()
            .sort_values(ascending=False)
        )
        plt.figure()
        grouped_data.plot(kind="bar")
        plt.xlabel("Activity Types")
        plt.ylabel(metric)
        plt.title(f"{metric} by Activity Type")
        plt.tight_layout()
        plt.show()