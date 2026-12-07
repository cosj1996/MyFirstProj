Feature: Smoke Test
    
    Scenario: Tracing ECU CAN Connection
        Given ECU is connected on the bench
        When user ask for ECU Status using "CAN or UDS Interface"
        Then unit answers "status"

    Scenario: Asking for the current Session
        Given ECU is connected on the bench
        When user ask for ECU Current Status "CAN or UDS Interface"
        Then unit answers "<status>"