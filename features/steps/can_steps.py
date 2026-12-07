from behave import given, then, when


@given ("ECU is connected on the bench")
def step_connection_check():
    message = "Checking for ECU connection..."
    return message
