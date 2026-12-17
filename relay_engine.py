import numpy as np

def execute_relay_action(fault_code, readings):
    response_ms = np.random.randint(11, 16)
    
    if fault_code == 0:  # Normal
        return {
            "status_banner": f"ENERGIZED (Nominal ~{readings['House Zone A']}V | 50.0 Hz)",
            "fault_active": False,
            "reroute_active": False,
            "houses": {
                "House Zone A": {"voltage": readings["House Zone A"], "status": "NORMAL • POWERED", "color": "#16a34a"},
                "House Zone B": {"voltage": readings["House Zone B"], "status": "NORMAL • POWERED", "color": "#16a34a"},
                "House Zone C": {"voltage": readings["House Zone C"], "status": "NORMAL • POWERED", "color": "#16a34a"},
                "House Zone D": {"voltage": readings["House Zone D"], "status": "NORMAL • POWERED", "color": "#16a34a"},
            },
            "log": ("All Feeders (A-D)", f"{readings['House Zone A']}V (50Hz)", "All Relays Closed", "HEALTHY / STABLE")
        }

    elif fault_code == 1:  # Short Circuit on Feeder B
        return {
            "status_banner": f"SELF-HEALING ACTIVE (Short Circuit Isolated in {response_ms}ms)",
            "fault_active": True,
            "reroute_active": True,
            "houses": {
                "House Zone B": {"voltage": 0.0, "status": "FAULT ISOLATED (SAFE)", "color": "#dc2626"},
                "House Zone C": {"voltage": readings["reroute_voltage"], "status": "REROUTED / HEALTHY", "color": "#0284c7"},
            },
            "log": ("Feeder B-04 (House Zone B)", f"230V → {readings['dip_voltage']}V Dip → 0V", f"Breaker R-02 Tripped ({response_ms}ms) & Rerouted", "ISOLATED (Safe)")
        }

    elif fault_code == 2:  # Overload on Feeder C
        return {
            "status_banner": f"LOAD BALANCED (Overload Mitigated in {response_ms}ms)",
            "fault_active": False,
            "reroute_active": True,
            "houses": {
                "House Zone C": {"voltage": readings["stabilized_voltage"], "status": "LOAD SHED • REROUTED", "color": "#0284c7"},
            },
            "log": ("Feeder C-02 (House Zone C)", f"230V → {readings['sag_voltage']}V Sag → {readings['stabilized_voltage']}V", f"Load Shed & Rerouted Bus-02 ({response_ms}ms)", "REROUTED (Active)")
        }
