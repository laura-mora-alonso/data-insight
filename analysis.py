"""Generate the synthetic sales database and calculate KPIs with SQL."""
import sqlite3, csv, argparse
from pathlib import Path
ROOT=Path(__file__).parent
def load(path):
    conn=sqlite3.connect(path)
    conn.executescript("DROP TABLE IF EXISTS sales; CREATE TABLE sales(month TEXT,region TEXT,category TEXT,units INTEGER,price REAL,cost REAL);")
    with (ROOT/'sales.csv').open(encoding='utf-8') as f:
        conn.executemany("INSERT INTO sales VALUES (?,?,?,?,?,?)",[(r['month'],r['region'],r['category'],int(r['units']),float(r['price']),float(r['cost'])) for r in csv.DictReader(f)])
    conn.commit()
    return conn
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--region');p.add_argument('--category');p.add_argument('--db',default=':memory:');a=p.parse_args()
    with load(a.db) as c:
        sql="SELECT COUNT(*),COALESCE(SUM(units),0),COALESCE(SUM(units*price),0),COALESCE(SUM(units*(price-cost)),0) FROM sales WHERE (? IS NULL OR region=?) AND (? IS NULL OR category=?)"
        n,u,r,b=c.execute(sql,(a.region,a.region,a.category,a.category)).fetchone()
        print(f"Rows: {n} | Units: {u} | Revenue: {r:.2f} | Gross profit: {b:.2f} | Margin: {100*b/r if r else 0:.2f}%")
