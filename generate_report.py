import json
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

json_data = """{
  "project_title": "Particle Detector Simulator",
  "abstract": "The Particle Detector Simulator is a Python-based application designed to simulate the trajectories of charged particles traversing a uniform magnetic field through cylindrical detector layers. It models particle kinematics, calculates intersection points (hits) with detector layers, introduces simulated detector resolution noise, and provides a graphical user interface (GUI) for both configuration management and 3D visualization of the generated events.",
  "introduction": "In high-energy physics, particle detectors play a critical role in tracking and identifying particles produced in collisions. The Particle Detector Simulator serves as an educational and developmental tool to understand the principles of particle tracking. It generates initial particle properties, calculates helical paths governed by a magnetic field, and records the interaction points as hits across multiple concentric detector layers, mimicking the operation of real-world tracking detectors.",
  "existing_system": "Existing particle simulation systems like Geant4 are highly accurate but come with steep learning curves, complex configurations, and substantial computational requirements. They are often too heavy for rapid prototyping, educational demonstrations, or testing lightweight tracking algorithms.",
  "proposed_system": "The proposed system is a lightweight, easy-to-use Particle Detector Simulator. It provides a simplified physics model (helical trajectories in a constant magnetic field) to quickly generate realistic hit data. The inclusion of a GUI allows users to instantly configure simulation parameters, run the simulation, and visually inspect the 3D tracks and detector hits.",
  "objectives": "1. To simulate the kinematics of charged particles (electrons, muons, pions, protons) in a magnetic field.\\n2. To compute intersection points of particle trajectories with concentric cylindrical detector layers.\\n3. To model detector resolution by applying Gaussian noise to hit positions.\\n4. To provide a graphical interface for configuring parameters, running simulations, and visualizing 3D tracks.\\n5. To output hit and truth data in a structured CSV format for further analysis.",
  "scope_of_work": "The project encompasses the development of the core simulation logic for particle generation and tracking, the creation of a configuration management system using YAML, the implementation of a 3D visualization GUI using Tkinter and Matplotlib, and the generation of structured output data files (hits.csv and truth.csv).",
  "operating_environment": {
    "hardware": "Standard PC with an entry-level processor (Intel Core i3 or equivalent), 4GB RAM, and minimal storage.",
    "software": "Python 3.x, Windows/Linux/macOS operating system."
  },
  "technology_used": "Python, Tkinter (GUI), Matplotlib (3D Plotting), NumPy (Numerical computations), PyYAML (Configuration), CSV (Data storage).",
  "feasibility_study": {
    "technical": "The project is technically feasible as it utilizes standard Python libraries which are well-documented and widely supported. The computational requirements for the simplified mathematical model are well within the capabilities of modern personal computers.",
    "economic": "The system is economically feasible as it relies entirely on open-source software (Python, NumPy, Matplotlib), requiring no licensing fees or specialized hardware.",
    "operational": "The user interface is designed to be intuitive, making it operationally feasible for users with basic knowledge of physics and computing to operate the simulator without extensive training."
  },
  "user_requirements": "Users need the ability to define simulation parameters such as magnetic field strength, detector layer radii, hit resolution, and particle properties. They require a mechanism to execute the simulation, visualize the resulting particle tracks in 3D, and access the raw output data for external processing.",
  "analysis_and_design": "The system architecture is divided into three main components: Configuration Management, Simulation Engine, and Graphical User Interface. The Simulation Engine generates particles with random properties (pT, eta, phi) and uses helical equations to determine intersections with detector layers. The GUI communicates with the Simulation Engine, reading the YAML configuration and updating it based on user input, and subsequently uses Matplotlib to render the 3D output of the recorded hits and tracks.",
  "input_output_screens": "The input screen consists of a Tkinter-based configuration panel where users can enter values for magnetic field strength, detector radii, hit resolution, and event generation ranges. The output screen features a Matplotlib 3D canvas displaying wireframe detector layers and colored scatter plots/lines representing particle hits and tracks. (No images available in repository).",
  "test_procedures": "Testing involves verifying the generation of valid YAML configurations, ensuring the mathematical correctness of helical track intersections with cylinders, validating that the generated CSV files contain the correct number of events and hits, and confirming that the GUI updates without crashing during visualization.",
  "implementation": "The implementation relies on modular Python scripts: 'particle.py' for particle generation, 'simulation.py' for the core tracking logic and CSV writing, 'config.py' for YAML parsing, and 'gui.py' for the Tkinter frontend. The main execution can be triggered via 'gui.py' or 'run_simulation.py' for headless operation.",
  "sample_code": "def generate_initial_particle(config):\\n    particle_type = np.random.choice(list(config['particle_types'].keys()))\\n    charge = config['particle_types'][particle_type]\\n    pt = np.random.uniform(*config['pt_range_gev'])\\n    eta = np.random.uniform(*config['eta_range'])\\n    phi = np.random.uniform(0, 2 * math.pi)\\n    px = pt * math.cos(phi)\\n    py = pt * math.sin(phi)\\n    theta = 2 * math.atan(math.exp(-eta))\\n    pz = pt / math.tan(theta)\\n    return {'type': particle_type, 'charge': charge, 'px': px, 'py': py, 'pz': pz, 'pt': pt}",
  "limitations": "The simulator currently assumes a perfectly uniform magnetic field along the z-axis and perfectly cylindrical, continuous detector layers without gaps or material interactions (like multiple scattering or energy loss). Neutral particles are ignored.",
  "future_scope": "Future enhancements could include implementing material interactions (multiple Coulomb scattering, energy loss), modeling non-uniform magnetic fields, simulating realistic detector geometries with gaps and specific sensor types, and supporting secondary particle generation (decays).",
  "conclusion": "The Particle Detector Simulator successfully provides a lightweight, accessible tool for modeling and visualizing particle tracks in a magnetic field. It bridges the gap between complex high-energy physics software and educational needs, offering an intuitive interface and structured data outputs suitable for algorithmic testing and demonstration.",
  "references": [
    "Python Documentation: https://docs.python.org/",
    "Matplotlib Documentation: https://matplotlib.org/",
    "NumPy Documentation: https://numpy.org/",
    "Tkinter Documentation: https://docs.python.org/3/library/tkinter.html"
  ]
}"""

