"""Preflight the declarations used by EngTools. This does not replace the VBA compiler."""
import re
from pathlib import Path

# Avoid even context-sensitive keywords as names. MS-VBAL 3.3.5.2.
RESERVED = frozenset("""
call case close const declare defbool defbyte defcur defdate defdbl defint deflng
deflnglng deflngptr defobj defsng defstr defvar dim do else elseif end endif enum erase
event exit for friend function get global gosub goto if implements input let lock loop
lset next on open option print private public put raiseevent redim resume return rset
seek select set static stop sub type unlock wend while with write rem any as byref byval
each in new shared until withevents optional paramarray preserve spc tab then to
addressof and eqv imp is like mod not or typeof xor abs cbool cbyte ccur cdate cdbl cdec
cint clng clnglng clngptr csng cstr cvar cverr date debug doevents fix int len lenb me
pset scale sgn string array circle inputb lbound ubound boolean byte currency double
integer long longlong longptr single variant true false nothing empty null attribute
lineinput vb_base vb_control vb_creatable vb_customizable vb_description vb_exposed
vb_ext_key vb_globalnamespace vb_helpid vb_invoke_func vb_invoke_property
vb_invoke_propertyput vb_invoke_propertyputref vb_memberflags vb_name vb_predeclaredid
vb_procdata vb_templatederived vb_usermemid vb_vardescription vb_varhelpid
vb_varmemberflags vb_varprocdata vb_varusermemid cdecl decimal defdec
""".split())


def ambiguous_require(line):
    """Check implicit Require statements after strings and comments are stripped."""
    for match in re.finditer(r'(?:^|:|\bThen\b|\bElse\b)\s*Require\s*\(', line, re.I):
        # Only a comparison after the outer group is ambiguous in this call form.
        depth = 1
        for i in range(match.end(), len(line)):
            depth += (line[i] == '(') - (line[i] == ')')
            if depth == 0:
                if re.match(r'\s*(?:[=<>]|Is\b|Like\b)[^:]*,', line[i+1:], re.I):
                    return True
                break
    return False


def check_declarations(paths):
    public = {}
    for path in paths:
        code = path.read_text('ascii')
        between_procedures = False
        object_result = None
        for line_no, line in enumerate(code.splitlines(), 1):
            line = re.sub(r'"(?:[^"]|"")*"', '""', line).split("'", 1)[0].strip()
            where = f'{path.name}:{line_no}'
            if ambiguous_require(line):
                raise ValueError(f'{where} ambiguous Require invocation. Use Call Require(condition, message).')
            if re.match(r'End\s+(Sub|Function|Property)\b', line, re.I):
                object_result = None
                between_procedures = True
                continue
            if re.match(r'(?:(?:Public|Private|Friend|Static)\s+)*(?:Sub|Function|Property)\b', line, re.I):
                between_procedures = False
                # Name(index) inside a collection-returning function can call
                # the function again. Read the collection through a local variable.
                result = re.fullmatch(
                    r'(?:Public |Private |Static )*Function\s+(\w+)\s*\(.*\)\s+As\s+(?:Collection|Dictionary)',
                    line, re.I)
                object_result = result[1] if result else None
            elif object_result and re.search(rf'(?<![.\w]){object_result}\s*\(\s*\d+\s*\)', line, re.I):
                raise ValueError(f'{where} ambiguous result indexing: {object_result}. Use a local collection.')
            if not re.match(r'(Public|Private|Dim|Static|Const|ReDim|Declare|Global|Option)\b', line, re.I):
                continue
            if between_procedures:
                raise ValueError(f'{where} module declaration after procedure: {line[:80]}')
            proc = re.match(r'(Public|Private)\s+(Sub|Function)\s+(\w+)', line, re.I)
            names = re.findall(r'\b(\w+)(?:\([^()]*\))?\s+As\b', line, re.I)
            if proc:
                name = proc[3].lower()
                names.append(name)
                if proc[1].lower() == 'public' and path.suffix == '.bas':
                    if name in public:
                        raise ValueError(f'{where} duplicate public {name} from {public[name]}')
                    public[name] = where
            for name in names:
                if name.lower() in RESERVED:
                    raise ValueError(f'{where} reserved VBA identifier: {name}')
    return public


def check_modules(root):
    src = Path(root) / 'src'
    paths = sorted((src / 'vba').glob('*.bas')) + sorted((src / 'forms').glob('*.vba'))
    public = check_declarations(paths)
    required = {'loaded','click','buttonlabel','enabled','enginesmoke','formsmoke',
                'analysissmoke','inspectionsmoke','etgrid'}
    missing = required - public.keys()
    if missing:
        raise ValueError(f'Missing public VBA entry points: {sorted(missing)}')
    return len(paths), len(public)
