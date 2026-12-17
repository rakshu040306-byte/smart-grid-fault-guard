import numpy as np

def generate_normal_readings():
    return {
        "House Zone A": round(np.random.uniform(228.5, 231.8), 1),
        "House Zone B": round(np.random.uniform(228.2, 231.5), 1),
        "House Zone C": round(np.random.uniform(227.9, 231.2), 1),
        "House Zone D": round(np.random.uniform(228.8, 232.0), 1),
        "current_a": round(np.random.uniform(10.0, 12.5), 1)
    }

def generate_short_circuit():
    return {
        "dip_voltage": round(np.random.uniform(32.0, 54.0), 1),
        "spike_current": round(np.random.uniform(82.0, 98.0), 1),
        "reroute_voltage": round(np.random.uniform(224.5, 227.8), 1)
    }

def generate_overload():
    return {
        "sag_voltage": round(np.random.uniform(202.0, 214.0), 1),
        "high_current": round(np.random.uniform(43.0, 52.0), 1),
        "stabilized_voltage": round(np.random.uniform(226.0, 229.0), 1)
    }
