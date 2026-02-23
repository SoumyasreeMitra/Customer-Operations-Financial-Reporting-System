import pandas as pd
import logging
import os
from datetime import datetime
from config import REPORT_DIR

from openpyxl.styles import Font, Alignment
from openpyxl.chart import LineChart, BarChart, Reference


def auto_adjust_columns(ws):
    for col in ws.columns:
        max_length = 0
        column = col[0].column_letter
        for cell in col:
            if cell.value:
                max_length = max(max_length, len(str(cell.value)))
        ws.column_dimensions[column].width = max_length + 3


def generate_excel_report(kpis):

    if not os.path.exists(REPORT_DIR):
        os.makedirs(REPORT_DIR)

    filename = f"financial_report_{datetime.now().strftime('%Y_%m_%d_%H_%M_%S')}.xlsx"
    output_path = os.path.join(REPORT_DIR, filename)

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:

        # =============================
        # 1️⃣ EXECUTIVE SUMMARY
        # =============================

        summary_df = pd.DataFrame({
            "Metric": [
                "Total Transactions",
                "Total Revenue",
                "Total Refunds",
                "Net Revenue",
                "Average Transaction Value",
                "Refund Rate",
                "Error Rate"
            ],
            "Value": [
                kpis["total_transactions"],
                kpis["total_revenue"],
                kpis["total_refunds"],
                kpis["net_revenue"],
                kpis["avg_transaction_value"],
                kpis["refund_rate"],
                kpis["error_rate"]
            ]
        })

        summary_df.to_excel(writer, sheet_name="Executive Summary", index=False)
        ws = writer.sheets["Executive Summary"]

        # Bold header
        for cell in ws[1]:
            cell.font = Font(bold=True)

        # Currency formatting
        currency_rows = [3, 4, 5, 6]
        for row in currency_rows:
            ws[f"B{row}"].number_format = '"$"#,##0.00'

        # Percentage formatting
        ws["B7"].number_format = "0.00%"
        ws["B8"].number_format = "0.00%"

        # Bold Net Revenue row
        ws["A5"].font = Font(bold=True)
        ws["B5"].font = Font(bold=True)

        auto_adjust_columns(ws)

        # =============================
        # 2️⃣ MONTHLY PERFORMANCE
        # =============================

        monthly_df = kpis["monthly_net"].to_frame("Net Revenue")
        monthly_df.to_excel(writer, sheet_name="Monthly Performance")

        ms = writer.sheets["Monthly Performance"]

        for row in range(2, len(monthly_df) + 2):
            ms[f"A{row}"].number_format = "MMM YYYY"

        auto_adjust_columns(ms)

        line_chart = LineChart()
        line_chart.title = "Monthly Net Revenue Trend"
        line_chart.y_axis.title = "Revenue"
        line_chart.x_axis.title = "Month"

        line_chart.legend.position = "r"
        line_chart.style = 13
        line_chart.y_axis.majorGridlines = None

        line_chart.height = 12
        line_chart.width = 20

        data = Reference(ms, min_col=2, min_row=1, max_row=len(monthly_df) + 1)
        categories = Reference(ms, min_col=1, min_row=2, max_row=len(monthly_df) + 1)

        line_chart.add_data(data, titles_from_data=True)
        line_chart.set_categories(categories)

        ms.add_chart(line_chart, "E2")

        # =============================
        # 3️⃣ STATE PERFORMANCE
        # =============================

        state_df = kpis["state_performance"].to_frame("Net Revenue")
        state_df.to_excel(writer, sheet_name="State Performance")

        ss = writer.sheets["State Performance"]

        auto_adjust_columns(ss)

        bar_chart = BarChart()
        bar_chart.type = "col"
        bar_chart.title = "Revenue by Top 10 States"
        bar_chart.y_axis.title = "Revenue"
        bar_chart.x_axis.title = "State"

        bar_chart.legend.position = "r"
        bar_chart.style = 13
        bar_chart.y_axis.majorGridlines = None

        bar_chart.height = 12
        bar_chart.width = 20

        data = Reference(ss, min_col=2, min_row=1, max_row=len(state_df) + 1)
        categories = Reference(ss, min_col=1, min_row=2, max_row=len(state_df) + 1)

        bar_chart.add_data(data, titles_from_data=True)
        bar_chart.set_categories(categories)

        ss.add_chart(bar_chart, "E2")

        # =============================
        # 4️⃣ INSIGHTS SHEET (🔥 Elite Upgrade)
        # =============================

        

        # =============================
# 4️⃣ INSIGHTS SHEET
# =============================

        # =============================
# 4️⃣ INSIGHTS SHEET (UPGRADED)
# =============================

        insights = []

        state_series = kpis["state_performance"]
        monthly_series = kpis["monthly_net"]

        highest_state = state_series.idxmax()
        highest_state_value = state_series.max()

        lowest_month = monthly_series.idxmin()
        lowest_month_value = monthly_series.min()

        highest_month = monthly_series.idxmax()
        highest_month_value = monthly_series.max()

        insights.append(f"Total Net Revenue generated: ${kpis['net_revenue']:,.2f}")
        insights.append(f"Refund Rate remains controlled at {kpis['refund_rate']*100:.2f}% of revenue.")
        insights.append(f"Top contributing state: {highest_state} (${highest_state_value:,.2f}).")
        insights.append(f"Highest monthly revenue observed in {highest_month.strftime('%b %Y')} (${highest_month_value:,.2f}).")
        insights.append(f"Revenue drop observed in {lowest_month.strftime('%b %Y')} (${lowest_month_value:,.2f}).")
        insights.append("Overall revenue remained stable across most months with one notable decline.")

        insights_df = pd.DataFrame({"Business Insights": insights})
        insights_df.to_excel(writer, sheet_name="Insights", index=False)

        ins = writer.sheets["Insights"]
        ins["A1"].font = Font(bold=True)

        auto_adjust_columns(ins)