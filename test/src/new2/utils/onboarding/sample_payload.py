def get_sample_payload():
    return {
        "Customer": {
            "Salutation": "Mr.",
            "First Name": "John",
            "Middle Name": "Doe",
            "Last Name": "Smith",
            "Date of Birth": "1990-01-01",
            "Citizenship": "US",
            "Place Of Birth": "New York",
            "Residency": "Permanent Resident",
            "Marital Status": "Single",
            "Gender": "Male",
            "Primary ID Number": "123456789"
        },
        "Risk Details": {
            "Risk Rating": "Medium"
        },
        "Branch": "NY Branch",
        "Address Details": {
            "Primary Address": {
                "addressLine1": "123 Main St",
                "zip": "10001",
                "city": "New York"
            },
            "Secondary Address": {
                "addressLine1": "456 Broadway",
                "zip": "10002",
                "city": "New York"
            },
            "NRE Address": {
                "addressLine1": "789 Park Ave",
                "zip": "10003",
                "city": "New York"
            }
        },
        "Contact Details": {
            "Primary Contact": {
                "email": "john.smith@example.com",
                "phoneNum": "1234567890"
            },
            "Marketing Message Opt-In/Out": "Opt-In",
            "Service Message Opt-In/Out": "Opt-Out"
        },
        "Employment": {
            "Employment Status": "EMPLOYED",
            "Employer Company Name": "Tech Corp",
            "Employer Address": "789 Tech Ave, Silicon Valley",
            "Occupation": "Software Engineer"
        },
        "CustomerRelationships": [
            {
                "CustomerName": "Jane Doe",
                "Relationship": "Sister"
            }
        ],
        "RMDetails": {
            "Name": "Richard Roe",
            "Email": "richard.roe@example.com"
        },
        "product_details": {}
    }

# Example usage:
if __name__ == "__main__":
    payload = get_sample_payload()
    print(payload)
