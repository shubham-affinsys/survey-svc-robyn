def run():
    global slot_3x1_tanla_templates_to_use
    global slot_Bypass_fetch_application
    slot_3x1_tanla_templates_to_use = get_env_or_default("ENV_3x1_TANLA_TEMPLATES", "UAT").lower()
    slot_Bypass_fetch_application = "no"
