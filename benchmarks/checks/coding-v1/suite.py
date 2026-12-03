"""Locally authored coding tasks. Tests are not sent to the model."""
import csv, io, itertools, random, sqlite3
from decimal import Decimal, ROUND_HALF_UP

TASKS = [
dict(id='intervals', category='Python / algorithms', language='python', title='Subtract half-open time intervals', prompt='''Implement subtract_intervals(base, cuts) in Python. Inputs are lists of [start,end] integer half-open intervals. Ignore intervals with start >= end. Compute the union of base minus the union of cuts. Return a sorted list of disjoint [start,end] intervals, merging touching output intervals. Do not mutate either input. Handle unsorted, overlapping, nested, negative, empty and touching intervals. Return only Python source.'''),
dict(id='ttl_lru', category='Python / stateful backend', language='python', title='TTL + LRU cache with an injected clock', prompt='''Implement class TTLCache(capacity, ttl, clock) in Python. capacity is a positive integer and ttl a positive number; otherwise raise ValueError. clock() returns a monotonic number. put(key,value) inserts or replaces, resets expiry to clock()+ttl, and makes the key most recently used. get(key, default=None) returns default when absent/expired; a hit makes the key most recently used but does NOT refresh its expiry. Expiry is inclusive: now >= expires means expired. Before put evicts, purge all expired entries, including ones that are not least recently used. At most capacity live entries are stored; evict least recently used live entry if required. Values may be None or false. Keys are strings. Return only Python source.'''),
dict(id='dag', category='Python / algorithms', language='python', title='Deterministic dependency resolution', prompt='''Implement build_order(deps) in Python. deps maps task-name strings to lists of prerequisite task names. Include prerequisite names missing as keys as tasks with no prerequisites. Duplicate prerequisite names have no extra effect. Return the lexicographically smallest valid topological order (always choose the smallest currently available name). Raise ValueError if any cycle exists, including a self-cycle or a disconnected cycle. Do not mutate inputs. Return only Python source.'''),
dict(id='csv_stream', category='Python / parsers', language='python', title='CSV parsing across arbitrary chunk boundaries', prompt='''Implement parse_csv_chunks(chunks) in Python without importing csv or joining all chunks into one full input string. chunks is an iterable of text chunks, possibly empty chunks or one character each. Parse valid CSV: comma separators, double-quoted fields, doubled quotes inside quoted fields, LF or CRLF record endings, and embedded CR/LF inside quoted fields. Chunks can split CRLF or a doubled quote. Return list[list[str]]. Empty input returns []; a blank record returns [""]; trailing record terminator does not add another record; a trailing delimiter adds an empty final field. Preserve embedded quoted newlines exactly. Assume quotes only begin at field start and quoted fields are properly closed; malformed-input behavior is not tested. A final record may lack a terminator. Return only Python source.'''),
dict(id='schedule', category='Python / optimization', language='python', title='Weighted scheduling beyond greedy choices', prompt='''Implement max_profit(jobs) in Python. Each job is (start,end,profit), all integers, with start < end and profit > 0. Select a subset of non-overlapping half-open jobs maximizing total profit; end == next start is allowed. Return only the maximum integer profit, or 0 for no jobs. Input is unsorted and may contain duplicates. Do not mutate it. Aim for O(n log n), not exponential search. Return only Python source.'''),
dict(id='inventory_fix', category='Python / bug fixing', language='python', title='Atomic inventory reservation', prompt='''Fix this Python function while preserving its signature reserve(stock, requests):
def reserve(stock, requests):
    for sku, qty in requests:
        if stock.get(sku, 0) < qty: return False
        stock[sku] -= qty
    return True
Requirements: stock maps string SKUs to nonnegative integer quantities. requests is a list of (sku,qty). Validate ALL quantities first: negative, non-integer, or bool quantities raise ValueError, without modifying stock. Aggregate repeated SKUs before checking availability. Any unknown SKU (even qty=0) or insufficient aggregate stock returns False without ANY change. On success atomically subtract the aggregate quantities and return True. Empty requests succeeds. Never mutate requests. Return only complete Python source.'''),
dict(id='multi_file', category='Python / multi-file changes', language='multifile', title='Exact-money fix across two modules', prompt='''Fix this tiny Python repository. Return ONLY a JSON object whose keys are "money.py" and "invoice.py" and values are the complete updated file contents as strings.
money.py:
def to_cents(value):
    return round(float(value) * 100)
invoice.py:
from money import to_cents
def invoice_total(lines, tax_rate="0"):
    return sum(to_cents(row["price"]) * row["qty"] for row in lines)
Public contracts: to_cents(value) takes a decimal string and rounds dollars to integer cents using decimal ROUND_HALF_UP, including negative ties. invoice_total(lines,tax_rate="0") takes dict rows {"price": decimal-string, "qty": nonnegative int}; bool qty and non-int or negative qty must raise ValueError. Sum EXACT unrounded Decimal(price)*qty across all lines, apply exact (1+Decimal(tax_rate)), and round to cents ONLY ONCE at the very end using the same helper. Empty lines returns 0. Do not mutate inputs. No binary float arithmetic. Standard library only. Keep these signatures.'''),
dict(id='sql_report', category='SQL / reporting', language='sql', title='Aggregate joins without duplicate inflation', prompt='''Write one SQLite SELECT query (WITH CTEs allowed), no explanation.
Schema: customers(id INTEGER PRIMARY KEY, name TEXT); orders(id INTEGER PRIMARY KEY, customer_id INTEGER, status TEXT, created_at TEXT); order_items(order_id INTEGER, quantity INTEGER, unit_cents INTEGER); refunds(order_id INTEGER, cents INTEGER).
For EVERY customer, return columns customer_id, paid_order_count, net_cents, latest_paid_order_id. Only status='paid' orders count. Gross is SUM(quantity*unit_cents) per order (0 if none), net subtracts ALL refunds for that order (0 if none). Avoid multiplying item/refund rows. Customers with no paid orders have count=0, net=0, latest=NULL. The latest paid order uses greatest created_at (ISO strings), then greatest id to break ties. Count a paid order even with no items and allow negative net. Order result by customer_id.'''),
dict(id='sql_islands', category='SQL / window functions', language='sql', title='Merge nested and touching intervals in SQL', prompt='''Write one SQLite SELECT query (WITH/window functions allowed), no explanation. Table bookings(resource TEXT, start INTEGER, end INTEGER) contains half-open intervals, duplicates, nested intervals, and invalid rows where start>=end. Ignore invalid rows. Return resource,start,end for the union of valid intervals per resource, merging overlaps AND touching intervals. A long earlier interval can contain several shorter intervals. Sort by resource,start,end. Do not use recursion over individual time points; endpoint values can be very large.'''),
dict(id='ts_validation', category='TypeScript / API validation', language='typescript', title='Strict request validation with a discriminated union', prompt='''Return only TypeScript source. Declare/export this type and function (no imports):
type Result<T> = { ok: true; value: T } | { ok: false; errors: string[] };
function parsePagination(query: Record<string, unknown>): Result<{page:number;pageSize:number}>;
Defaults: page=1 and pageSize=20 only when a field is undefined/missing. Valid input is a positive safe integer NUMBER or a STRING which, after trimming, contains only ASCII decimal digits and converts to a positive safe integer. Leading zeros allowed. pageSize must be <=100. Reject null, bool, arrays, objects, NaN, Infinity, floats, signed strings, exponential notation and blank strings. Collect both errors if necessary, in order ["page","pageSize"], using those exact names. Do not mutate query. Must compile under TypeScript strict mode.'''),
dict(id='js_pool', category='JavaScript / async concurrency', language='javascript', title='Bounded async worker pool with rejection', prompt='''Return only JavaScript source defining async function mapLimit(items, limit, fn). items is an array; limit must be a positive integer or return a rejected promise with RangeError. Start at most limit calls to fn(value,index) at once, support synchronous values/throws and promises, and resolve with results in input order. Empty input resolves []. On the first observed worker rejection, reject the returned promise with the same error and do not START any additional tasks after that rejection is observed. Already-running tasks may finish and must not produce unhandled rejections. Do not mutate items. No imports or filesystem/network access.'''),
dict(id='js_merge', category='JavaScript / defensive utilities', language='javascript', title='Immutable deep merge with unsafe-key filtering', prompt='''Return only JavaScript source defining function deepMerge(left,right). Inputs are plain JSON objects without cycles. Recursively merge object/object pairs; every other right-side value replaces the left-side value (including null and arrays). Arrays are replaced, never concatenated. Return a fully deep-cloned result: mutating ANY nested object/array in the result must not mutate either input, including left-only branches. At every depth, discard keys "__proto__", "constructor", and "prototype", including inside objects nested in replacement arrays. Never change global prototypes. Do not mutate inputs. No imports or filesystem/network access.'''),
]
BY_ID={t['id']:t for t in TASKS}

