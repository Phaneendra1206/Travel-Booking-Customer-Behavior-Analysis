import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Connect to MySQL
conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='Toyaja1',
    database='travel'
)

query = """
SELECT
    b.booking_id,
    c.name AS customer_name,
    p.destination,
    s.name AS season,
    b.num_people,
    b.status,
    f.rating
FROM bookings b
JOIN customers c ON b.customer_id = c.customer_id
JOIN packages p ON b.package_id = p.package_id
JOIN seasons s ON b.season_id = s.season_id
LEFT JOIN feedback f ON b.booking_id = f.booking_id;
"""

df = pd.read_sql(query, conn)
conn.close()

print(df.head())

# Plot 1: Bookings per Destination
plt.figure(figsize=(8,5))
sns.countplot(data=df, x='destination')
plt.title('Bookings per Destination')
plt.savefig('../outputs/bookings_per_destination.png')
plt.show()

# Plot 2: Booking Status
plt.figure(figsize=(6,4))
sns.countplot(data=df, x='status')
plt.title('Booking Status')
plt.savefig('../outputs/booking_status.png')
plt.show()

# Plot 3: Average Rating
avg_rating = df.groupby('destination')['rating'].mean()
plt.figure(figsize=(8,5))
avg_rating.plot(kind='bar')
plt.title('Average Rating per Destination')
plt.savefig('../outputs/avg_rating.png')
plt.show()
