# 관찰 기록

## 중복 수정

한 테이블에 지점명을 반복하면 한 행만 고쳤을 때 같은 지점이 서로 다른 이름으로 남습니다. 지점 정보를 별도 테이블에 두고 회원이 지점 번호를 참조하면 지점 한 행을 수정해 일관된 이름을 조회할 수 있습니다.

## 제약조건

SQLite 연결마다 `PRAGMA foreign_keys=ON`을 실행합니다. 기본 키 중복은 같은 식별자를, 외래 키는 존재하지 않는 지점을, NOT NULL은 빠진 필수값을, UNIQUE는 중복 지점명을 막습니다.

## 데이터베이스 선택

SQLite는 별도 서버 없이 파일 또는 메모리에서 SQL을 실행할 수 있어 실습에 사용했습니다. PRAGMA와 EXPLAIN QUERY PLAN은 SQLite의 연결 설정과 실행 계획 확인에 사용했습니다.

## 보너스 비교

질문 2의 대출 일수 조회에 일반 인덱스를 적용해 같은 결과와 실행 계획을 비교합니다. 샘플은 작아 속도 차이를 단정하기 어렵습니다. 질문 8은 JOIN과 서브쿼리로 각각 작성했고 결과를 비교했습니다. JOIN은 연결 조건이 보이고, 서브쿼리는 대상 도서의 조건을 읽기 쉽습니다.

## 실행 원문

`py -3 -X utf8 observe.py` 출력입니다. 전체 질의 출력은 [execution.md](execution.md)에 있습니다.

AI 도움으로 초안을 작성했습니다. 설계 이유와 업무 질문의 적절성은 직접 검토해 자신의 말로 정리하세요.

```text
foreign_keys: 1
중복: [(1, 'North'), (2, 'North')]
일부 변경: [(1, 'Central'), (2, 'North')]
분리 후: [(1, 'Central')]
PK: UNIQUE constraint failed: branches.id
FK: FOREIGN KEY constraint failed
NOT NULL: NOT NULL constraint failed: branches.name
UNIQUE: UNIQUE constraint failed: branches.name
인덱스 전: [(4, 0, 216, 'SCAN loans'), (18, 0, 0, 'USE TEMP B-TREE FOR ORDER BY')] [(5, 21), (9, 14), (6, 14), (2, 14)]
인덱스 후: [(4, 0, 192, 'SEARCH loans USING COVERING INDEX idx_loans_days (days>?)')] [(5, 21), (9, 14), (6, 14), (2, 14)]
JOIN: [(1, 'Book A'), (2, 'Book B'), (3, 'Book C'), (4, 'Book D'), (5, 'Book E'), (6, 'Book F'), (7, 'Book G'), (8, 'Book H')]
서브쿼리: [(1, 'Book A'), (2, 'Book B'), (3, 'Book C'), (4, 'Book D'), (5, 'Book E'), (6, 'Book F'), (7, 'Book G'), (8, 'Book H')]
질문 3 INNER 행 수: 11 / 질문 5 LEFT 행 수: 13
```

