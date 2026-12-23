"""SQLite 실습과 보너스 비교 결과를 출력한다."""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).parent
db = sqlite3.connect(':memory:')
db.executescript((ROOT / 'schema.sql').read_text(encoding='utf-8'))
db.executescript((ROOT / 'sample_data.sql').read_text(encoding='utf-8'))
print('foreign_keys:', db.execute('PRAGMA foreign_keys').fetchone()[0])
db.executescript("CREATE TABLE flat(id INTEGER, branch TEXT); INSERT INTO flat VALUES(1,'North'),(2,'North');")
print('중복:', db.execute('SELECT * FROM flat').fetchall())
db.execute("UPDATE flat SET branch='Central' WHERE id=1")
print('일부 변경:', db.execute('SELECT * FROM flat').fetchall())
db.execute("UPDATE branches SET name='Central' WHERE id=1")
print('분리 후:', db.execute('SELECT m.id,b.name FROM members m JOIN branches b ON m.branch_id=b.id WHERE b.id=1').fetchall())
for label, sql in (
    ('PK', "INSERT INTO branches VALUES(1,'Other')"),
    ('FK', "INSERT INTO members VALUES(99,'Test',999)"),
    ('NOT NULL', 'INSERT INTO branches VALUES(99,NULL)'),
    ('UNIQUE', "INSERT INTO branches VALUES(99,'Central')"),
):
    try:
        db.execute(sql)
    except sqlite3.IntegrityError as error:
        print(label + ':', error)
    else:
        raise AssertionError(label)
query = 'SELECT id, days FROM loans WHERE days >= 14 ORDER BY days DESC, id DESC LIMIT 5'
print('인덱스 전:', db.execute('EXPLAIN QUERY PLAN ' + query).fetchall(), db.execute(query).fetchall())
db.execute('CREATE INDEX idx_loans_days ON loans(days)')
print('인덱스 후:', db.execute('EXPLAIN QUERY PLAN ' + query).fetchall(), db.execute(query).fetchall())
join = 'SELECT DISTINCT b.id,b.title FROM books b JOIN loans l ON b.id=l.book_id ORDER BY b.id'
sub = 'SELECT id,title FROM books WHERE id IN (SELECT book_id FROM loans) ORDER BY id'
print('JOIN:', db.execute(join).fetchall())
print('서브쿼리:', db.execute(sub).fetchall())
assert db.execute(join).fetchall() == db.execute(sub).fetchall()
inner = db.execute('SELECT m.name,l.id FROM members m INNER JOIN loans l ON m.id=l.member_id').fetchall()
outer = db.execute('SELECT m.name,l.id FROM members m LEFT JOIN loans l ON m.id=l.member_id').fetchall()
print('질문 3 INNER 행 수:', len(inner), '/ 질문 5 LEFT 행 수:', len(outer))
db.close()