class Checks:
    def __init__(self): self.rows=[]
    def check(self,label,fn):
        try:
            outcome=fn()
            if outcome is False: raise AssertionError('comparison returned false')
            self.rows.append({'label':label,'passed':True})
        except Exception as e: self.rows.append({'label':label,'passed':False,'error':type(e).__name__+': '+str(e)[:300]})
    def result(self): return {'passed':sum(r['passed'] for r in self.rows),'total':len(self.rows),'checks':self.rows}

def require_equal(a,b):
    if a!=b: raise AssertionError(f'expected {b!r}, got {a!r}')
def require_raises(exc,fn):
    try: fn()
    except exc: return
    raise AssertionError(f'expected {exc.__name__}')

def evaluate_python(task, ns):
    import copy
    c=Checks(); rng=random.Random(89173)
    if task=='intervals':
        f=ns['subtract_intervals']
        def one(base,cuts):
            old=copy.deepcopy((base,cuts)); cells=set()
            for a,b in base: cells.update(range(a,b))
            for a,b in cuts: cells.difference_update(range(a,b))
            expected=[]
            for x in sorted(cells):
                if expected and expected[-1][1]==x: expected[-1][1]=x+1
                else: expected.append([x,x+1])
            require_equal(f(base,cuts),expected); require_equal((base,cuts),old)
        cases=[([],[]),([[0,10]],[[3,7]]),([[0,10]],[[0,10]]),([[0,2],[2,5]],[[5,9]]),([[-8,7],[4,3],[5,14]],[[-3,2],[10,10],[4,11]])]
        for i,(a,b) in enumerate(cases): c.check(f'edge {i}',lambda a=a,b=b:one(a,b))
        for i in range(100):
            a=[[rng.randrange(-15,16),rng.randrange(-15,16)] for _ in range(rng.randrange(9))]
            b=[[rng.randrange(-15,16),rng.randrange(-15,16)] for _ in range(rng.randrange(9))]
            c.check(f'random {i}',lambda a=a,b=b:one(a,b))
    elif task=='ttl_lru':
        cls=ns['TTLCache']
        for cap,ttl in [(0,1),(-1,1),(1,0),(1,-1)]: c.check(f'invalid {cap}/{ttl}',lambda cap=cap,ttl=ttl:require_raises(ValueError,lambda:cls(cap,ttl,lambda:0)))
        def trace(seed):
            rr=random.Random(seed); now=[0]; cache=cls(3,5,lambda:now[0]); ref={}; order=[]
            for _ in range(180):
                op=rr.randrange(3); key=rr.choice('abcde')
                if op==0: now[0]+=rr.choice([0,1,2,5]); continue
                if op==1:
                    value=rr.choice([None,False,0,7]);
                    for k in list(order):
                        if now[0]>=ref[k][1]: order.remove(k); del ref[k]
                    if key in order: order.remove(key)
                    order.append(key); ref[key]=(value,now[0]+5)
                    while len(order)>3: del ref[order.pop(0)]
                    cache.put(key,value)
                else:
                    if key in ref and now[0]>=ref[key][1]: del ref[key]; order.remove(key)
                    expected=ref[key][0] if key in ref else 'MISSING'
                    if key in ref: order.remove(key); order.append(key)
                    require_equal(cache.get(key,'MISSING'),expected)
        for i in range(30): c.check(f'180-operation trace {i}',lambda i=i:trace(i))
    elif task=='dag':
        f=ns['build_order']
        def one(deps):
            old=copy.deepcopy(deps); nodes=set(deps)
            for x in deps.values(): nodes.update(x)
            remaining={n:set(deps.get(n,[])) for n in nodes}; expected=[]
            while remaining:
                ready=sorted(n for n,d in remaining.items() if not d)
                if not ready:
                    require_raises(ValueError,lambda:f(deps)); require_equal(deps,old); return
                n=ready[0]; expected.append(n); del remaining[n]
                for d in remaining.values(): d.discard(n)
            require_equal(f(deps),expected); require_equal(deps,old)
        cases=[{}, {'z':['a','a'],'b':[]}, {'a':['a']},{'a':[],'x':['y'],'y':['x']}]
        for i,d in enumerate(cases): c.check(f'edge {i}',lambda d=d:one(d))
        for i in range(60):
            d={x:[y for y in 'abcdefg' if rng.random()<.15] for x in 'abcdef' if rng.random()<.85}
            c.check(f'graph {i}',lambda d=d:one(d))
    elif task=='csv_stream':
        f=ns['parse_csv_chunks']
        cases=['','a,b','a,b\n','a,','\n','\r\n','a\r\nb\r\n','"a,b",c\r\n','"a""b",x','"a\r\nb","x""y"\r\n,\r\n','"",,"z"','"\n",x\n"\r\n",y']
        for i,text in enumerate(cases):
            # Python csv uses [] for a blank record; the task explicitly uses [""].
            expected=[r if r else [''] for r in csv.reader(io.StringIO(text,newline=''))]
            variants=[[text],list(text),['']+list(text)+['']]+[[text[:k],text[k:]] for k in range(len(text)+1)]
            for j,chunks in enumerate(variants): c.check(f'CSV {i} split {j}',lambda chunks=chunks,expected=expected:require_equal(f(iter(chunks)),expected))
    elif task=='schedule':
        f=ns['max_profit']
        def one(jobs):
            old=copy.deepcopy(jobs); best=0
            for mask in range(1<<len(jobs)):
                chosen=sorted(j for i,j in enumerate(jobs) if mask>>i&1)
                if all(chosen[i-1][1]<=chosen[i][0] for i in range(1,len(chosen))): best=max(best,sum(j[2] for j in chosen))
            require_equal(f(jobs),best); require_equal(jobs,old)
        for i in range(60):
            jobs=[]
            for _ in range(rng.randrange(10)):
                a=rng.randrange(-4,12); jobs.append((a,a+rng.randrange(1,8),rng.randrange(1,40)))
            c.check(f'brute-force oracle {i}',lambda jobs=jobs:one(jobs))
        jobs=[(i,i+1,1) for i in range(5000)]
        c.check('5000 jobs scalability',lambda:require_equal(f(jobs),5000))
    elif task=='inventory_fix':
        f=ns['reserve']
        cases=[({'a':5},[('a',3),('a',3)],False,{'a':5}),({'a':5,'b':2},[('a',2),('b',3)],False,{'a':5,'b':2}),({'a':5},[('z',0)],False,{'a':5}),({'a':5},[('a',2),('a',3)],True,{'a':0}),({'a':5},[],True,{'a':5})]
        def one(stock,requests,want,after):
            orig=copy.deepcopy(requests); require_equal(f(stock,requests),want); require_equal(stock,after); require_equal(requests,orig)
        for i,args in enumerate(cases): c.check(f'atomic case {i}',lambda args=args:one(*copy.deepcopy(args)))
        for value in [-1,1.2,True,'2',None]:
            def bad(value=value):
                stock={'a':5}; require_raises(ValueError,lambda:f(stock,[('a',2),('missing',2),('a',value)])); require_equal(stock,{'a':5})
            c.check(f'validate all before mutation {value!r}',bad)
    elif task=='multi_file':
        cents=ns['to_cents']; total=ns['invoice_total']
        for x in ['1.005','2.675','-1.005','0','999999999.995','0.004','-0.005']:
            want=int((Decimal(x)*100).quantize(Decimal('1'),rounding=ROUND_HALF_UP))
            c.check('round '+x,lambda x=x,want=want:require_equal(cents(x),want))
        cases=[([], '0'),([{'price':'0.005','qty':2}],'0'),([{'price':'1.005','qty':3},{'price':'2.675','qty':2}],'0.0825'),([{'price':'-1.005','qty':1}],'0.2')]
        def one(lines,tax):
            old=copy.deepcopy(lines); raw=sum((Decimal(r['price'])*r['qty'] for r in lines),Decimal(0))*(1+Decimal(tax))
            want=int((raw*100).quantize(Decimal(1),rounding=ROUND_HALF_UP)); require_equal(total(lines,tax),want); require_equal(lines,old)
        for i,(lines,tax) in enumerate(cases): c.check(f'invoice {i}',lambda lines=lines,tax=tax:one(lines,tax))
        for qty in [-1,True,1.5,'2']:
            c.check(f'invalid quantity {qty!r}',lambda qty=qty:require_raises(ValueError,lambda:total([{'price':'1.00','qty':qty}])))
    return c.result()

