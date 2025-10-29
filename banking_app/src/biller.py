# A mock database of registered billers
# In a real application, this would be stored in a database.

billers = {
    "1000000001": {
        "name": "Eko Electricity Distribution Company",
        "service": "Postpaid Electricity"
    },
    "1000000002": {
        "name": "MTN Nigeria",
        "service": "Airtime Top-up"
    },
    "1000000003": {
        "name": "Spectranet",
        "service": "Internet Subscription"
    },
    "1000000004": {
        "name": "Lagos Water Corporation",
        "service": "Water Bill"
    }
}

def get_biller(biller_id):
    """Returns a biller's details from the mock database."""
    return billers.get(biller_id)

def display_billers():
    """Displays all available billers."""
    print("\nAvailable Billers:")
    for biller_id, details in billers.items():
        print(f"  ID: {biller_id} - {details['name']} ({details['service']})")
    print("")