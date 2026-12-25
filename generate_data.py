"""Creates SIMULATED refund tickets. Not real company data."""
import csv, random, pathlib
random.seed(42)
reasons = [("Late delivery",35),("Missing item",30),("Wrong item",15),("Poor quality",12),("Payment issue",8)]
rows = []
for i in range(1, 2001):
    reason = random.choices([r for r,_ in reasons], [w for _,w in reasons])[0]
    amount = max(40, int(random.lognormvariate(5.2, 0.55)))
    past = random.choices([0,1,2,3,5],[45,28,15,8,4])[0]
    hours = random.expovariate(1/(18 if reason != "Payment issue" else 40)) + 1
    approved = int(random.random() < (0.9 if past < 3 else 0.55))
    repeat = int(random.random() < (0.35 if hours > 24 else 0.10))
    rows.append([i, reason, amount, past, round(hours,1), approved, repeat])
with open(pathlib.Path(__file__).with_name("refunds.csv"),"w",newline="") as f:
    w = csv.writer(f)
    w.writerow("ticket_id reason amount past_refunds_90d resolution_hours approved contacted_again".split())
    w.writerows(rows)
