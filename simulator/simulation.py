import os
import csv
import math
import numpy as np
from pathlib import Path

from .particle import generate_initial_particle

def setup_output_directory(output_dir):
    """Creates the output directory if it doesn't exist."""
    Path(output_dir).mkdir(parents=True, exist_ok=True)

def run_simulation(config, output_dir):
    """Main simulation loop."""
    B_z = config['magnetic_field_bz']
    detector_radii = sorted(config['detector_layers_radii'])
    resolution = config['hit_resolution']

    all_hits = []
    all_truth = []

    hit_id_counter = 1
    track_id_counter = 1

    print(f"Starting simulation for {config['num_events']} events...")

    for event_id in range(config['num_events']):
        num_particles = np.random.randint(
            config['particles_per_event_range'][0],
            config['particles_per_event_range'][1] + 1
        )

        for _ in range(num_particles):
            particle = generate_initial_particle(config)

            # Constants for helix calculation
            # R [m] = pT [GeV] / (0.3 * q * B [T])
            # We use 0.299792458 for more precision
            C = 0.299792458

            if particle['charge'] == 0: continue # Neutral particles fly straight, not handled here

            radius_of_curvature = particle['pt'] / (C * abs(particle['charge']) * B_z)

            # Initial rotation to align pT with x-axis for simpler calculation
            initial_azimuth = math.atan2(particle['py'], particle['px'])

            for layer_idx, layer_radius in enumerate(detector_radii):
                # A particle can only reach a layer if the layer's radius is smaller
                # than the diameter of the helix.
                if layer_radius > 2 * radius_of_curvature:
                    break # Particle cannot reach this or subsequent layers

                # Calculate path length 's' to intersection point
                # cos(s/R) = 1 - r_layer^2 / (2*R^2)
                cos_val = 1 - (layer_radius**2 / (2 * radius_of_curvature**2))

                # Check if a solution exists
                if abs(cos_val) > 1:
                    continue

                s_over_R = math.acos(cos_val)
                path_length = s_over_R * radius_of_curvature

                # Position in the particle's rotated frame (initial pT along x-axis)
                x_prime = radius_of_curvature * math.sin(s_over_R)
                y_prime = radius_of_curvature * (1 - math.cos(s_over_R)) * np.sign(particle['charge'])

                # Rotate back to the lab frame
                true_x = x_prime * math.cos(initial_azimuth) - y_prime * math.sin(initial_azimuth)
                true_y = x_prime * math.sin(initial_azimuth) + y_prime * math.cos(initial_azimuth)

                # Z position
                true_z = path_length * particle['pz'] / particle['pt']

                # Time is proportional to path length (assuming v ~ c)
                time = path_length / (C * 1e9) # in seconds

                # Momentum at the hit
                px_hit = particle['pt'] * math.cos(s_over_R * np.sign(particle['charge']) + initial_azimuth)
                py_hit = particle['pt'] * math.sin(s_over_R * np.sign(particle['charge']) + initial_azimuth)
                pz_hit = particle['pz'] # pz is constant

                # Smear the hit position
                smeared_x = true_x + np.random.normal(0, resolution)
                smeared_y = true_y + np.random.normal(0, resolution)
                smeared_z = true_z + np.random.normal(0, resolution)

                # Record hit and truth info
                hit = {
                    'hit_id': hit_id_counter,
                    'x': smeared_x,
                    'y': smeared_y,
                    'z': smeared_z,
                    'time': time,
                    'energy': 1.0, # Placeholder
                    'detector_id': layer_idx
                }
                all_hits.append(hit)

                truth = {
                    'track_id': track_id_counter,
                    'hit_id': hit_id_counter,
                    'particle_type': particle['type'],
                    'px': px_hit,
                    'py': py_hit,
                    'pz': pz_hit
                }
                all_truth.append(truth)

                hit_id_counter += 1

            track_id_counter += 1

    # Write to CSV files
    hits_path = os.path.join(output_dir, 'hits.csv')
    with open(hits_path, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['hit_id', 'x', 'y', 'z', 'time', 'energy', 'detector_id'])
        writer.writeheader()
        writer.writerows(all_hits)
    print(f"Successfully wrote {len(all_hits)} hits to {hits_path}")

    truth_path = os.path.join(output_dir, 'truth.csv')
    with open(truth_path, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['track_id', 'hit_id', 'particle_type', 'px', 'py', 'pz'])
        writer.writeheader()
        writer.writerows(all_truth)
    print(f"Successfully wrote {len(all_truth)} truth entries to {truth_path}")
