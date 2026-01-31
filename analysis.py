import pandas as pd

# Load final dataset
df = pd.read_csv("final_food_delivery_dataset.csv")

# Convert date column
df["order_date"] = pd.to_datetime(df["order_date"], dayfirst=True)

print("===== BASIC COUNTS =====")

# 1. Total orders by Gold members
gold_orders = df[df["membership"] == "Gold"].shape[0]
print("Gold member orders:", gold_orders)

# 2. Total revenue from Hyderabad
hyd_revenue = round(df[df["city"] == "Hyderabad"]["total_amount"].sum())
print("Hyderabad revenue:", hyd_revenue)

# 3. Distinct users
distinct_users = df["user_id"].nunique()
print("Distinct users:", distinct_users)

# 4. Average order value for Gold members
avg_gold_order = round(df[df["membership"] == "Gold"]["total_amount"].mean(), 2)
print("Avg order value (Gold):", avg_gold_order)

# 5. Orders with rating >= 4.5
high_rating_orders = df[df["rating"] >= 4.5].shape[0]
print("Orders with rating >= 4.5:", high_rating_orders)

print("\n===== CITY & CUISINE ANALYSIS =====")

# 6. City with highest revenue from Gold members
top_gold_city = (
    df[df["membership"] == "Gold"]
    .groupby("city")["total_amount"]
    .sum()
    .idxmax()
)
print("Top revenue city among Gold members:", top_gold_city)

# 7. Orders in top Gold city
gold_city_orders = df[
    (df["membership"] == "Gold") & (df["city"] == top_gold_city)
].shape[0]
print("Gold orders in top city:", gold_city_orders)

# 8. Cuisine with highest average order value
top_avg_cuisine = df.groupby("cuisine")["total_amount"].mean().idxmax()
print("Cuisine with highest average order value:", top_avg_cuisine)

# 9. Cuisine with lowest number of restaurants
low_rest_cuisine = df.groupby("cuisine")["restaurant_name_y"].nunique().idxmin()
print("Cuisine with lowest restaurant count:", low_rest_cuisine)

print("\n===== USER & MEMBERSHIP =====")

# 10. Percentage of orders by Gold members
gold_percentage = round((gold_orders / df.shape[0]) * 100)
print("Percentage of orders by Gold members:", gold_percentage, "%")

# 11. Users with total spend > 1000
user_spend = df.groupby("user_id")["total_amount"].sum()
users_above_1000 = (user_spend > 1000).sum()
print("Users with total spend > 1000:", users_above_1000)

print("\n===== RATING & RESTAURANT =====")

# 12. Rating range with highest revenue
def rating_bucket(r):
    if 3.0 <= r <= 3.5:
        return "3.0 – 3.5"
    elif 3.6 <= r <= 4.0:
        return "3.6 – 4.0"
    elif 4.1 <= r <= 4.5:
        return "4.1 – 4.5"
    else:
        return "4.6 – 5.0"

df["rating_range"] = df["rating"].apply(rating_bucket)
top_rating_range = df.groupby("rating_range")["total_amount"].sum().idxmax()
print("Highest revenue rating range:", top_rating_range)

# 13. Restaurant with highest avg order value (<20 orders)
rest_stats = (
    df.groupby("restaurant_name_x")
    .agg(avg_order=("total_amount", "mean"),
         orders=("order_id", "count"))
)
top_restaurant = rest_stats[rest_stats["orders"] < 20]["avg_order"].idxmax()
print("High AOV restaurant (<20 orders):", top_restaurant)

print("\n===== COMBINATION ANALYSIS =====")

# 14. Revenue combinations (restricted options)
options = [
    ("Gold", "Indian"),
    ("Gold", "Italian"),
    ("Regular", "Indian"),
    ("Regular", "Chinese")
]

combo_revenue = {}
for m, c in options:
    combo_revenue[f"{m} + {c}"] = df[
        (df["membership"] == m) & (df["cuisine"] == c)
    ]["total_amount"].sum()

best_combo = max(combo_revenue, key=combo_revenue.get)
print("Highest revenue combination:", best_combo)

print("\n===== TIME ANALYSIS =====")

# 15. Quarter with highest revenue
df["quarter"] = df["order_date"].dt.quarter
top_quarter = df.groupby("quarter")["total_amount"].sum().idxmax()
print("Highest revenue quarter: Q" + str(top_quarter))
