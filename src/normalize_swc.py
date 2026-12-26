SLITHER_TO_DASP = {
    "reentrancy-eth": ("Reentrancy", "SWC-107"),
    "reentrancy-no-eth": ("Reentrancy", "SWC-107"),
    "tx-origin": ("Access Control", "SWC-115"),
    "suicidal": ("Access Control", "SWC-106"),
    "unchecked-lowlevel": ("Unchecked Low-level Calls", "SWC-104"),
    "unchecked-send": ("Unchecked Low-level Calls", "SWC-104"),
    "timestamp": ("Time Manipulation", "SWC-116"),
    "weak-prng": ("Bad Randomness", "SWC-120"),
}

def normalize_slither_detector(detector_name: str):
    return SLITHER_TO_DASP.get(detector_name, ("Other", "N/A"))
