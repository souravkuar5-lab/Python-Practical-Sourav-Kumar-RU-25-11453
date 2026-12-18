# Name: Sourav Kumar | Roll No: RU-25-11453 | Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape

CSV_FILE = "students.csv"

def create_csv():
    rows = [
        ["ID", "Name", "Branch", "Score", "Status"],
        [1, "Aarav", "CSE", 88, "Pass"], [2, "Diya", "AIML", 76, "Pass"],
        [3, "Kabir", "CSE", 91, "Pass"], [4, "Meera", "ECE", 62, "Pass"],
        [5, "Rohan", "AIML", 48, "Fail"], [6, "Isha", "ECE", 83, "Pass"],
        [7, "Arjun", "CSE", 55, "Pass"], [8, "Sara", "AIML", 95, "Pass"],
        [9, "Dev", "ECE", 39, "Fail"], [10, "Tara", "CSE", 72, "Pass"]
    ]
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(rows)

def main():
    create_csv()
    with open(CSV_FILE, newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))
    for row in records:
        row["ID"], row["Score"] = int(row["ID"]), float(row["Score"])
    grouped = defaultdict(list)
    for row in records:
        grouped[row["Branch"]].append(row["Score"])
    summary = {
        branch: {"mean": round(statistics.mean(scores), 2),
                 "min": min(scores), "max": max(scores), "count": len(scores)}
        for branch, scores in grouped.items()
    }
    threshold = 60
    cleaned = [row for row in records if row["Score"] >= threshold]
    with open("students.json", "w", encoding="utf-8") as file:
        json.dump({"summary_by_branch": summary, "filtered_records": cleaned}, file, indent=4)

    root = ET.Element("Students")
    for row in cleaned:
        student = ET.SubElement(root, "Student")
        for key, value in row.items():
            ET.SubElement(student, key).text = str(value)
    ET.indent(root, space="  ")
    ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

    html_rows = "".join(
        "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row.values()) + "</tr>"
        for row in cleaned
    )
    html = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:80%}
th,td{border:1px solid #999;padding:9px;text-align:left}th{background:#dce8f5}</style>
</head><body><h2>Students scoring 60 or above</h2><table><tr>
<th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>""" + html_rows + "</table></body></html>"
    with open("students.html", "w", encoding="utf-8") as file:
        file.write(html)
    print("Records:", len(records), "| Filtered records:", len(cleaned))
    print("Branch summary:", json.dumps(summary, indent=2))
    print("Created students.csv, students.json, students.xml and students.html.")

if __name__ == "__main__":
    main()
