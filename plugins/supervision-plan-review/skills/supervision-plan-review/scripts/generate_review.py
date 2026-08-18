# -*- coding: utf-8 -*-
"""
通用 Word 审核意见书生成脚本（深度条款比对版）。
读取 findings.json，生成结构化 .docx，复用精确排版（A4、黑体标题、仿宋正文、
6 列审核明细表、重点行红字红底）。

用法：
    python generate_review.py <findings.json> [输出.docx]
依赖：
    python-docx
findings.json 结构见技能 SKILL.md 第四节。
"""
import sys
import os
import json
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

RED = RGBColor(192, 0, 0)
GREY = RGBColor(128, 128, 128)
BLUE_HEADER = 'D9E2F3'
PINK_KEY = 'FCE4EC'

doc = Document()
for _sec in doc.sections:
    _sec.top_margin = Cm(2.5)
    _sec.bottom_margin = Cm(2.5)
    _sec.left_margin = Cm(2.8)
    _sec.right_margin = Cm(2.8)


def add_centered_title(text, font_size=22):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = '黑体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    run.font.size = Pt(font_size)
    run.font.bold = True
    return p


def add_section_title(text, font_size=16):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = '黑体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    run.font.size = Pt(font_size)
    run.font.bold = True
    p.paragraph_format.line_spacing = 1.5
    return p


def add_body(text, bold=False, color=None, size=14):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = '仿宋'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '仿宋')
    run.font.size = Pt(size)
    p.paragraph_format.line_spacing = 1.5
    if bold:
        run.font.bold = True
    if color:
        run.font.color.rgb = color
    return p


def set_cjk(run, font='仿宋'):
    run.font.name = font
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font)


def main():
    if len(sys.argv) < 2:
        print('Usage: python generate_review.py <findings.json> [output.docx]')
        sys.exit(1)
    fpath = sys.argv[1]
    if not os.path.exists(fpath):
        print(f'文件不存在: {fpath}')
        sys.exit(1)
    with open(fpath, encoding='utf-8') as f:
        data = json.load(f)

    pi = data.get('plan_info', {})
    items = data.get('review_items', [])
    key_sug = data.get('key_suggestions', {})
    gen_sug = data.get('general_suggestions', {})
    dw = data.get('dangerous_work', {})
    conclusion = data.get('conclusion', '修改后重新报送')
    sources = data.get('sources', {})

    sep = '─' * 30
    add_centered_title(sep)
    add_centered_title('施工方案审核意见书')
    add_centered_title(sep)

    # 一、方案基本信息
    add_section_title('一、方案基本信息')
    add_body(f'  方案类型：{pi.get("plan_type", "")}')
    add_body(f'  方案名称：{pi.get("plan_name", "")}')
    add_body(f'  工程名称：{pi.get("project_name", "")}')
    add_body(f'  编制单位：{pi.get("contractor", "")}')
    add_body(f'  监理单位：{pi.get("supervisor", "")}')
    add_body(f'  审核日期：{pi.get("review_date", "")}')

    # 二、审核依据
    add_section_title('二、审核依据')
    add_body('（一）一级来源：IMA知识库检索', bold=True)
    add_body('  ' + sources.get('kb', '（未使用知识库 / 知识库未连接，转网页兜底）'))
    add_body('（二）二级来源：权威网页补充检索', bold=True)
    add_body('  ' + sources.get('web', '（未使用网页补充）'))
    add_body('（三）版本时效性说明', bold=True)
    for vn in sources.get('version_notes', []):
        is_key = ('现行有效' in vn) or ('强制性' in vn) or ('重点' in vn)
        add_body('  ' + vn, bold=is_key, color=RED if is_key else None)

    # 三、危大工程判定
    add_section_title('三、危大工程判定')
    add_body(f'  是否属于危大工程：{dw.get("is_dw", "不适用")}')
    if dw.get('desc'):
        add_body('  ' + dw.get('desc'), color=GREY)

    # 四、审核结论
    add_section_title('四、审核结论')
    add_body(conclusion, bold=True, color=RED)

    # 五、审核意见明细
    add_section_title('五、审核意见明细')
    table = doc.add_table(rows=1 + len(items), cols=6)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = 'Table Grid'
    headers = ['序号', '审核项目', '审核内容', '存在问题', '依据条文', '等级']
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            set_cjk(run, '黑体')
            run.font.size = Pt(11)
            run.font.bold = True
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{BLUE_HEADER}"/>')
        cell._tc.get_or_add_tcPr().append(shading)
    for idx, item in enumerate(items):
        row = table.rows[idx + 1]
        vals = [str(item.get('no', '')), item.get('project', ''), item.get('content', ''),
                item.get('problem', ''), item.get('basis', ''), item.get('level', '')]
        for j, v in enumerate(vals):
            cell = row.cells[j]
            cell.text = v
            p = cell.paragraphs[0]
            for run in p.runs:
                set_cjk(run, '仿宋')
                run.font.size = Pt(9) if j in [3, 4] else Pt(10)
            if j in [3, 4]:
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        if item.get('level') == '重点':
            lc = row.cells[5]
            for run in lc.paragraphs[0].runs:
                run.font.bold = True
                run.font.color.rgb = RED
            shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{PINK_KEY}"/>')
            lc._tc.get_or_add_tcPr().append(shading)

    # 六、整改建议
    add_section_title('六、整改建议')
    key_items = [i for i in items if i.get('level') == '重点']
    gen_items = [i for i in items if i.get('level') == '一般']
    add_body('【重点整改项——必须修改后方可重新报送】', bold=True, color=RED)
    for item in key_items:
        no = item.get('no')
        add_body(f'  {no}. [{item.get("project", "")}] {item.get("content", "")}', bold=True)
        add_body(f'     问题：{item.get("problem", "")}')
        add_body(f'     整改建议：', bold=True)
        add_body(f'     {key_sug.get(str(no), key_sug.get(no, "参照依据条文修改方案内容。"))}')
    add_body('【一般整改项——应予修改完善】', bold=True, color=GREY)
    for item in gen_items:
        no = item.get('no')
        add_body(f'  {no}. [{item.get("project", "")}] {item.get("content", "")}', bold=True)
        add_body(f'     问题：{item.get("problem", "")}')
        add_body(f'     整改建议：', bold=True)
        add_body(f'     {gen_sug.get(str(no), gen_sug.get(no, "参照依据条文修改方案内容。"))}')

    # 七、审核人
    add_section_title('七、审核人')
    add_body('  监理方案审核工程师：陈守正')
    add_body(f'  日期：{pi.get("review_date", "")}')
    add_body('')
    add_body('  审核流程说明：', bold=True)
    add_body('  IMA知识库检索：' + ('✓ 已完成（一级来源）' if sources.get('kb') else '✗ 未使用（转网页兜底）'))
    add_body('  权威网页补充：' + ('✓ 已完成（二级来源）' if sources.get('web') else '✗ 未使用'))
    add_body('  法规核对原则：仅依据政府官网数据 / 官方标准全文', bold=True)
    add_body('  规范版本核对：', bold=True)
    for vn in sources.get('version_notes', []):
        is_key = ('现行有效' in vn) or ('强制性' in vn)
        add_body('    - ' + vn, color=RED if is_key else None)

    out_path = sys.argv[2] if len(sys.argv) > 2 else (os.path.splitext(fpath)[0] + '_审核意见书.docx')
    doc.save(out_path)
    print(f'Saved to: {out_path}')
    print(f'Total items: {len(items)} (重点 {len(key_items)}, 一般 {len(gen_items)})')


if __name__ == '__main__':
    main()
