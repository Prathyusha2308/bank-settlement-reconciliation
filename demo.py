import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
create table ledger (id text primary key, cents integer not null);
create table settlement (id text primary key, cents integer not null);
insert into ledger values ('A',1000),('B',750),('C',500);
insert into settlement values ('A',1000),('B',700),('D',900);
""")
rows = db.execute("""
select coalesce(l.id,s.id), l.cents, s.cents,
       case when l.id is null then 'settlement_only'
            when s.id is null then 'ledger_only'
            when l.cents != s.cents then 'amount_mismatch'
            else 'matched' end
from ledger l full outer join settlement s on l.id=s.id
order by 1
""").fetchall()
assert rows == [('A',1000,1000,'matched'),('B',750,700,'amount_mismatch'),
                ('C',500,None,'ledger_only'),('D',None,900,'settlement_only')]
for row in rows:
    print(row)
