
def read_DID(ECU: str, DID: str):
    # Gets ECU ID and the requested DID, it will read using Service 22
    return DID

def security_key(sec_level: int):
    return sec_level

def change_active_session(ADASimulator, ECU: str, Session: str):
    # Use service 10 to change for the active session
    if Session == 'Extended':
        # ask ECU to change its active session to extended
        # look for the Sec03 Key
        ADASimulator.session = 'extended'
    if Session == "Programming":
        # ask ECU to change its active session to programming
        # look for the Sec01 Key
        ADASimulator.session = 'programming'
    if Session == "Default":
            # ask ECU to change its active session to programming
            # look for the Sec01 Key
            ADASimulator.session = 'default'
    return ADASimulator.session
