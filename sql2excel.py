import sys
import re
import configparser
from pathlib import Path

import pyodbc
from openpyxl import load_workbook


# SQL Server 接続文字列
CONFIG_FILE = Path(__file__).parent / "config.ini"

def get_connection_string():
    config = configparser.ConfigParser()
    config.read(CONFIG_FILE, encoding="utf-8")

    return config.get("database", "connection_string")


def split_batches(sql):
    """GO で SQL を分割する"""
    return re.split(
        r"^\s*GO\s*(?:--.*)?$",
        sql,
        flags=re.IGNORECASE | re.MULTILINE
    )

def write_excel(template_file, output_file, results):

    wb = load_workbook(template_file)
    ws = wb.active
    # 印刷時のページヘッダー(中央)
    ws.oddHeader.center.text = Path(sys.argv[1]).stem
    ws.oddHeader.center.size = 15
    ws.oddHeader.center.font = "游ゴシック"

    # 既存データをクリア（ヘッダーは残す）
    if ws.max_row > 1:
        ws.delete_rows(2, ws.max_row)

    row_no = 2

    for columns, rows in results:

        # ヘッダー
        for col_no, name in enumerate(columns, 1):
            ws.cell(row=1, column=col_no, value=name)

        # データ
        for row in rows:
            for col_no, value in enumerate(row, 1):
                ws.cell(
                    row=row_no,
                    column=col_no,
                    value=value
                )
            row_no += 1

    wb.save(output_file)

def main():

    if len(sys.argv) < 3:
        print("Usage: python sql2excel.py filename.sql template.xlsx")
        return 1

    sql_file = Path(sys.argv[1])
    template_file = Path(sys.argv[2])

    if not sql_file.exists():
        print(f"File not found: {sql_file}")
        return 1

    # Excel ファイル名
    excel_file = sql_file.with_suffix(".xlsx")

    # SQL ファイル読み込み
    sql = sql_file.read_text(encoding="utf-8-sig")

    batches = split_batches(sql)

    try:
        results = []
        connection_string = get_connection_string()
        with pyodbc.connect(connection_string) as conn:
            cursor = conn.cursor()
            for batch in batches:

                batch = batch.strip()

                if not batch:
                    continue

                print("Executing SQL...")

                cursor.execute(batch)

                while True:

                    if cursor.description:

                        columns = [
                            col[0] for col in cursor.description
                        ]

                        rows = [tuple(row) for row in cursor.fetchall()]
                        results.append((columns, rows))
                        print(f"  {len(rows)} rows")
                    if not cursor.nextset():
                        break
            cursor.close()

        output_dir = sql_file.parent.parent / "output"
        output_dir.mkdir(exist_ok=True)

        output_file = output_dir / sql_file.with_suffix(".xlsx").name

        if not template_file.exists():
            print(f"Template not found: {template_file}")
            return 1

        write_excel(template_file, output_file, results)

        print(f"Excel created: {output_file}")


    except Exception as e:
        print(f"Error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
