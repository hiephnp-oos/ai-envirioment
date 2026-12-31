"""Keep baseline evidence, runnable scope and review requirements separate."""
import csv
from excel_cases import review_required
from excel_runner import ROOT, COMPLETE, catalog, inventory, table, read, qa_targets
from excel_contracts import blocks

if __name__=='__main__':
    rows=inventory(False)
    qa=ROOT/'tests/qa'
    target=ROOT/'docs/validation'
    old=read(qa/'WindowsBaseline.json')['cases']
    recent=read(qa/'Windows90.json')['cases']
    partial=read(qa/'Windows7c.json')['cases']
    full=read(qa/'WindowsA4.json')['cases']
    selected=set(qa_targets(rows))
    with (qa/'BlockedContracts.csv').open(encoding='utf-8-sig') as f:
        contracts={r['case']:r['additional_contract'] for r in csv.DictReader(f)}
    contracts.update({
        'A11-functional':'Select A2:A6 with rows 3 and 5 hidden. Verify exactly A2, A4 and A6 in order, original values and visibility unchanged and no new sheets.',
        'C01-functional':'Insert a shifted reference in B3, a total below the data and a dynamic spill. Only B3 may be flagged. Record spill range and total formula.',
        'C09-functional':'Freeze a currency column with two decimal places. Compare values and NumberFormat cell by cell. Select part of a legacy array and then stale manual-calculation data. Both unsafe conversions must stop.',
        'C10-functional':'Make A2 absolute in =A2&"A1". Inspect the exact formula. Then supply a structured reference and confirm unsupported tokens are skipped or explicitly rejected without changing prior copies.',
        'C11-functional':'In an isolated workbook trace a two-cell cycle, INDIRECT and an unavailable external file. Expect bounded traversal, an explicit cycle and unknown edges. Do not open external files.',
        'C12-functional':'Place a numeric literal and formula error in one cell. Verify two distinct findings, one affected address and a working jump link.'
    })
    assert len(contracts)==87
    assert set(contracts)>={k for k,v in recent.items() if v=='BLOCKED'}
    assert set(contracts)>={k for k,v in old.items() if v=='BLOCKED'}
    table(target/'RunnerCoverage.csv',['id','route','functional_contract','boundary_probes','expectation','excel'],[
        dict(id=k,route=v['Route'],functional_contract='Automatic' if k in COMPLETE else 'Additional verification required',
             boundary_probes=len(list(blocks(k))),expectation=rows[k+'-functional']['expected'],excel='NOT RUN')
        for k,v in catalog().items()])
    table(target/'DeltaRetest.csv',['case','route','prior_106ff5742f75','prior_90b15aad5794','partial_7c4b36e7003b','prior_a426d5609082','targeted','acceptance','additional_contract','review','excel','evidence'],[
        dict(case=k,route=v['route'],prior_106ff5742f75=old[k],prior_90b15aad5794=recent[k],partial_7c4b36e7003b=partial[k],prior_a426d5609082=full[k],targeted=k in selected,acceptance=v['expected'],
             additional_contract=contracts.get(k,''),review='Manual or additional implementation' if
             review_required(k)
             else 'Review runner evidence',excel='NOT RUN',evidence='') for k,v in rows.items()])

    table(target/'Acceptance90.csv',['case','route','previous','execution','steps','criteria','required_evidence','current'],[
        dict(case=k,route=v['route'],previous=recent[k],execution='Assisted' if review_required(k) else 'Automated',
             steps=contracts[k],criteria=v['expected'],
             required_evidence='XLAM SHA-256, test log, before and after workbook or UI capture, exact observed values and reviewer decision',
             current='NOT RUN') for k,v in rows.items() if recent[k]=='BLOCKED'])
