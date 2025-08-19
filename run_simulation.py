import argparse

from simulator.config import load_config
from simulator.simulation import run_simulation, setup_output_directory

def main():
    """Main function to run the particle detector simulation."""
    parser = argparse.ArgumentParser(description="Particle Detector Simulator")
    parser.add_argument(
        '--config',
        type=str,
        default='simulator_config.yaml',
        help='Path to the simulation configuration YAML file.'
    )
    parser.add_argument(
        '--output_dir',
        type=str,
        default='data/simulation_output',
        help='Directory to save the output CSV files.'
    )
    args = parser.parse_args()

    config = load_config(args.config)
    setup_output_directory(args.output_dir)
    run_simulation(config, args.output_dir)
    print("Simulation finished.")

if __name__ == "__main__":
    main()
