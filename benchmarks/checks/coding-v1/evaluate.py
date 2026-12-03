"""Grade authored coding probes in a restricted namespace, not a full sandbox.

Standard OverflowError is available so correct exception handling is not
mistaken for a model bug. The pre-fix runner is preserved in the resume folder.
"""
import ast, builtins, json, re, sys, types
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from suite import evaluate_python, evaluate_sql

def extract(content):
    blocks=re.findall(r'```(?:python|py|sql|json|typescript|ts|javascript|js)?\s*\n(.*?)```',content,re.S|re.I)
    return blocks[0].strip() if blocks else content.strip()

ALLOWED={'collections','heapq','bisect','math','re','json','functools','itertools','typing','decimal','datetime','unicodedata','copy','time','operator','statistics','fractions'}
def namespace(source, modules=None):
    tree=ast.parse(source)
    for n in ast.walk(tree):
        if isinstance(n,ast.Import) and any(a.name not in ALLOWED for a in n.names): raise ValueError('disallowed import')
        if isinstance(n,ast.ImportFrom) and n.module not in ALLOWED|set(modules or {}): raise ValueError('disallowed from-import')
        if isinstance(n,ast.Attribute) and n.attr.startswith('__'): raise ValueError('introspection is not allowed in a pure coding task')
        if isinstance(n,ast.Name) and n.id in {'eval','exec','compile','open','globals','locals','vars','getattr','setattr','delattr','input','breakpoint','help'}: raise ValueError('disallowed built-in')
    names='abs all any ascii bin bool bytes bytearray callable chr classmethod dict divmod enumerate filter float format frozenset hash hex int isinstance issubclass iter len list map max min next object oct ord pow property range repr reversed round set slice sorted staticmethod str sum super tuple type zip Exception ValueError KeyError IndexError TypeError RuntimeError StopIteration AssertionError NotImplementedError ZeroDivisionError OverflowError'.split()
    safe={k:getattr(builtins,k) for k in names}; safe['__build_class__']=builtins.__build_class__
    def importer(name,g=None,l=None,fromlist=(),level=0):
        if name in (modules or {}): return modules[name]
        if name not in ALLOWED or level: raise ImportError(name)
        return __import__(name,g,l,fromlist,0)
    safe['__import__']=importer
    ns={'__builtins__':safe,'__name__':'candidate'}
    exec(compile(tree,'<candidate>','exec'),ns)
    return ns

def evaluate(task, content):
    source=extract(content)
    if task.startswith('sql_'): return evaluate_sql(task,source)
    if task=='multi_file':
        files=json.loads(source)
        if set(files)!= {'money.py','invoice.py'}: raise ValueError('expected exactly money.py and invoice.py')
        money=namespace(files['money.py']); mod=types.ModuleType('money'); mod.__dict__.update(money)
        invoice=namespace(files['invoice.py'],{'money':mod})
        return evaluate_python(task,{'to_cents':money['to_cents'],'invoice_total':invoice['invoice_total']})
    return evaluate_python(task,namespace(source))

if __name__=='__main__':
    try:
        response=json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))
        result=evaluate(sys.argv[1],response['choices'][0]['message'].get('content') or '')
    except Exception as e: result={'passed':0,'total':1,'checks':[{'label':'compile/load','passed':False,'error':type(e).__name__+': '+str(e)[:500]}]}
    print(json.dumps(result))
