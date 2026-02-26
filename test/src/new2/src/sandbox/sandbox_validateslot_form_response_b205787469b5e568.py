def run():
    global slot_form_goahead
    global slot_form_goahead
    global slot_form_goahead
    global slot_form_goahead
    global slot_form_response
    import json
    
    class MyModel:
        def __init__(self, flow_token, firstName, lastName, email, source):
            self.flow_token = flow_token
            self.firstName = firstName
            self.lastName = lastName
            self.email = email
            self.source = source
    
        def validate(self):
            errors = []
    
            if len(self.firstName) <= 3:
                errors.append("Name must be more than 3 characters")
    
            if len(self.lastName) <= 3:
                errors.append("Name must be more than 3 characters")
    
            if not self.email.endswith("gmail.com"):
                errors.append("Email must be a gmail.com address")
    
            return errors
    
    slot_form_goahead = "no"
    
    try:
        data = json.loads(json.loads(slot_form_response))
    
        # Extract data from JSON
        flow_token = data.get("flow_token")
        firstName = data.get("firstName")
        lastName = data.get("lastName")
        email = data.get("email")
        source = data.get("source")
    
        # Create MyModel instance
        model = MyModel(flow_token, firstName, lastName, email, source)
    
        # Validate the model
        validation_errors = model.validate()
    
        if not validation_errors:
            print({
                "flow_token": flow_token,
                "firstName": firstName,
                "lastName": lastName,
                "email": email,
                "source": source
            })
            slot_form_goahead = "yes"
        else:
            slot_form_goahead = "refill"
    
    except json.decoder.JSONDecodeError:
        slot_form_goahead = "no"
    
