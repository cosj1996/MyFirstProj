from ecu_src.ADAS_SIM import ADASimulator
from ecu_src.DBC_SIM import DIDs
from tools import DET_UDS_sim

sec_level = DET_UDS_sim.security_key(1)
print(sec_level)

request = DET_UDS_sim.change_active_session(ADASimulator, ECU = 0x726, Session = 'Default')
print(request)

car_vin = DIDs['DXXX']
print(car_vin[1])

print(ADASimulator.session)

adas = ADASimulator()
adas_did = ADASimulator.service22('F125')
adas_ses = adas.service10()

print(adas_did)
print(adas_ses)
