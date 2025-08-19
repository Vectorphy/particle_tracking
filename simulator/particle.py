import numpy as np
import math

def generate_initial_particle(config):
    """Generates a single particle with random initial properties."""
    particle_type = np.random.choice(list(config['particle_types'].keys()))
    charge = config['particle_types'][particle_type]

    pt = np.random.uniform(*config['pt_range_gev'])
    eta = np.random.uniform(*config['eta_range'])
    phi = np.random.uniform(0, 2 * math.pi)

    px = pt * math.cos(phi)
    py = pt * math.sin(phi)

    theta = 2 * math.atan(math.exp(-eta))
    pz = pt / math.tan(theta)

    return {
        'type': particle_type,
        'charge': charge,
        'px': px,
        'py': py,
        'pz': pz,
        'pt': pt
    }
