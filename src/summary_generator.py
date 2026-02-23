def generate_summary(kpis):

    return f"""
    Executive Financial Summary

    Total Transactions: {kpis['total_transactions']:,}
    Gross Revenue: ${kpis['total_revenue']:,.2f}
    Refund Volume: ${kpis['total_refunds']:,.2f}
    Net Revenue: ${kpis['net_revenue']:,.2f}
    Avg Transaction Value: ${kpis['avg_transaction_value']:,.2f}
    Error Rate: {kpis['error_rate']:.2f}%
    """