-- SQLite. Run after oracle.sql in a fresh database. Keep the original baseline frozen.
PRAGMA foreign_keys=ON;
BEGIN;
CREATE TABLE bibliography(id TEXT PRIMARY KEY,author TEXT,title TEXT,locator TEXT,url TEXT,scope TEXT);
INSERT INTO bibliography VALUES
('A','卜卜','談早期胛骨與龜腹甲卜辭佈局相類例','例1至3','https://www.fdgwz.org.cn/Web/Show/2924','行款、对贞'),
('B','曹锦炎','釋甲骨文“卬”','例4至18','https://www.fdgwz.org.cn/Web/Show/3095','占辞、验辞'),
('C','葛亮','古文字“丙”與古器物“房”','例1至3及其后说明','https://www.fdgwz.org.cn/Web/Show/4305','异体分工'),
('D','刘钊主编','新甲骨文编（增订本）','福建人民出版社，2014','https://books.google.com/books?id=S0RergEACAAJ','书目，尚未核原页'),
('E','黎楠、张文奇','《新甲骨文編》(增訂本)校訂二十一則','校订说明第2、3条','https://m.fx361.com/news/2018/1202/15534661.html','附录编号、重复、组类和出处校正'),
('F','Wang et al.','An open dataset for oracle bone character recognition and decipherment','Data Records, 2024','https://doi.org/10.1038/s41597-024-03807-x','数据方法'),
('G','Wang et al.','HUST-OBC','Figshare v3','https://doi.org/10.6084/m9.figshare.25040543.v3','图像源'),
('H','HUST-OBC 项目组','HUST-OBC README','Source','https://github.com/Pengjie-W/HUST-OBC/blob/main/README.md','来源编码');
INSERT INTO sources SELECT id,author,url FROM bibliography WHERE id='C';
INSERT INTO examples VALUES
('C1a','合13110＋13140＋13126','賓一','翌丁卯啟','例1第一辞节选','C'),
('C1b','合13110＋13140＋13126','賓一','翌寅啟','例1第二辞节选','C'),
('C2a','合14732','賓一','翌丁丑其雨','例2第一辞节选','C'),
('C2b','合14732','賓一','翌丁丑王步于壴','例2第二辞节选','C'),
('C2c','合14732','賓一','翌丁丑王勿步','例2第三辞节选','C'),
('C3','綴集166（合補13227）','賓一','翌丁亥不其雨','例3命辞节选，与B6a疑重','C');
WITH RECURSIVE pos(id,t,n) AS (
 SELECT id,excerpt,1 FROM examples WHERE source='C'
 UNION ALL SELECT id,t,n+1 FROM pos WHERE n<length(t))
INSERT INTO positions SELECT id,n,substr(t,n,1),0 FROM pos;
CREATE VIEW duplicate_check AS SELECT a.id AS first_id,b.id AS second_id,a.plate,b.plate AS other_plate,a.excerpt
FROM examples a JOIN examples b ON a.id<b.id AND a.excerpt=b.excerpt AND a.plate<>b.plate;
CREATE VIEW split_groups AS SELECT *,CASE WHEN id IN ('B6a','B6b','C3') THEN 'possible-join-166' ELSE plate END AS holdout_group FROM examples;
CREATE TABLE links(image_hash TEXT,example TEXT,seq INTEGER,book_page TEXT,source_number TEXT,side TEXT,reviewer TEXT,verdict TEXT CHECK(verdict IN ('暂拟','核实','排除')),PRIMARY KEY(image_hash,example,seq),FOREIGN KEY(example,seq) REFERENCES positions);
COMMIT;
-- No linkage to X/1850 asserted.
SELECT * FROM duplicate_check;
