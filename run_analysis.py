import csv, sqlite3, pathlib
root = pathlib.Path(__file__).parent
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE refunds(ticket_id INT, reason TEXT, amount INT, past_refunds_90d INT, resolution_hours REAL, approved INT, contacted_again INT)")
rows = list(csv.reader(open(root/"data/refunds.csv")))[1:]
db.executemany("INSERT INTO refunds VALUES (?,?,?,?,?,?,?)", rows)
for q in (root/"sql/analysis.sql").read_text().split(";"):
    if "SELECT" in q:
        cur = db.execute(q)
        print(q.strip().splitlines()[0])
        print([c[0] for c in cur.description])
        for r in cur: print(r)
