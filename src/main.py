import logging
from config import DATA_PATH
from data_loader import load_data
from data_validator import validate_data
from kpi_calculator import calculate_kpis
from report_generator import generate_excel_report
from logger_config import setup_logger


def main():

    setup_logger()

    logging.info("Starting Financial Reporting System...")

    df = load_data(DATA_PATH)

    validate_data(df)

    kpis = calculate_kpis(df)

    report_path = generate_excel_report(kpis)

    logging.info(f"Report successfully generated at {report_path}")
    logging.info("Execution completed successfully.")


if __name__ == "__main__":
    main()