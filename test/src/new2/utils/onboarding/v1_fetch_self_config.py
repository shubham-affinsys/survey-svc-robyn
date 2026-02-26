def fetch_self_config(headers, identity, query_params):
    return {
        "allow_product_selection": True,
        "allow_landing_page": True,
        "default_product_category": "retail",
        "sign_up_process": {
            "process_mode": "add",
            "process_id": "d3e5b294-4930-430e-ae11-07932c22a3a6",
            "process_name": "Signup Page",
            "process_type": "multiple",
            "process_list": [
                {
                    "screen_id": "signup",
                    "title": "Signup Screen",
                    "group": "onboarding",
                    "disable": False
                }
            ]
        },
        "resume_process": {
            "process_mode": "add",
            "process_id": "d3e5b294-4930-430e-ae11-07932c22a3a6",
            "process_name": "Resume Page",
            "process_type": "multiple",
            "process_list": [
                {
                    "screen_id": "resume",
                    "title": "Resume Screen",
                    "group": "onboarding",
                    "disable": False
                }
            ]
        },

        "landing_page_process": {
            "process_mode": "add",
            "process_id": "d3e5b294-4930-430e-ae11-07932c22a3a6",
            "process_name": "Landing Page",
            "process_type": "multiple",
            "process_list": [
                {
                    "screen_id": "landing_page",
                    "title": "Landing Screen",
                    "group": "onboarding",
                    "disable": False
                }
            ]
        },
        "track_application_process": {
            "process_mode": "add",
            "process_id": "d3e5b294-4930-430e-ae11-07932c22a3a6",
            "process_name": "Tracking Page",
            "process_type": "multiple",
            "process_list": [
                {
                    "screen_id": "tracking",
                    "title": "Tracking Screen",
                    "group": "onboarding",
                    "disable": False
                }
            ]
        },
        "default_product": {
            "product_key": "RT001",
            "product_name": "ABCD"
        },
        "product_filters_url": "/products/v1/fetch-product-filters/",
        "product_search_url": "/products/v1/filter-products/",
        "ntb_login_url": "ntb-customers/onboard/initiate/",
        "ntb_logout_url": "ntb-customers/logout/",
        "get_current_user_url": "ntb-customers/get-current-user-details/",
        "ntb_generate_otp_url": "ntb-customers/onboard/mobile/request-otp/",
        "verify_user_url": "ntb-customers/onboard/mobile/verify-otp/",
        "theme_config": {
            "primary_color": "#00beaf",
            "secondary_color": "#0059b1",
            "client_logo": "https://portal.dev.bankbuddy.me/console/logo.png",
            "contact_number": ["+91 9999999999"],
            "email": "support@afinsys.com",
            "product_selection_title": "Find Your Best Banking Product",
            "allow_feature_section": True,
            "feature_list": [
                {
                    "icon": "lock",
                    "title": "Fast, secure sign-in",
                    "description":
                        "Log in to our mobile app with Touch ID®, Face ID® or your fingerprint.",
                },
                {
                    "icon": "chat_bubble",
                    "title": "Custom Alerts",
                    "description":
                        "Set alerts for account changes, like unusual activity, payments and more.",
                },
            ],
            "feature_section_title": "Features",
            "product_categories": [
                {
                    "id": "loans",
                    "title": "Loans",
                    "description":
                        "Perfect for individuals and families. Enjoy competitive interest rates, easy access to funds, and a range of benefits tailored to your personal financial needs.",
                }
            ],
            "etb_ntb_confirmation_message": "Are you an existing Customer? if yes, please select the 'Existing Customer' option to continue with your application",
            "client_name": "BankBuddy"
        }
    }
