# Error codes database 
error_codes = {
    
    # Windows    
    '0x80070005': {
        'name': 'Access Denied',
        'brand': 'Windows',
        'solution': '1. Run as Administrator\n2. Check file permissions\n3. Disable antivirus temporarily'
    },
    '0x80004005': {
        'name': 'Unspecified Error',
        'brand': 'Windows',
        'solution': '1. Run Windows Update Troubleshooter\n2. Clear Windows Update cache\n3. Restart your laptop'
    },
    '0x80070057': {
        'name': 'Incorrect Parameter',
        'brand': 'Windows',
        'solution': '1. Run CHKDSK\n2. Check Windows Update\n3. Free up disk space'
    },
    
    # HP
    
    '601': {
        'name': 'Battery Warning',
        'brand': 'HP',
        'solution': '1. Update BIOS from HP website\n2. Run HP Battery Check\n3. Replace battery if old'
    },
    '3f0': {
        'name': 'Boot Device Not Found',
        'brand': 'HP',
        'solution': '1. Check hard drive connection\n2. Reset BIOS to default\n3. Run HP Hardware Diagnostics'
    },
    '90b': {
        'name': 'Cooling Fan Error',
        'brand': 'HP',
        'solution': '1. Clean fan and vents\n2. Check fan is spinning\n3. Replace fan if broken'
    },
    
    # Lenovo
    
    '2100': {
        'name': 'HDD Initialisation Error',
        'brand': 'Lenovo',
        'solution': '1. Check hard drive connection\n2. Reset BIOS\n3. Run Lenovo Diagnostics'
    },
    '0190': {
        'name': 'Critical Low Battery',
        'brand': 'Lenovo',
        'solution': '1. Connect charger immediately\n2. Check charger is working\n3. Replace battery if not charging'
    },
    '1802': {
        'name': 'Unauthorised Network Card',
        'brand': 'Lenovo',
        'solution': '1. Use Lenovo-approved WiFi card\n2. Update BIOS\n3. Contact Lenovo Support'
    },
    
    # Asus
    
    '55': {
        'name': 'Memory Not Installed',
        'brand': 'ASUS',
        'solution': '1. Reseat RAM sticks\n2. Try one RAM stick at a time\n3. Clean RAM contacts'
    },
    'a2': {
        'name': 'IDE Detection Error',
        'brand': 'ASUS',
        'solution': '1. Check drive connections\n2. Reset BIOS\n3. Try different SATA port'
    },
    '99': {
        'name': 'Super IO Error',
        'brand': 'ASUS',
        'solution': '1. Reset BIOS\n2. Clear CMOS\n3. Update BIOS'
    },
    
    # Dell
    
    '2000:0142': {
        'name': 'Hard Drive Failure',
        'brand': 'Dell',
        'solution': '1. Back up data immediately\n2. Run Dell Diagnostics\n3. Replace hard drive'
    },
    '2000:0151': {
        'name': 'Hard Drive Not Found',
        'brand': 'Dell',
        'solution': '1. Check BIOS for drive\n2. Reseat hard drive\n3. Try different SATA port'
    },
    '2000:0333': {
        'name': 'Graphics Error',
        'brand': 'Dell',
        'solution': '1. Update graphics drivers\n2. Run Dell Diagnostics\n3. Check display connection'
    }
}