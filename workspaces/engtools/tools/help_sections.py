"""Localized data contracts shared by the form, printed guides and example loader."""

HEADINGS=[
    ['Purpose','Mục đích','用途'],
    ['Input','Dữ liệu đầu vào','输入'],
    ['How to use','Cách dùng','使用方法'],
    ['Expected output','Kết quả dự kiến','预期输出'],
    ['Example','Ví dụ','示例']]
# Real input shapes only. Never generate a fake file, preset, rule or external link.
def extra_examples():
    output={}
    def add(keys,rows,other=None):
        for key in keys.split():output[key]=dict(rows=rows,other=other or [])
    two=[['ID','Value'],['A',10],['B',15],['C',7]]
    add('A01 A11 A16',two)
    add('A10',[['Lot','Item'],['A','X'],[None,'Y'],['B','Z']])
    add('B03 B07 B10 B11 B13 I09 I10 I14',[['ID','Day','Night'],['A',2,5],['B',3,6]])
    add('B04 B12',two,[['ID','Value'],['B',17],['A',10],['D',6]])
    add('B06',two,[['ID','Lot'],['A','L1'],['C','L2']])
    add('C01 C02 C03 C04 C05 C07 C08 C09 C10 C11 C12',[['X','Y'],[1,None],[2,None],[3,None],[4,None]])
    add('E04',[['Sequence','Measurement','Batch']]+[[i+1,9+i%4,i//5+1] for i in range(100)])
    add('E05',[['Sequence','Defectives','Size']]+[[i+1,i%4,10+i%2] for i in range(25)])
    add('E06',[['Sequence','Defects','Size']]+[[i+1,1+i%6,2+i%3] for i in range(25)])
    add('E10',[['Sequence','Measurement','Stage']]+[[i+1,10+i%3,'A' if i<25 else 'B'] for i in range(50)])
    add('E16',[['Sequence','Measurement','USL']]+[[i+1,10+i%3,15] for i in range(50)])
    add('E19',[['Sequence','Measurement','LSL','USL','Lot']]+[[i+1,10+i%3,5,15,'A' if i<25 else 'B'] for i in range(50)])
    add('G01',[['Before','After'],[1,3],[4,5],[3,7],[6,5]])
    add('H04',[['6M','Cause','Status','Evidence or reason'],['Machine','Wear','Suspected','Check spindle']])
    return output

def tri(s):return s.split('|')

OUTPUT={}
def result(keys,text):
    for key in keys.split():OUTPUT[key]=tri(text)

result('selectCells','Matching cells stay selected.|Các ô thỏa điều kiện được chọn.|选中符合条件的单元格。')
result('audit','Cell addresses and findings beside the copy.|Địa chỉ ô và nội dung cần kiểm tra bên cạnh bản sao.|副本旁列出单元格地址及检查结果。')
result('C10','Updated references on the copy only.|Tham chiếu mới chỉ có trên bản sao.|仅更新副本中的引用。')
result('C11','Dependent and precedent addresses.|Danh sách ô phụ thuộc và ô nguồn.|从属与引用单元格地址。')
result('copyData','A numbered copy with the selected values.|Bản sao đánh số chứa các giá trị đã chọn.|含所选值的编号副本。')
result('spc update','Control limits, plotted points and signals.|Giới hạn kiểm soát, các điểm đo và tín hiệu bất thường.|控制限、数据点和异常信号。')
result('capability','Histogram, capability estimates and stability warnings.|Biểu đồ phân bố, chỉ số năng lực và cảnh báo về độ ổn định.|直方图、能力指数和稳定性警告。')
result('gage','Variance components, GRR and ndc.|Thành phần phương sai, GRR và ndc.|方差分量、GRR 和 ndc。')
result('design','One row per part, operator and trial.|Mỗi dòng ứng với một chi tiết, người đo và lần đo.|每行对应一个零件、测量员及测量次数。')
result('pareto','Counts in descending order and cumulative share.|Số lượng giảm dần và tỷ lệ tích lũy.|频数降序及累计占比。')
result('fish','A cause diagram grouped by 6M.|Sơ đồ nguyên nhân theo nhóm 6M.|按 6M 分组的鱼骨图。')
result('dashboard refresh','Linked metrics and charts on a working copy.|Chỉ số và biểu đồ liên kết trên bản làm việc.|副本中的关联指标和图表。')
result('combine combineOpen','Appended rows with source identifiers.|Các dòng đã gộp kèm thông tin nguồn.|合并行及来源标识。')
result('merge','Primary rows and matched fields.|Các dòng bảng chính và dữ liệu ghép theo khóa.|主表行与匹配字段。')
result('compare','Changed, added and missing records.|Các dòng thay đổi, thêm mới và thiếu.|变更、新增和缺失的记录。')
result('split stack','Reshaped tables on the working sheet.|Các bảng đã sắp xếp lại trên trang làm việc.|工作副本中的重组表。')
result('pdf csv standalone convertCsv','A separate export in the chosen folder.|Tệp xuất trong thư mục đã chọn.|在指定文件夹生成导出文件。')
result('history navigate finder','A filtered list or the selected destination.|Danh sách đã lọc hoặc trang đã chọn.|筛选列表或选定目标。')
result('preview','An overview of the selection. No edits.|Thông tin vùng chọn. Dữ liệu giữ nguyên.|显示选区信息，数据保持不变。')
result('save preset workflow transfer shortcut aliases','A saved configuration or its run result.|Cấu hình đã lưu hoặc kết quả chạy.|已保存的配置或运行结果。')
result('help','Recent diagnostic entries.|Các mục nhật ký gần nhất.|最近的诊断记录。')
result('undoOutput','Removal only after the safety checks and confirmation.|Bản sao chỉ bị xóa sau khi kiểm tra và xác nhận.|检查并确认后才移除副本。')
result('G01','Paired or independent test statistics.|Thống kê kiểm định ghép cặp hoặc độc lập.|配对或独立样本检验统计量。')
result('D04','Counts by interval. Their sum equals the sample size.|Tần số từng khoảng. Tổng tần số bằng số mẫu.|各区间频数之和等于样本量。')
result('E16','One-sided capability estimates for the specified limit.|Chỉ số năng lực một phía theo giới hạn đã nhập.|指定单侧规格限的能力估计。')

def sections(key,route,titles,guide,case,example,sample):
    if case:
        cols=' · '.join(map(str,case['rows'][0]))
        if case['other']:cols+=' / '+' · '.join(map(str,case['other'][0]))
        inputs=[a+'  '+cols for a in ['Columns','Cột','列']]
    elif sample:
        cols={'xr':'X1 … X5','imr':'Sequence, Measurement','capability':'Measurement, LSL / USL',
              'gage':'Part, Operator, Trial, Measurement','pareto':'Category, Count'}[sample]
        inputs=[cols]*3
    elif key in ('B01','B15','I03','I04'):
        inputs=tri('A folder of compatible files.|Thư mục chứa tệp có cùng cấu trúc.|包含兼容文件的文件夹。')
    elif key in ('I11','I13','I19','B08','E09'):
        inputs=tri('An existing EngTools output.|Trang kết quả EngTools đã tạo.|现有 EngTools 结果表。')
    else:inputs=tri('An open workbook and the current selection.|Sổ Excel đang mở và vùng đang chọn.|当前工作簿与选区。')
    out=OUTPUT.get(key,OUTPUT.get(route))
    if not out:
        if key[0] in 'AB':out=tri('Transformed rows beside the source copy.|Các dòng đã xử lý bên cạnh bản sao dữ liệu.|副本旁的处理结果。')
        elif key[0]=='G':out=tri('Calculated estimates and test details.|Ước lượng và thông tin kiểm định.|计算结果和检验详情。')
        else:out=tri('A result table beside the input copy.|Bảng kết quả bên cạnh bản sao dữ liệu.|输入副本旁的结果表。')
    if case and case.get('result'):
        result_text=' · '.join(str(v) if v is not None else '—' for v in case['result'])
        out=[a+'  '+result_text for a in ['First result fields','Các giá trị đầu tiên','首行结果']]
    if not example:
        if sample:example.extend([inputs[0],'Seed 121'])
        else:example.append('EngTools → Explorer → '+titles[0])
    purpose=[t+' — '+v for t,v in zip(titles,OUTPUT.get(key,OUTPUT.get(route,out)))]
    if case and case.get('result'):
        purpose=tri('Use {0} to check the selected data.|Dùng {1} để kiểm tra vùng đã chọn.|使用{2}检查选定数据。'.format(*titles))
    if key=='E13':
        purpose=tri('Compare short-term capability (Cpk) with overall performance (Ppk).|So sánh năng lực ngắn hạn (Cpk) với hiệu suất tổng thể (Ppk).|比较短期过程能力 (Cpk) 和整体表现 (Ppk)。')
    if key=='E03':
        purpose=tri('Track subgroup averages and ranges over time.|Theo dõi giá trị trung bình và khoảng biến thiên của từng nhóm theo thời gian.|按时间跟踪各子组的均值和极差。')
    if key=='F03':
        purpose=tri('Separate variation across parts from repeatability and operator differences.|Tách biến thiên giữa các chi tiết khỏi sai số lặp lại và chênh lệch giữa người đo.|区分零件间变差、重复性和测量员差异。')
    return [purpose,inputs,guide,out,[' / '.join(example)]*3]
