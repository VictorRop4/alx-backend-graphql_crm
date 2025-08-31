#!/usr/bin/env python3
import sys
import logging
from datetime import datetime, timedelta
from gql import gql, Client
from gql.transport.requests import RequestsHTTPTransport

# Configure logging
LOG_FILE = "/tmp/order_reminders_log.txt"
logging.basicConfig(filename=LOG_FILE, level=logging.INFO)

def main():
    # Setup GraphQL transport
    transport = RequestsHTTPTransport(
        url="http://localhost:8000/graphql",
        verify=True,
        retries=3,
    )

    client = Client(transport=transport, fetch_schema_from_transport=True)

    # Calculate cutoff date (7 days ago)
    cutoff_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")

    # GraphQL query
    query = gql("""
        query GetRecentOrders($cutoff: Date!) {
            orders(orderDate_Gte: $cutoff) {
                id
                customer {
                    email
                }
            }
        }
    """)

    params = {"cutoff": cutoff_date}

    try:
        result = client.execute(query, variable_values=params)
        orders = result.get("orders", [])

        for order in orders:
            order_id = order["id"]
            email = order["customer"]["email"]
            logging.info("%s - Reminder: Order %s for %s", datetime.now().isoformat(), order_id, email)

        print("Order reminders processed!")

    except Exception as e:
        logging.error("%s - Error fetching orders: %s", datetime.now().isoformat(), str(e))
        sys.exit(1)

if __name__ == "__main__":
    main()

