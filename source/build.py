"""Rebuild consolidated curriculum from the three preserved source snapshots; no third-party dependencies."""
from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]
s,a,b=[json.loads((root/'source'/f'{n}.json').read_text()) for n in ('software','algorithms','systems')]
names=[
'Khởi tạo môi trường Java, Python, Git và PostgreSQL','Đối tượng Java, kiểu dữ liệu và ràng buộc SQL','Hợp đồng interface, hàm và truy vấn SELECT','Collections, CRUD và JOIN','Kiểm thử, Git, chuỗi và chất lượng dữ liệu','OOP, ứng dụng thư viện và báo cáo SQL','Interface, kết nối bảng và truy vấn nâng cao','Đệ quy, CTE và Window Functions','Big O, ERD, transaction và EXPLAIN','Tìm kiếm, JDBC, chuẩn hóa và lưu trữ vật lý','Linked List, DAO và thiết kế ERD','Stack, chỉ mục và nghiệm thu backend CLI',
'JavaFX, Queue và Views','Binding, Hash Table và mô hình DBML','Concurrency UI, Set/Map và schema','Cây, JavaFX–PostgreSQL và chuẩn hóa','JPA, BST, ACID và constraint nâng cao','Heap, bất đồng bộ và migration','Sắp xếp, đồng bộ dữ liệu và governance','Merge/Quick/Heap Sort, DB-API và ADR','Two Pointers, SQL functions và benchmark','Sliding Window, desktop CRUD và B-Tree','Prefix Sum, CTE và tối ưu index','Binary Search, pagination và nghiệm thu desktop',
'Spring DI, backtracking, WAL và phục hồi','REST API, Greedy, trigger và MVCC','Spring Data, Divide & Conquer và locking','Graph, OpenAPI, materialized view và VACUUM','BFS/DFS, Security và connection pool','Topological Sort, JWT và ORM','Dynamic Programming, audit và polyglot','DP 2D, Multi-user API và LSM-tree','LCS, Redis, B+ Tree và replication','LIS, rate limiting, Hash Index và sharding','Dijkstra, isolation, testing và CAP','Đồ thị đường đi, Redis Cache và backend production',
'TypeScript, Union-Find, WAL và message queue','React, MST, recovery và CDC','Trie, React state, streaming và query planner','React + Spring, Segment Tree và storage engine','Bit Manipulation, Redis và database-per-service','Microservices, KMP, MongoDB và hợp đồng API','Rabin–Karp, NoSQL, resilience và Saga','Bloom Filter, LSM, Gateway và Outbox','Kafka, Consistent Hashing, replication và CQRS','Randomized Algorithms, sharding và event-driven','External Sort, CAP, observability và SLO','Streaming, consistency, RLS và full-stack microservices',
'Docker, concurrency, distributed transaction và PRD','Docker Compose, parallel algorithms và C4','AWS, cache LRU/LFU, ERD và design freeze','CI/CD, Rate Limiter, scaling và vertical slice','Cloud hosting, inverted index, full-text và async tests','Spring AI, A*, GIS, RLS và chaos testing','RAG, pgvector, batch scheduling và load testing','Tool Calling, xác suất, OLTP/OLAP và capacity','Capstone: đặc tả, profiling và tài liệu kiến trúc','Capstone: tính năng, backup/migration và demo','Capstone: tối ưu, security, triển khai và audit','Capstone: release, rubric và portfolio']
assert len(names)==60
# Intentionally different from simply running three tracks in parallel: one artifact and one weekly goal.
outcomes=[
'Chạy được CLI Java/Python, kết nối PostgreSQL và lưu README môi trường.',
'Xây model và schema có kiểm tra đầu vào, dùng chung fixture dữ liệu.',
'Tách hợp đồng nghiệp vụ khỏi triển khai; kiểm tra lọc và NULL.',
'Hoàn thành CRUD có danh sách/collection và JOIN, xuất CSV nếu cần.',
'Tạo test hồi quy, log lỗi và báo cáo tổng hợp từ cùng bộ dữ liệu.',
'Dùng lại Library App đang có; rà soát cho mượn/trả, chính sách phí, thêm báo cáo nhóm.',
'Thay policy bằng interface, viết query kết nối không nhân dòng.',
'Tạo báo cáo CTE/window và test trường hợp đệ quy/bộ dữ liệu nhỏ.',
'Đo độ phức tạp, lập ERD và kiểm chứng EXPLAIN/transaction.',
'Kết nối JDBC, tìm theo mã, kiểm tra chuẩn hóa và minh họa page/TOAST.',
'Tách DAO/Service, so sánh Linked List, hoàn thiện conceptual ERD.',
'Đóng gói CLI backend, kiểm thử tích hợp và lưu dữ liệu qua khởi động lại.',
'Tạo desktop UI cho hàng đợi và truy vấn View.',
'Hiển thị TableView, tìm theo mã bằng Map, cập nhật ERD.',
'Chạy tác vụ DB ngoài UI thread, so sánh Set/Map và schema.',
'Hoàn thiện JavaFX + PostgreSQL, test cây và chứng minh 3NF/BCNF.',
'So sánh DAO JDBC/JPA, test constraint và transaction.',
'Dùng priority queue, kiểm thử bất đồng bộ và migration tiến/lùi.',
'Đồng bộ CSV/JSON, benchmark ba sort, ghi chính sách dữ liệu.',
'So sánh sort và truy cập DB Java/Python, đóng gói ADR.',
'Benchmark dữ liệu sinh tự động, có baseline và test truy vấn tao tác hai con trỏ.',
'Tích hợp báo cáo desktop và đo tác động index/window.',
'Đo query trên dữ liệu đủ lớn, kiểm chứng CTE và composite index.',
'Hoàn thiện desktop tracker và báo cáo pagination/restore.',
'Tạo service DI test được, mô hình hóa lịch bằng backtracking và sao lưu DB.',
'Xây API REST có test, chiến lược greedy và tái hiện lỗi isolation.',
'Đưa migration vào CI, đo query và tái hiện deadlock trên DB lab.',
'Tạo API có OpenAPI và healthcheck; mô hình hóa đồ thị, đo materialized view.',
'Thêm phân quyền, kiểm tra BFS/DFS và loại bỏ N+1.',
'Xác thực token trên môi trường lab, kiểm tra phụ thuộc và ORM.',
'Thêm audit/role, tính toán DP và thử JSONB trên dữ liệu giả.',
'Chốt multi-user API, test DP 2 chiều và mô phỏng storage log.',
'Thêm Redis cache, đo LCS và replication trong lab.',
'Thêm rate limit, mô hình sharding và benchmark LIS.',
'Chạy JUnit/Mockito/Testcontainers, đo Dijkstra và giải thích CAP.',
'Đóng gói backend với cache, đo đường đi và xử lý cache lỗi.',
'Viết UI TypeScript, mô phỏng event consumer và Union-Find.',
'Hiển thị React, test recovery/CDC và mô hình MST.',
'Làm UI tìm kiếm Trie, điều hướng, stream và thống kê query.',
'Hoàn thiện vertical slice React/Spring, mô phỏng index/storage.',
'Test frontend, so sánh bit operations và giới hạn dữ liệu dịch vụ.',
'Tách service, viết hợp đồng API/event và tìm kiếm KMP.',
'Test timeout/compensation, tìm chuỗi Rabin–Karp, ghi trace.',
'Tích hợp gateway, Outbox và Bloom Filter, kiểm tra idempotency.',
'Chạy Kafka producer/consumer, mô phỏng phân phối khóa.',
'Xử lý schema evolution, partition và retry có giới hạn.',
'Đo external sort/throughput và xác định SLO trên lab.',
'Đóng gói full-stack event-driven, test consistency và RLS.',
'Container hóa, ghi PRD và benchmark đa luồng trên lab.',
'Chạy Compose tái lập, thử HA và vẽ sơ đồ C4.',
'Mô phỏng AWS local nếu chưa có ngân sách; thiết kế cache và freeze ERD.',
'Tạo CI/CD và rate limiter, đưa vertical slice chạy tái lập.',
'Tạo search index, test E2E async và frontend static hosting.',
'Thêm AI có kiểm soát, kiểm thử pathfinding và chaos trong lab.',
'Tạo RAG với dữ liệu tự có, đo tải và ghi báo cáo batch.',
'Thử tool calling giả lập, lập capacity plan và phân loại OLTP/OLAP.',
'Chốt PRD/ADR/C4, baseline profiling và vertical slice capstone.',
'Hoàn thiện tính năng, backup/restore, demo và kiểm thử hồi quy.',
'Đo hiệu năng, security audit và triển khai có giới hạn chi phí.',
'Gắn release, video demo, rubric và retrospective.']
assert len(outcomes)==60
# The source projects are retained separately and linked by date ranges. These are integrated projects, not claimed source titles.
month_titles=[
'Library/Study CLI & PostgreSQL Lab','Library App: lending, reports & test suite','Persistent Library Backend','Desktop Tracker & ERD','Inventory/Study Sync Hub','Desktop Analytics & Performance','Spring REST Scheduling API','Secured Study Platform & Storage Lab','Production Backend & Routing Lab','React Search & Storage Engine Lab','Resilient Microservices Search','Event-driven Data Platform','Docker & Cloud Readiness','AI Search Mentor & Reliability','Production Capstone & Portfolio']
month_goals=[
['JDK/Python/Git, PostgreSQL lab chạy tái lập','Model CRUD CLI; tái sử dụng cùng dữ liệu mẫu và test','Schema có PK/FK/CHECK/UNIQUE; JOIN và seed kiểm chứng','README, demo CRUD và test dữ liệu sai; CSV khi phù hợp'],
['Dùng lại Library App Week 6: loan/return và policy','JUnit: trùng mã, trả hai lần, biên tính phí; pytest cho logic chung','Báo cáo SQL GROUP BY/CTE/Window từ dữ liệu mẫu','Lưu kết quả, commit, báo cáo và checklist lỗi; tránh viết lại app'],
['DAO/Service + JDBC, migration và fixture','Lưu/đọc qua restart; danh sách chờ, chuẩn hóa ERD','So sánh tìm kiếm, Stack/Linked List, EXPLAIN và test transaction','Integration tests + CLI demo; chứng minh dữ liệu tồn tại sau restart'],
['JavaFX Stage/TableView + data binding','Queue/Map/Set/cây trên chức năng tương ứng; không chặn UI thread','ERD, View/constraint và chứng minh chuẩn hóa','Demo desktop CRUD + test UI/service và DB schema'],
['JPA/JDBC và migration an toàn','Đồng bộ CSV/Excel/JSON, xử lý lỗi nhập','Bench sort Java/Python, constraint và governance','Đóng gói Sync Hub, ADR và regression tests'],
['Desktop CRUD + báo cáo analytics','SQL benchmark baseline/EXPLAIN và index','Two Pointers, Sliding Window, Prefix Sum, Binary Search kiểm chứng','Keyset pagination, backup/restore thử trên lab và demo'],
['Spring DI & REST API lịch học/phòng học','Backtracking/Greedy/Graph, validate xung đột lịch','Flyway, MVCC/locking và OpenAPI/healthcheck','API test, WAL/PITR runbook trong lab, demo hợp đồng'],
['Role/JWT/audit + API multi-user, dùng secret giả','BFS/DFS/topological sort/DP cho kế hoạch học','JPA/SQLAlchemy hoặc Python DB-API lab; JSONB + log storage mô phỏng','Test quyền/validation và báo cáo N+1/pooling'],
['Redis cache/rate limit; test cache lỗi','Đồ thị/routing + LCS/LIS, đo Java/Python','Replication/sharding/CAP lab có kiểm soát','JUnit/Mockito/Testcontainers, đo hiệu năng và release API'],
['React/TypeScript tích hợp API và UI search','Trie/Union-Find/MST/Segment Tree lab','Message broker/CDC/stream; mini storage engine mô phỏng','Demo full-stack + test frontend/backend và reconciliation'],
['Tách Catalog/Order hoặc Study/Search services','Search KMP/Rabin–Karp/Bloom Filter; MongoDB/Redis lab','Gateway/timeout/retry/tracing + Saga/Outbox','Test idempotent consumer và mô tả hợp đồng event'],
['Kafka producer/consumer, partition và schema evolution','Consistent hash/sharding, external sort và streaming mô phỏng','SLI/SLO, log/trace, RLS và audit','Demo phân tán, test lỗi, ADR nhất quán; không dùng dữ liệu thật'],
['Compose, CI build và môi trường tái lập','Concurrency/parallel, LRU/LFU và rate limit','PRD/C4/ERD; triển khai sandbox hoặc local, giới hạn chi phí','Vertical slice và runbook, đo tải ở môi trường sở hữu'],
['Spring AI/RAG + pgvector, dữ liệu tự có','Full-text/inverted index, batch, GIS/A* như lab riêng','Tool calling giả lập, chaos/load test local và capacity','Demo search/RAG, nguồn trích dẫn, kiểm thử lỗi và đánh giá chất lượng'],
['Đóng băng đặc tả; tích hợp các module đã làm','Backup/restore, test security và profiling','Release v1.0, tài liệu C4/ERD/OpenAPI, video demo','Rubric, retrospective, portfolio và kế hoạch tiếp theo']]
quarter_titles=['Backend CLI & Relational Database','Desktop Data Applications','Production API & Distributed Data','Full-stack Event-driven Systems','Reliable AI Data Platform']
quarter_goals=[
['Nghiệm thu 3 mini project Q1; không xây lại ứng dụng thư viện','CLI + PostgreSQL, test Java/Python và lưu dữ liệu qua restart','ERD/constraint, truy vấn báo cáo và bằng chứng EXPLAIN','README + demo, tự đánh giá kiến trúc và các lỗi'],
['Nghiệm thu 3 mini project Q2 và desktop tracker','JavaFX/UI thread, JPA/JDBC và schema nhiều bảng','Thuật toán trung cấp + benchmark/query plan và restore thử','ADR, integration tests, data governance và demo'],
['Nghiệm thu 3 mini project Q3 và Spring API','REST/OpenAPI + Security/RBAC, audit, kiểm thử container','Redis/cache/replication/isolation lab, thuật toán graph/DP','Báo cáo hiệu năng, failure handling, release backend'],
['Nghiệm thu 3 mini project Q4','React/Spring, microservices, Kafka và API/event contracts','Storage/search, consistency, Outbox/Saga, RLS','Trace, SLO, test lỗi, demo full-stack'],
['Nghiệm thu 3 mini project Q5, liên kết capstone','Docker/CI/CD, sandbox cloud, backup/restore và capacity','AI/RAG có nguồn, data pipeline, search và security tests','Release, video demo, portfolio và rubric tự đánh giá']]
booknames={x['id']:x['title'] for x in a['books']}
def ar(ex):
 return [{'title':booknames.get(r['book'],str(r['book']))+' • '+r['topic']} for r in ex['read']]
