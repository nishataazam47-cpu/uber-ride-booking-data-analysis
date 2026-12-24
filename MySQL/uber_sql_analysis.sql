-- How many customers have booked only once, and how many have booked multiple times?

WITH Customer_Bookings AS (
    SELECT 
        Customer_id,
        COUNT(Booking_id) AS Total_Booking,
        CASE
            WHEN COUNT(Booking_id) = 1 THEN 'Single-Booking'
            WHEN COUNT(Booking_id) > 1 THEN 'Repeat-Booking'
        END AS Customer_type
    FROM uber_ride_bookings_new
    GROUP BY Customer_id
)

SELECT
    Customer_type,
    COUNT(Customer_id) AS Total_Customers
FROM Customer_Bookings
GROUP BY Customer_type;

-- Who are the top 10 customers based on their total spending on completed rides?

SELECT 
customer_id,
SUM(Booking_value) AS Total_spending
FROM uber_ride_bookings_new
WHERE Booking_status='Completed'
GROUP BY customer_id
ORDER BY SUM(Booking_value) DESC
LIMIT 10;

-- What percentage of total completed-ride revenue comes from repeat customers?

WITH customer_details AS(

SELECT
customer_id,
COUNT(Booking_id) AS Total_booking,
SUM(Booking_value) AS Total_revenue,
(CASE
	WHEN COUNT(Booking_id) > 1 THEN 'repeat_customer'
    ELSE 'non_repeat_customer'
END) AS customer_type
FROM uber_ride_bookings_new
WHERE Booking_status='Completed'
GROUP BY customer_id
) 

SELECT
    SUM(CASE
        WHEN customer_type = 'repeat_customer'
        THEN Total_revenue
        ELSE 0
    END) AS Repeat_Revenue,

    SUM(Total_revenue) AS Total_Revenue,

    (SUM(CASE
        WHEN customer_type = 'repeat_customer'
        THEN Total_revenue
        ELSE 0
    END) / SUM(Total_revenue)) * 100 AS Repeat_Revenue_Percentage

FROM customer_details;

-- Which vehicle type generates the highest revenue per kilometre from completed rides?

SELECT 
Vehicle_type,
SUM(Booking_value) AS Total_booking_value,
SUM(ride_distance) 	AS Total_ride_distance,
SUM(Booking_value) / NULLIF(SUM(ride_distance), 0) AS Revenue_per_KM
FROM uber_ride_bookings_new
WHERE Booking_status='Completed'
GROUP BY Vehicle_type
ORDER BY SUM(ride_distance) DESC

-- Find all completed rides whose booking value is higher than the average booking value of completed rides.

SELECT 
customer_id,
Vehicle_type,
Booking_value AS Total_booking
FROM uber_ride_bookings_new
WHERE Booking_status='Completed' AND Booking_value > (SELECT
							 AVG(Booking_value) AS avg_booking_value
                             FROM uber_ride_bookings_new
                             WHERE Booking_status='Completed')

-- How does average customer waiting time (Avg VTAT) differ between completed and cancelled bookings?

SELECT
    Booking_status,
    COUNT(Booking_id) AS Total_Bookings,
    ROUND(AVG(Avg_VTAT), 2) AS Average_VTAT
FROM uber_ride_bookings_new
WHERE Booking_status IN ('Completed', 'Cancelled by Customer')
GROUP BY Booking_status;  

-- Which pickup locations have the highest customer cancellation rate?

SELECT
    Pickup_Location,
    COUNT(Booking_id) AS Total_Booking,
    SUM(CASE
        WHEN `Cancelled Rides by Customer` = 1 THEN 1
        ELSE 0
    END) AS Customer_Cancellations,
    ROUND(
        SUM(CASE
            WHEN `Cancelled Rides by Customer` = 1 THEN 1
            ELSE 0
        END) / COUNT(Booking_id) * 100, 2
    ) AS Cancellation_Rate
FROM uber_ride_bookings_new
GROUP BY Pickup_Location
ORDER BY Cancellation_Rate DESC;

-- Which vehicle types have the largest difference between average customer ratings and average driver ratings?

SELECT
Vehicle_type,
ROUND(AVG(Customer_Rating),2) AS Average_Customer_Rating,
ROUND(AVG(Driver_Rating),2) AS Average_Driver_Rating,
ROUND(AVG(Customer_Rating) - AVG(Driver_Rating), 2) AS Rating_Difference
FROM uber_ride_bookings_new
GROUP BY Vehicle_type
ORDER BY Rating_Difference DESC;

-- Rank customers based on their total spending on completed rides. Customers with equal spending should receive the same rank.

WITH customer_wise_spending AS (
SELECT
customer_id,
COUNT(booking_id) AS Total_Completed_Rides,
SUM(Booking_value) AS Total_Spending
FROM uber_ride_bookings_new
WHERE Booking_status ='Completed'
GROUP BY customer_id)

SELECT 
customer_id,
Total_Completed_Rides,
Total_Spending,
DENSE_RANK() OVER(ORDER BY Total_Spending DESC) AS Customer_Rank
FROM customer_wise_spending

-- Divide customers into three groups based on their total completed-ride spending:

WITH customer_details AS (
    SELECT
        customer_id,
        SUM(Booking_value) AS Total_spending
    FROM uber_ride_bookings_new
    WHERE Booking_status = 'Completed'
    GROUP BY customer_id
),

customer_segments AS (
    SELECT
        customer_id,
        Total_spending,
        NTILE(3) OVER(ORDER BY Total_spending DESC) AS Spending_group
    FROM customer_details
)

SELECT
    customer_id,
    Total_spending,
    CASE
        WHEN Spending_group = 1 THEN 'High Value'
        WHEN Spending_group = 2 THEN 'Medium Value'
        WHEN Spending_group = 3 THEN 'Low Value'
    END AS Customer_Segment
FROM customer_segments
ORDER BY Total_spending DESC;