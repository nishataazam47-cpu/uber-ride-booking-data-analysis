                                           Exploratory Data Analysis (EDA) Findings



1.Project Overview

--> Dataset :- Uber_cleaned_data

--> Total Booking :- 150000

--> Analysis Tool:- python(Pandas,seaborn,Matplotlib)

2.uber ride booking distribution

                             Date       Avg VTAT  ...  Driver Ratings  Customer Rating
count                      150000  139500.000000  ...    93000.000000     93000.000000
mean   2024-06-30 16:42:40.320000       8.456352  ...        4.230992         4.404584
min           2024-01-01 00:00:00       2.000000  ...        3.000000         3.000000
25%           2024-03-31 00:00:00       5.300000  ...        4.100000         4.200000
50%           2024-07-01 00:00:00       8.300000  ...        4.300000         4.500000
75%           2024-09-30 00:00:00      11.300000  ...        4.600000         4.800000
max           2024-12-30 00:00:00      20.000000  ...        5.000000         5.000000
std                           NaN       3.773564  ...        0.436871         0.437819

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

3.Booking Status Distribution

--> using pandas i found that 
                       Total_Booking  percentage
Booking Status                                  
Completed                      93000        62.0
Cancelled by Driver            27000        18.0
No Driver Found                10500         7.0
Cancelled by Customer          10500         7.0
Incomplete                      9000         6.0

--> conclusion
even though completed status is contribute largest in total booking and percentage of 62% but we should investigate 
why "Cancelled by Driver" is contributing in total booking with 27000 and percentage of 18%
we can decrease this number 
by:
--> by redusing range of booking so someone might ask why we do this the reason is 
if the customer who book a ride is not very much far from driver then probably driver can accept the ride so the reason is clear " may be customer is far from driver range"

--> second reason is may be a location that a customer set is not reachable by driver,try to identified that type of location try to set a proper landmark.

--> third reason may be a customer is not well,may be he/she drunk

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------

4.Vehicle Type Analysis

               Total_Booking  percentage
Vehicle Type                            
Auto                   37419       24.95
Go Mini                29806       19.87
Go Sedan               27141       18.09
Bike                   22517       15.01
Premier Sedan          18111       12.07
eBike                  10557        7.04
Uber XL                 4449        2.97

--> from this analysis we clearly see this booking total for each vechicle and its percentage and from this report we can say that "Auto" provide larger booking total as compare to other vechile and 2nd one is "Go Mini" provide 29806 so 
"Auto" and "Go Mini" is winner 
--> somethings we should analyse if "Auto" demand is higher then all other vehicle
then is  "Auto" availablity at that type of location is fulfilled


---------------------------------------------------------------------------------------------------------------------------------------------------------------------------

5.Top 10 Pickup Locations

-->                   Total_Booking  percentage
Pickup Location                            
Khandsa                     949        0.63
Barakhamba Road             946        0.63
Saket                       931        0.62
Badarpur                    921        0.61
Pragati Maidan              920        0.61
Madipur                     919        0.61
AIIMS                       918        0.61
Mehrauli                    915        0.61
Dwarka Sector 21            914        0.61
Pataudi Chowk               907        0.60


--> first we should investigate that in pickup location availablity of driver
at time is very necessary if cutomer experience any long-wait-times and late communication then it might be possible that he/she can cancel booking

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------

6.Top 10 Drop Locations

                    Total_Booking  percentage
Drop Location                                
Ashram                        936        0.62
Basai Dhankot                 917        0.61
Lok Kalyan Marg               916        0.61
Narsinghpur                   913        0.61
Cyber Hub                     912        0.61
Kalkaji                       912        0.61
Kashmere Gate ISBT            909        0.61
Udyog Vihar                   906        0.60
Lajpat Nagar                  904        0.60
Madipur                       902        0.60




--> these are the top 10 drop location 
first we should investigate after droping which customer again booking ride at which time from that place so we can increase the avilability of driver at that place.

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------

7.Peak Booking Hours Analysis

      Total_Booking
Hour               
18            12397
19            11047
17            11044
16             9633
20             9630

we can easily say that at 6 pm,7pm and 5pm lots of booking happend so it might be due to 
customer who work in corporate sector returning to home , so there is opportunity for uber driver,avilability of driver at that particular time is very important and many student returning from colleges use uber auto for their nearest flat and hostel

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------

8.Monthly Booking Trends

       Total_Booking  percentage_booking
Month                                   
7              12897                8.60
1              12861                8.57
5              12778                8.52
3              12719                8.48
10             12651                8.43
8              12636                8.42
6              12440                8.29
11             12394                8.26

--> if we analyze using month we found that not too much outlier in total booking
their is stability
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------


9.Customer vs Driver Cancellation Analysis

   Total_Customer_Cancelled  Percentage_Customer_Cancellation  Total_Driver_Cancelled  Percentage_Driver_Cancellation
0                     10500                               7.0                   27000                            18.0


Some intersting things are here to investigate, that is booking cancelled by customer is very low but driver cancellation is quite high as compare to booking cancelled by customer

so there must be some issues with driver maybe communication region, maybe customer is not well, may be, 
maybe driver is busy in collecting another customers,there must be region that avilabilty of driver maybe low at praticular place

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------

10. Cancellation Reasons Analysis\

let analyze what's the matter behind cancellation by customer
so from analysis it is clearly visible that 
"Wrong Address" is the big reason then "change of plans" is the secondry region 

                                                   Total_cancellation
Driver is not moving towards pickup location       =  2335   
so           

so wrong address is playing some intersation role in cancellation

                                     Total_Cancellations  Percentage
Driver Cancellation Reason                                          
Customer related issue                              6837       25.32
The customer was coughing/sick                      6751       25.00
Personal & Car related issues                       6726       24.91
More than permitted people in there                 6686       24.76



so from this insight customer related issues play important role in cancellation by driver
customer is not well and
some time vehicle related issues we have to consider


---------------------------------------------------------------------------------------------------------------------------------------------------------------------------

11.Incomplete Rides Analysis

                         Total_incomplete_ride  percent_reason
Incomplete Rides Reason                                       
Customer Demand                           3040           33.78
Vehicle Breakdown                         3012           33.47
Other Issue                               2948           32.76

customer demand is not fulfilled 
vehicle breakdown is also reason 

we have to consider both reason try to resolve it as soon as possible.

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------



                                                                        Conclusion

             So,Overall things is that we should investigate driver cancellation reason deeply because this is the biggest reason for decreasing in revenue uber company must investigate this reason more deeply and proper driver availablity also matter in some situation after analyzing this data i can blindly say that uber must analyze this because uber driver and customer relation play some big role, if "Auto" produce largest booking as compared to another vehicle  then uber must investigate is auto availablity per customer is fulfilled or not  

             uber also investigate  driver cancellation rate which location and which type of location this rate is higher ad try to overcome this problem by:-

             --> by creating own landmark of uber for example if a customer belongs to any out of range area and rural type area, then uber company create a poster or any things that represent uber company and also work as a landmarks

             just like bus-stand uber can also make their own stand therefore a customer and driver could communicate more easily 
             this idea also promote uber company Like advertising and work as a proper landmark.






                                                                  
