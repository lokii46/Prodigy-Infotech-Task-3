
import sqlite3

conn = sqlite3.connect("store.db")
c = conn.cursor()

c.execute('''CREATE TABLE IF NOT EXISTS products
             (id INTEGER PRIMARY KEY, name TEXT, description TEXT, price REAL, image TEXT)''')

products = [
    ("Rice Bag", "Premium quality rice", 1200, "https://via.placeholder.com/150"),
    ("Cooking Oil", "Healthy sunflower oil", 250, "https://via.placeholder.com/150"),
    ("Sugar", "Refined white sugar", 45, "https://via.placeholder.com/150"),
    ("Tea Powder", "Strong flavored tea", 180, "https://via.placeholder.com/150")
]

c.executemany("INSERT INTO products (name, description, price, image) VALUES (?,?,?,?)", products)
conn.commit()
conn.close()