def unique(items):
 seen=set();out=[]
 for item in items:
  k=(item.get('title',''),item.get('url',''))
  if k not in seen: seen.add(k);out.append(item)
 return out
def task(id,title,body,read,refs,track,criteria,exact=None):
 return dict(id=id,title=title,body=body,read=unique(read),refs=refs,track=track,criteria=criteria,exact=exact or [])
def softtask(w,d,l):
 return task(f'W{w:02}-D{d}-A',l['title'],[l['exercise1'],l['exercise2']],[{'title':l['book']+' • '+l['section'],'url':l['bookUrl']}],['S:'+l['id']], 'Software', 'Hoàn thành hai yêu cầu của bài nguồn; giữ kết quả mã nguồn/test hoặc ghi chú.', ['S:'+l['id']])
def algotask(w,d,day,letter='B'):
 ex=day['exercises'];return task(f'W{w:02}-D{d}-{letter}',day['title']+' · '+day['topic'],[e['title'] for e in ex],sum([ar(e) for e in ex],[]),['A:'+e['id'] for e in ex], 'Java/Python/DSA' if day['number']<3 else 'DSA/DB', '\n'.join(e['deliverable'] for e in ex),['A:'+e['id'] for e in ex])
def systask(w,d,idx,detail,letter='B'):
 item=detail['days'][idx-1];key=f'B:W{w:02}-D{idx}'
 return task(f'W{w:02}-D{d}-{letter}',item['title'],[item['exercise']], [{'title':r[0],'url':r[1]} for r in detail['readings']], [key], 'System/DB',item['objective'],[key])
