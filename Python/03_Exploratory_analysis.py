import pandas as pd
from pathlib import Path

project_root=Path(__file__).resolve().parent.parent

file_path=project_root/"Dataset"/"Cleaned"/"uber_Cleaned_data.xlsx"

df=pd.read_excel(file_path)

# print(df.head(5))

# Question 1: Booking Status Distribution

Total_Booking=df["Booking Status"].value_counts()

percentage=((Total_Booking/len(df))* 100).round(2)

result=pd.DataFrame({
    "Total_Booking":Total_Booking,
    "percentage": percentage
})

print(result)

# Question 2: Vehicle Type Analysis

Total_Booking=df["Vehicle Type"].value_counts()

percentage=((Total_Booking/len(df))*100).round(2)

result1=pd.DataFrame({
    "Total_Booking": Total_Booking,
    "percentage": percentage
})

print(result1)

# Question 3: Top 10 Pickup Locations

Total_Booking=df["Pickup Location"].value_counts()

percentage=((Total_Booking/len(df))*100).round(2)

result2=pd.DataFrame({
    "Total_Booking": Total_Booking,
    "percentage": percentage
})

print(result2.head(10))


#  Question 4: Top 10 Drop Locations

Total_Booking=df["Drop Location"].value_counts()

percentage=((Total_Booking/len(df))*100).round(2)

result3=pd.DataFrame({
    "Total_Booking": Total_Booking,
    "percentage": percentage
})

print(result3.head(10))

# Question 5: Peak Booking Hours Analysis

df["Time"] = pd.to_datetime(
    df["Time"].astype(str),
    format="%H:%M:%S",
    errors="coerce"
)

df["Hour"] = df["Time"].dt.hour

Total_Booking = df["Hour"].value_counts().sort_index()

result4 = pd.DataFrame({
    "Total_Booking": Total_Booking
})

print(result4.sort_values(
    by="Total_Booking",
    ascending=False
).head(5))

# Question 6. Monthly Booking Trends

df["Month"]=df["Date"].dt.month

Total_Booking=df["Month"].value_counts().sort_index()

percentage_booking=(((Total_Booking/len(df)))*100).round(2)

result5=pd.DataFrame({
    "Total_Booking":Total_Booking,
    "percentage_booking": percentage_booking
})

print(result5.sort_values(
    by="Total_Booking",
    ascending=False
))


# Question 7. Booking Status by Vehicle Type

Total_Booking=df.groupby("Vehicle Type")["Booking Status"].value_counts().sort_index()

result6=Total_Booking.reset_index(name="Total_Booking")

print(result6)

# Question 8. Customer vs Driver Cancellation Analysis

total_customer_cancelled=df["Cancelled Rides by Customer"].sum()

total_driver_cancelled=df["Cancelled Rides by Driver"].sum()

percentage_customer_cancellation=((total_customer_cancelled/len(df))*100).round(2)

percentage_driver_cancellation=((total_driver_cancelled/len(df))*100).round(2)

result7=pd.DataFrame({
    
    "Total_Customer_Cancelled": [total_customer_cancelled],
    "Percentage_Customer_Cancellation": [percentage_customer_cancellation],
    "Total_Driver_Cancelled": [total_driver_cancelled],
    "Percentage_Driver_Cancellation": [percentage_driver_cancellation]
})
print(result7)


# Question 9. Cancellation Reasons Analysis

Customer_cancellation_reasons= df["Reason for cancelling by Customer"].value_counts().drop("Not Applicable")

each_cancellation_percentage1=((Customer_cancellation_reasons/10500)*100).round(2)

Driver_Cancellation_Reason=df["Driver Cancellation Reason"].value_counts().drop("Not Applicable")

each_cancellation_percentage2=((Driver_Cancellation_Reason/27000)*100).round(2)


result_customer = pd.DataFrame({
    "Total_Cancellations": Customer_cancellation_reasons,
    "Percentage": each_cancellation_percentage1
})

print(result_customer)

result_driver = pd.DataFrame({
    "Total_Cancellations": Driver_Cancellation_Reason,
    "Percentage": each_cancellation_percentage2
})

print(result_driver)


# Question 10. Incomplete Rides Analysis

Incomplete_ride_reason=df["Incomplete Rides Reason"].value_counts().drop("Not Applicable")

total_incomplete_rides = df["Incomplete Rides"].sum()

percent_reason = (
    Incomplete_ride_reason / total_incomplete_rides * 100).round(2)

result9=pd.DataFrame({
    "Total_incomplete_ride": Incomplete_ride_reason,
    "percent_reason": percent_reason
})

print(result9)



