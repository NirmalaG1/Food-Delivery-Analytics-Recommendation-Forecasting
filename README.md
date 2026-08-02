# Food-Delivery-Analytics-Recommendation-Forecasting


A food delivery company wants to analyze customer ordering behavior, identify popular food combinations, recommend relevant food items, and forecast future order demand. Using the provided dataset, perform data analysis, market basket analysis, recommendation generation, and sales forecasting to support business decision-making.

Dataset: food_delivery_analytics.csv

Project Tasks

Task 1 – Data Loading & Exploration 

●	Load dataset using Pandas

●	Perform:

○	head(), tail()
○	shape, columns
○	info(), dtypes
○	describe()
○	value_counts()

Analyze:

●	Total orders
●	Unique customers
●	Unique restaurants
●	Orders by city

Task 2 – Data Cleaning & Preparation 

●	Handle missing values
●	Remove duplicates
●	Validate Quantity, OrderValue, TotalAmount
●	Convert OrderDate to datetime

●	Create:
○	Year
○	Month
○	Weekday

Task 3 – Exploratory Data Analysis 

Analyze:

●	Top food items by revenue
●	Top restaurants
●	Top customers
●	Revenue by city
●	Payment method distribution
●	Customer ratings

Task 4 – Association Rule Learning (Apriori) 

●	Create transaction baskets
●	Generate frequent itemsets
●	Generate association rules
●	Calculate:

○	Support
○	Confidence
○	Lift

●	Identify:

○	Frequently purchased food combinations

Task 5 – Recommendation System 

Build a recommendation function using Apriori results.

Example:

	recommend("Burger")
Output:
	Fries
Soft Drink
Wrap

Task 6 – Time Series Forecasting 

●	Aggregate monthly orders/sales

●	Analyze trends and seasonality

●	Build an ARIMA model

●	Forecast next 3 months


Task 7 – API & Deployment 

●	Create a recommendation API using Flask/FastAP
I
●	Create Dockerfile and requirements.txt
●	Run the application using Docker


