# -*- coding: utf-8 -*-
"""
通用方案抽取脚本（不依赖硬编码路径）。
支持 .docx / .pdf，自动识别类型，抽取全文与表格为 .txt。

用法：
    python extract_scheme.py <方案路径.docx|方案路径.pdf> [输出.txt]
依赖：
    python-docx（docx 抽取）、pdfplumber（pdf 抽取）
"""
import sys
import os


def extract_docx(path, out):
    from docx import Document
    doc = Document(path)
    with open(out, 'w', encoding='utf-8') as f:
        for p in doc.paragraphs:
            if p.text.strip():
                f.write(p.text + '\n')
        for ti, table in enumerate(doc.tables):
            f.write(f'\n===== 表格 {ti + 1} =====\n')
            for row in table.rows:
                f.write(' | '.join(c.text.strip() for c in row.cells) + '\n')


def extract_pdf(path, out):
    import pdfplumber
    with pdfplumber.open(path) as pdf:
        with open(out, 'w', encoding='utf-8') as f:
            for i, page in enumerate(pdf.pages):
                text = page.extract_text() or ''
                f.write(f'\n===== 第 {i + 1} 页 =====\n')
                f.write(text)
                for table in page.extract_tables():
                    for row in table:
                        f.write(' | '.join(str(c).strip() if c else '' for c in row) + '\n')


def main():
    if len(sys.argv) < 2:
        print('Usage: python extract_scheme.py <scheme.docx|scheme.pdf> [output.txt]')
        sys.exit(1)
    path = sys.argv[1]
    if not os.path.exists(path):
        print(f'文件不存在: {path}')
        sys.exit(1)
    out = sys.argv[2] if len(sys.argv) > 2 else (os.path.splitext(path)[0] + '_content.txt')
    low = path.lower()
    if low.endswith('.pdf'):
        extract_pdf(path, out)
    elif low.endswith('.docx'):
        extract_docx(path, out)
    else:
        print('不支持的文件类型，请使用 .docx 或 .pdf')
        sys.exit(1)
    print(f'Extracted to: {out}')


if __name__ == '__main__':
    main()