weeks=[];baseline={}; mappings={}
for w in range(1,61):
 sw=s['weeks'][w-1];aw=a['weeks'][w-1];bw=b['WEEKS_META'][w-1];bd=b['WEEKLY_DETAILS'][str(w)]
 lessons=[l for l in s['lessons'] if l['week']==w]
 days=[]
 for d in range(1,8):
  if d<=6:
   t1=softtask(w,d,lessons[d-1])
  else:
   t1=systask(w,d,7,bd,'A')
  if d in (1,2): t2=algotask(w,d,aw['days'][d-1])
  elif d==3: t2=systask(w,d,1 if w==1 else 2,bd)
  elif d==4: t2=algotask(w,d,aw['days'][2])
  elif d==5: t2=systask(w,d,5,bd)
  elif d==6:
   t2=task(f'W{w:02}-D6-B','Lab tích hợp · '+outcomes[w-1],[outcomes[w-1], 'Tận dụng artifact đã có từ các ngày trước: '+aw['scenario']+'. Chỉ tạo lab riêng nếu mục tiêu kỹ thuật không thể tích hợp; ghi link bằng chứng.'],[{'title':bw['ref']}]+[{'title':booknames[i]} for i in aw['books']], [f'A:w{w:02}d6e1',f'A:w{w:02}d6e2',f'B:W{w:02}-D6'],'Tích hợp','Một commit/README, kết quả chạy hoặc test, giải thích hạn chế. Bài này là tổng hợp mới, không tự động chuyển hoàn thành.')
  else: t2=algotask(w,d,aw['days'][6])
  for t in (t1,t2):
   if t['exact']: mappings[t['id']]=t['exact']
  if d<=6:
   l=lessons[d-1]
   if l.get('status') in ('Hoàn thành','Đang học','Tạm hoãn') or l.get('actualHours') or l.get('notes'):
    baseline[t1['id']]={'status':{'Hoàn thành':'done','Đang học':'doing','Tạm hoãn':'paused'}.get(l['status'],'todo'),'hours':l.get('actualHours') or 0,'note':l.get('notes',''),'source':'Dữ liệu có sẵn trong ZIP Software; chưa xác minh thực tế'}
  days.append(dict(day=d,globalDay=(w-1)*7+d,optional=d>=6,title=['Nền tảng & thuật toán Java','Thiết kế & Python','Thực hành hệ dữ liệu','SQL & kết nối','Kiểm thử & vận hành','Lab tích hợp (tự chọn)','Ôn tập / bù lịch (tự chọn)'][d-1],tasks=[t1,t2]))
 reviews=[]
 for i,r in enumerate(aw['reviews'],1):
  t=task(f'W{w:02}-R{i}',r['title'],[],ar(r),['A:'+r['id']],'Ôn tập',r['deliverable'],['A:'+r['id']]);reviews.append(t);mappings[t['id']]=t['exact']
 weeks.append(dict(week=w,month=(w-1)//4+1,quarter=(w-1)//12+1,title=names[w-1],goal=outcomes[w-1],days=days,reviews=reviews,sourceTopics=[sw['goal'],aw['algorithm']+' / '+aw['database'],bw['title']],scenario=aw['scenario'],supplement=aw['supplement']))
def nums(p):return list(map(int,re.findall(r'W(\d+)',p)))
projects=[]
for i in range(1,16):
 start,end=i*4-3,i*4
 srcb=[m for m in b['MONTHS'] if nums(m['weeks'])[0]<=end and nums(m['weeks'])[-1]>=start]
 projects.append(dict(id=f'M{i:02}',type='month',number=i,start=start,end=end,title=month_titles[i-1],milestones=[{'id':f'M{i:02}-P{j}','title':g} for j,g in enumerate(month_goals[i-1],1)],sourceProjects=[{'track':'Software','title':s['months'][i-1]['project'],'details':[s['months'][i-1]['goal'],s['months'][i-1]['review']]},{'track':'Algorithms','title':a['projects'][i-1]['title'],'details':[a['projects'][i-1]['acceptance']]+[x['title'] for x in a['projects'][i-1]['milestones']]}]+[{'track':'System/DB','title':m['mp']+' ('+m['weeks']+')','details':m['deliverables']+[m['dod']]} for m in srcb]))
for i in range(1,6):
 start,end=i*12-11,i*12
 srcb=[q for q in b['QUARTERS'] if nums(q['weeks'])[0]<=end and nums(q['weeks'])[-1]>=start]
 qa=next(p for p in a['projects'] if p['type']=='quarter' and p['number']==i)
 projects.append(dict(id=f'Q{i:02}',type='quarter',number=i,start=start,end=end,title=quarter_titles[i-1],milestones=[{'id':f'Q{i:02}-P{j}','title':g} for j,g in enumerate(quarter_goals[i-1],1)],sourceProjects=[{'track':'Software','title':s['quarters'][i-1]['project'],'details':[s['quarters'][i-1]['goal'],s['quarters'][i-1]['review']]},{'track':'Algorithms','title':qa['title'],'details':[qa['acceptance']]+[m['title'] for m in qa['milestones']]}]+[{'track':'System/DB','title':q['title']+' ('+q['weeks']+')','details':[x['label'] for x in q['assessments']]+[q['gate']]} for q in srcb]))
final=next(p for p in a['projects'] if p['type']=='final')
projects.append(dict(id='FINAL',type='final',number=1,start=1,end=60,title='Intelligent Learning & Data Management Platform',milestones=[{'id':f'FINAL-P{i}','title':x} for i,x in enumerate(['Tái sử dụng Library/Study API, chốt PRD, C4, ERD và OpenAPI','Hoàn thiện Java/Spring + Python data service + PostgreSQL (Redis/React khi cần); test chức năng','CI/CD, backup/restore, load/security test trong lab, RAG tùy scope','Release, tài liệu vận hành, video demo, rubric và báo cáo giới hạn'],1)],sourceProjects=[{'track':'Software','title':s['capstone']['goal'],'details':[s['capstone']['deliverable'],s['capstone']['review']]},{'track':'Algorithms','title':final['title'],'details':[final['acceptance']]+[m['title'] for m in final['milestones']]},{'track':'System/DB','title':b['MONTHS'][-1]['mp'],'details':b['MONTHS'][-1]['deliverables']+[b['MONTHS'][-1]['dod']]}]))
# Conservative catalogue deduplication, keep variant/edition and original metadata.
aliases={'core java, volume i — fundamentals':'core java, volume i','effective java (3rd edition)':'effective java','learning sql (3rd edition)':'learning sql'}
resources={}
for group,items in [('Software',s['books']),('Algorithms',a['books']),('System/DB',list(b['READING_CATALOG'].values()))]:
 for x in items:
  title=x['title'];key=aliases.get(title.lower(),title.lower())
  if key not in resources: resources[key]={'title':title,'author':x.get('author',''),'url':x.get('url',''),'sources':[],'variants':[]}
  r=resources[key];r['sources'].append(group);r['variants'].append(x)
  if not r['url']:r['url']=x.get('url','')
data=dict(version=1,weeks=weeks,projects=projects,baseline=baseline,mappings=mappings,resources=list(resources.values()),sources=dict(software=s,algorithms=a,systems=b))
# All raw data included for transparent mapping and backup migration.
(root/'assets'/'curriculum.js').write_text('window.ACADEMY = '+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
print('Built',len(weeks),'weeks,',sum(len(w['days']) for w in weeks),'days,',sum(len(d['tasks']) for w in weeks for d in w['days']),'daily tasks,',sum(len(w['reviews']) for w in weeks),'reviews,',len(projects),'projects,',len(baseline),'source status entries',len(resources),'resources')
