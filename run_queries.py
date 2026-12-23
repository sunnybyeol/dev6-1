"""준비한 데이터에서 질의를 순서대로 실행하고 결과를 출력한다."""
import sqlite3
from pathlib import Path

root = Path(__file__).parent
db = sqlite3.connect(':memory:')
db.executescript((root / 'schema.sql').read_text(encoding='utf-8'))
db.executescript((root / 'sample_data.sql').read_text(encoding='utf-8'))
statement = ''
number = 0
for line in (root / 'queries.sql').read_text(encoding='utf-8').splitlines():
    if line.lstrip().startswith('--'):
        continue
    statement += line + '\n'
    if sqlite3.complete_statement(statement):
        number += 1
        cursor = db.execute(statement)
        print(f'질의 {number}:', cursor.fetchall() if cursor.description else f'{cursor.rowcount}행 변경')
        statement = ''
db.close()
