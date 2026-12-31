"""Freeze independent constants for the embedded Windows runtime (no SciPy there)."""
import json, runpy
from pathlib import Path

def export():
    suite=runpy.run_path('tests/routes.py')
    st=suite['st']
    x=[1,2,3,4,5]
    # Coordinate triples are zero-based in the first result body.
    specific={
        'D05':[(0,6,False),(4,6,True)],'D09':[(0,6,False),(4,6,True)],
        'D10':[(0,0,st.anderson(x,method='interpolate').statistic)],
        'D13':[(0,11,st.t.interval(.95,4,loc=3,scale=st.sem(x))[1])],
        'D15':[(0,1,3),(0,2,4),(0,3,5)],
        'E17':[(0,i,st.lognorm.ppf(prob,suite['shape'],scale=suite['scale']))
               for i,prob in enumerate((.00135,.5,.99865),3)],
        'G03':[(0,3,st.ttest_ind(x,[3,5,7,9,11],equal_var=False).pvalue)],
        'G04':[(0,0,4),(0,1,st.ttest_rel([3,5,7,9,11],x).statistic),(0,2,4),(0,3,st.ttest_rel([3,5,7,9,11],x).pvalue)],
        'G08':[(0,1,st.fisher_exact([[1,9],[11,3]]).pvalue)],
        'G11':[(3,2,18)],'G15':[(0,0,34)],'H07':[(0,1,None)]}
    out={}
    for key,(q,ref) in suite['cases'].items():
        cells=specific.get(key,[]) if callable(ref) or key=='G04' else [(i,j,v) for i,row in enumerate(ref) for j,v in enumerate(row)]
        assert cells or key in ('D04','A14','F02','G16'), key
        out[key]=dict(rows=q['a']['rows'],other=(q.get('b') or {}).get('rows',[]),params=q['params'],cells=cells)
    return json.dumps(out,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n'

if __name__=='__main__':
    Path('tests/oracles.json').write_text(export(),encoding='utf8')
