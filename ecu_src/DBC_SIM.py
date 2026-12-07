DIDs = {
        ### Identifiers
        'F120': ['mobile eye part number', 'MJ8T-14H102-AAA'],
        'F122': ['treerunner part number', 'TJ8T-14H102-AAA'],
        'F123': ['hsm part number', 'SJ8T-14H102-AA'],
        'F125': ['aurix part number', 'HJ8T-14H102-AAA'],
        'F180': ['pbl part number', 'PJ8T-14H102-AAA'],
        'F109': ['pbl version', [ 1, 0, 0]],
        ### Writable DIDs
        'DYYY': {'Brand:': { '0x01' : 'Ford' , '0x02' : 'Lincoln' },
                 'Model': { '0x01' : 'Focus' , '0x02' : 'SUV' , '0x03' : 'Bronco' },
                 'Market': { '0x01' : 'NA' , '0x02' : 'EU' , '0x03' : 'CHN' },
                 'Energy': { '0x01' : 'ICE' , '0x02' : 'HEV' , '0x03' : 'BEV' }
                 },
                 # DYYY = 01 02 03 02 : HEV Ford SUV for the China Market
        ### Non Writable DIDs
        'DXXX': ('VIN', 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX')
}

#Modify and charge this settinmg will be equivalent to flñash a new version