data = json.loads(json_data)
doc = Document()

def add_justified_paragraph(text):
    p = doc.add_paragraph(text)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p

# TITLE
title = doc.add_heading(data["project_title"], level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# ABSTRACT
doc.add_heading("ABSTRACT", level=1)
add_justified_paragraph(data["abstract"])

# 1. INTRODUCTION
doc.add_heading("1 INTRODUCTION", level=1)
add_justified_paragraph(data["introduction"])

doc.add_heading("1.1 EXISTING SYSTEM, PROPOSED SYSTEM AND NEED AND OBJECTIVE OF SYSTEM", level=2)
doc.add_heading("Existing System", level=3)
add_justified_paragraph(data["existing_system"])
doc.add_heading("Proposed System", level=3)
add_justified_paragraph(data["proposed_system"])
doc.add_heading("Objectives", level=3)
add_justified_paragraph(data["objectives"])

doc.add_heading("1.2 SCOPE OF WORK", level=2)
add_justified_paragraph(data["scope_of_work"])

doc.add_heading("1.3 OPERATING ENVIRONMENT – HARDWARE AND SOFTWARE", level=2)
add_justified_paragraph("Hardware: " + data["operating_environment"]["hardware"])
add_justified_paragraph("Software: " + data["operating_environment"]["software"])

doc.add_heading("1.4 DESCRIPTION OF TECHNOLOGY USED", level=2)
add_justified_paragraph(data["technology_used"])

# 2. PROPOSED SYSTEM
doc.add_heading("2 PROPOSED SYSTEM", level=1)

doc.add_heading("2.1 FEASIBILITY STUDY", level=2)
doc.add_heading("Technical Feasibility", level=3)
add_justified_paragraph(data["feasibility_study"]["technical"])
doc.add_heading("Economic Feasibility", level=3)
add_justified_paragraph(data["feasibility_study"]["economic"])
doc.add_heading("Operational Feasibility", level=3)
add_justified_paragraph(data["feasibility_study"]["operational"])

doc.add_heading("2.2 USER REQUIREMENTS", level=2)
add_justified_paragraph(data["user_requirements"])

# 3. ANALYSIS AND DESIGN
doc.add_heading("3 ANALYSIS AND DESIGN", level=1)
add_justified_paragraph(data["analysis_and_design"])

# 4. INPUT AND OUTPUT SCREENS
doc.add_heading("4 INPUT AND OUTPUT SCREENS", level=1)
add_justified_paragraph(data["input_output_screens"])

# 5. TEST PROCEDURES AND IMPLEMENTATION
doc.add_heading("5 TEST PROCEDURES AND IMPLEMENTATION", level=1)
doc.add_heading("Test Procedures", level=2)
add_justified_paragraph(data["test_procedures"])
doc.add_heading("Implementation", level=2)
add_justified_paragraph(data["implementation"])

# 6. SAMPLE CODE
doc.add_heading("6 SAMPLE CODE", level=1)
p = doc.add_paragraph(data["sample_code"])
for run in p.runs:
    run.font.name = 'Courier New'

# 7. LIMITATIONS
doc.add_heading("7 LIMITATIONS", level=1)
add_justified_paragraph(data["limitations"])

# 8. FUTURE SCOPE
doc.add_heading("8 FUTURE SCOPE", level=1)
add_justified_paragraph(data["future_scope"])

# 9. CONCLUSION
doc.add_heading("9 CONCLUSION", level=1)
add_justified_paragraph(data["conclusion"])

# 10. REFERENCES
doc.add_heading("10 REFERENCES", level=1)
for ref in data["references"]:
    add_justified_paragraph(f"- {ref}")

doc.save("Project_Report.docx")
