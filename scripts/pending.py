"""Update one verified project's simple .xlsx backlog. Requires openpyxl."""
from pathlib import Path
from tempfile import NamedTemporaryFile
import os, re, unicodedata
from openpyxl import Workbook, load_workbook
from openpyxl.utils import get_column_letter as col
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.filters import AutoFilter

TABS = ['中文论文','外文论文','中文图书','外文图书']
def headers(tab):
    return ['状态','题名','作者','年份','来源'] + (['ISBN','版次','图书简介'] if tab.endswith('图书') else ['DOI','摘要要点']) + ['内容出处','稳定链接','已查渠道','未获原因','研究价值','优先级','备注']

def norm(x):
    return re.sub(r'\s+', '', unicodedata.normalize('NFKC',str(x or '')).casefold())

def identifier(x):
    s = re.sub(r'^(https?://(dx\.)?doi.org/|doi:|isbn(-1[03])?:?)','',norm(x))
    if re.fullmatch(r'10\.\d{4,9}/.+',s):
        return s
    s = s.replace('-','')
    return s if re.fullmatch(r'\d{9}[\dx]|\d{13}',s) else ''

def put(c,v):
    if len(v)>32767:
        raise ValueError('单元格过长')
    c.value=v
    c.data_type='s'

def update(path, rows, create=False):
    p=Path(path)
    if p.suffix.lower()!='.xlsx' or p.with_name('~$'+p.name).exists():
        raise ValueError('需指定未锁定的 xlsx')
    if not rows:
        return
    if create:
        if p.exists() or list(p.parent.glob('*待获取文献清单*.xlsx')):
            raise FileExistsError('请核对项目并复用原表')
        w=Workbook()
        w.remove(w.active)
        for t in TABS:
            s=w.create_sheet(t)
            s.append(headers(t))
            s.freeze_panes='C2'
            for c in s[1]:
                c.font=Font(bold=True,color='FFFFFF')
                c.fill=PatternFill('solid',fgColor='24546A')
                s.column_dimensions[c.column_letter].width=44 if c.value in ['题名','摘要要点','图书简介','研究价值'] else 23
    else:
        stamp=p.stat()
        w=load_workbook(p)
    if w.sheetnames!=TABS or any([c.value for c in s[1]]!=headers(s.title) for s in w):
        raise ValueError('非标准表，请保留原表并人工核对')
    for item in rows:
        s=w[item['工作表']]
        h=headers(s.title)
        if set(item)-set(h)-{'工作表'}:
            raise ValueError('未知列')
        vals=[str(item[k]).strip() if item.get(k) is not None else '' for k in h]
        if not all(vals[1:4]) or vals[0] not in ('','待获取','已入库'):
            raise ValueError('检查题名、作者、年份及状态')
        key=identifier(vals[5])
        hits=[]
        for i,row in enumerate(s.iter_rows(min_row=2,values_only=True),2):
            old=identifier(row[5])
            same=all(norm(row[j])==norm(vals[j]) for j in (1,2,3))
            if key and key==old:
                if any(norm(row[j])!=norm(vals[j]) for j in (2,3)):
                    raise ValueError('标识符与著者或年份冲突')
            elif same:
                if key and old and key!=old:
                    if h[5]=='ISBN' and row[6] and vals[6] and norm(row[6])!=norm(vals[6]):
                        continue
                    raise ValueError('同名异号，请复核')
            else:
                continue
            if h[5]=='ISBN' and row[6] and vals[6] and norm(row[6])!=norm(vals[6]):
                raise ValueError('版次待核')
            hits.append(i)
        if len(hits)>1:
            raise ValueError('多条匹配，请复核')
        n=hits[0] if hits else s.max_row+1
        if not hits:
            vals[0]=vals[0] or '待获取'
        for j,v in enumerate(vals,1):
            c=s.cell(n,j)
            if not hits:
                c.alignment=Alignment(wrap_text=True,vertical='top')
            if not v or v==c.value:
                continue
            if c.value in (None,'','未查到','无可用摘要') or (j==1 and v=='已入库'):
                put(c,v)
            elif h[j-1]=='已查渠道' and c.data_type!='f' and v not in str(c.value).split('、'):
                put(c,str(c.value)+'、'+v)
            elif j!=1 and not (j==6 and key and identifier(c.value)==key):
                print(s.title,c.coordinate,'保留原值，请复核')
    for s in w:
        s.auto_filter=AutoFilter(ref=f'A1:{col(s.max_column)}{s.max_row}')
        s.auto_filter.add_filter_column(0,['待获取'])
        for i in range(2,s.max_row+1):
            s.row_dimensions[i].hidden=s.cell(i,1).value=='已入库'
    with NamedTemporaryFile(dir=p.parent,suffix='.xlsx',delete=False) as f:
        tmp=Path(f.name)
    try:
        w.save(tmp)
        check=load_workbook(tmp)
        if check.sheetnames!=TABS or any(list(check[s.title].values)!=list(s.values) for s in w):
            raise ValueError('回读校验失败')
        check.close()
        if create:
            if os.name=="nt":
                os.rename(tmp,p)
            else:
                os.link(tmp,p)
        else:
            if p.stat().st_mtime_ns!=stamp.st_mtime_ns or p.stat().st_size!=stamp.st_size:
                raise RuntimeError('原表已更改')
            os.replace(tmp,p)
    finally:
        tmp.unlink(missing_ok=True)