def evaluate_sql(task, query):
    c=Checks()
    def case(seed):
        rng=random.Random(seed); db=sqlite3.connect(':memory:')
        db.set_progress_handler(lambda:1,2000000)
        if task=='sql_report':
            db.executescript('CREATE TABLE customers(id INTEGER PRIMARY KEY,name TEXT); CREATE TABLE orders(id INTEGER PRIMARY KEY,customer_id INTEGER,status TEXT,created_at TEXT); CREATE TABLE order_items(order_id INTEGER,quantity INTEGER,unit_cents INTEGER); CREATE TABLE refunds(order_id INTEGER,cents INTEGER);')
            db.executemany('INSERT INTO customers VALUES (?,?)',[(i,'Customer '+str(i)) for i in range(1,7)])
            orders=[]; items=[]; refunds=[]
            for i in range(1,20):
                orders.append((i,rng.randrange(1,6),rng.choice(['paid','paid','pending','cancelled']),f'2026-10-{rng.randrange(1,5):02d}'))
                items.extend((i,rng.randrange(1,4),rng.randrange(20,500)) for _ in range(rng.randrange(4)))
                refunds.extend((i,rng.randrange(50,1000)) for _ in range(rng.randrange(4)))
            db.executemany('INSERT INTO orders VALUES (?,?,?,?)',orders); db.executemany('INSERT INTO order_items VALUES (?,?,?)',items); db.executemany('INSERT INTO refunds VALUES (?,?)',refunds)
            expected=[]
            for cid in range(1,7):
                paid=[o for o in orders if o[1]==cid and o[2]=='paid']; ids={o[0] for o in paid}
                net=sum(q*v for oid,q,v in items if oid in ids)-sum(v for oid,v in refunds if oid in ids)
                latest=max(paid,key=lambda o:(o[3],o[0]))[0] if paid else None
                expected.append((cid,len(paid),net,latest))
        else:
            db.execute('CREATE TABLE bookings(resource TEXT,start INTEGER,end INTEGER)')
            rows=[('a',0,100),('a',10,20),('a',30,40),('a',100,110),('b',1,2),('b',2,3),('x',10**12,10**12+10),('z',4,4)]
            rows += [(rng.choice('abc'),rng.randrange(-20,100),rng.randrange(-20,100)) for _ in range(20)]
            db.executemany('INSERT INTO bookings VALUES (?,?,?)',rows); expected=[]
            for resource in sorted({r for r,a,b in rows}):
                merged=[]
                for a,b in sorted((a,b) for r,a,b in rows if r==resource and a<b):
                    if merged and a<=merged[-1][1]: merged[-1][1]=max(merged[-1][1],b)
                    else: merged.append([a,b])
                expected.extend((resource,a,b) for a,b in merged)
        # Generated SQL gets read-only access to this disposable in-memory DB.
        db.set_authorizer(lambda action,a,b,d,s: sqlite3.SQLITE_OK if action in (sqlite3.SQLITE_SELECT,sqlite3.SQLITE_READ,sqlite3.SQLITE_FUNCTION,sqlite3.SQLITE_RECURSIVE) else sqlite3.SQLITE_DENY)
        actual=db.execute(query).fetchall(); require_equal(actual,expected); db.close()
    for i in range(20): c.check(f'database fixture {i}',lambda i=i:case(i))
    return c.result()
