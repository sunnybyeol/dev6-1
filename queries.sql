-- 대상은 도서관 운영자입니다. 지점별 장서와 대출 상황을 파악합니다.
-- 질문 1 제목순으로 조회한 일부 장서는 무엇인가?
SELECT id, title FROM books WHERE id > 2 ORDER BY title LIMIT 4;
-- 결과: [(3, 'Book C'), (4, 'Book D'), (5, 'Book E'), (6, 'Book F')]
-- 질문 2 14일 이상 대출은 무엇인가?
SELECT id, days FROM loans WHERE days >= 14 ORDER BY days DESC, id DESC LIMIT 5;
-- 결과: [(5, 21), (9, 14), (6, 14), (2, 14)]
-- 질문 3 대출한 회원과 대출 번호는? INNER JOIN
SELECT m.name, l.id FROM members m INNER JOIN loans l ON m.id=l.member_id ORDER BY m.id,l.id;
-- 결과: [('Member A', 1), ('Member A', 9), ('Member A', 11), ('Member B', 2), ('Member B', 10), ('Member C', 3), ('Member D', 4), ('Member E', 5), ('Member F', 6), ('Member G', 7), ('Member H', 8)]
-- 질문 4 대출한 회원과 도서는? INNER JOIN
SELECT m.name, b.title FROM loans l INNER JOIN members m ON m.id=l.member_id
 INNER JOIN books b ON b.id=l.book_id ORDER BY l.id;
-- 결과: [('Member A', 'Book A'), ('Member B', 'Book B'), ('Member C', 'Book C'), ('Member D', 'Book D'), ('Member E', 'Book E'), ('Member F', 'Book F'), ('Member G', 'Book G'), ('Member H', 'Book H'), ('Member A', 'Book B'), ('Member B', 'Book C'), ('Member A', 'Book A')]
-- 질문 5 대출하지 않은 회원을 포함한 대출 내역은? LEFT JOIN
SELECT m.name, l.id FROM members m LEFT JOIN loans l ON m.id=l.member_id ORDER BY m.id,l.id;
-- 결과: [('Member A', 1), ('Member A', 9), ('Member A', 11), ('Member B', 2), ('Member B', 10), ('Member C', 3), ('Member D', 4), ('Member E', 5), ('Member F', 6), ('Member G', 7), ('Member H', 8), ('Member I', None), ('Member J', None)]
-- 질문 6 회원별 대출 횟수는? 집계
SELECT member_id, COUNT(*) FROM loans GROUP BY member_id ORDER BY member_id;
-- 결과: [(1, 3), (2, 2), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (8, 1)]
-- 질문 7 도서별 평균 대출 일수는? 집계
SELECT book_id, AVG(days) FROM loans GROUP BY book_id ORDER BY book_id;
-- 결과: [(1, 8.5), (2, 14.0), (3, 8.5), (4, 7.0), (5, 21.0), (6, 14.0), (7, 7.0), (8, 10.0)]
-- 질문 8 대출 기록이 있는 도서는? 서브쿼리
SELECT id, title FROM books WHERE id IN (SELECT book_id FROM loans) ORDER BY id;
-- 결과: [(1, 'Book A'), (2, 'Book B'), (3, 'Book C'), (4, 'Book D'), (5, 'Book E'), (6, 'Book F'), (7, 'Book G'), (8, 'Book H')]
-- 변경 9 실습 대출 기간 조정
UPDATE loans SET days=8 WHERE id=1;
-- 결과: 1 rows
-- 변경 10 실습 대출 한 건 삭제
DELETE FROM loans WHERE id=11;
-- 결과: 1 rows
