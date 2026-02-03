import argparse
from tabulate import tabulate
from utils.reader import load_data_from_files
from reports.average_gdp import AverageGDPReport

REPORT_REGISTRY = {
    "average-gdp": AverageGDPReport()
}

def main():
    parser = argparse.ArgumentParser(description="Macroeconomic Data Processor")
    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=True)
    args = parser.parse_args()

    report_engine = REPORT_REGISTRY.get(args.report)
    if not report_engine:
        print(f"Ошибка '{args.report}'")
        return

    raw_data = load_data_from_files(args.files)

    table_data = report_engine.calculate(raw_data)

    if table_data:
        print(tabulate(table_data, headers=report_engine.headers, tablefmt="outline"))
    else:
        print("Не найдена информация для отображения.")

if __name__ == "__main__":
    main()