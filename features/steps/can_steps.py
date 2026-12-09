from behave import given, then, when


@given ("ECU is connected on the bench")
def step_connection_check():
    message = "Checking for ECU connection..."
    return message

@when ('user ask for ECU Current Status "{CAN or UDS Interface}"')
def step_ask_current_session():
    message = "Asking for the current status..."
    return message

@then ("unit answers Session Type")
def step_validate_answer():
    message = "unit answers Session Type"
    return message
