import logging

def calculate_kpis(df):

    logging.info("Calculating KPIs...")

    total_transactions = len(df)

    total_revenue = df[df["amount"] > 0]["amount"].sum()
    total_refunds = df[df["amount"] < 0]["amount"].sum()

    net_revenue = total_revenue + total_refunds
    avg_transaction_value = df["amount"].mean()

    refund_rate = abs(total_refunds) / total_revenue if total_revenue != 0 else 0

    # Monthly aggregation
    df["year_month"] = df["date"].dt.to_period("M").dt.to_timestamp()

    monthly_net = (
        df.groupby("year_month")["amount"]
        .sum()
        .sort_index()
    )

    # Top 10 states
    state_performance = (
        df.groupby("merchant_state")["amount"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    error_rate = df["errors"].notna().mean()

    logging.info("KPIs calculated successfully.")

    return {
        "total_transactions": total_transactions,
        "total_revenue": total_revenue,
        "total_refunds": total_refunds,
        "net_revenue": net_revenue,
        "avg_transaction_value": avg_transaction_value,
        "refund_rate": refund_rate,
        "monthly_net": monthly_net,
        "state_performance": state_performance,
        "error_rate": error_rate
    }