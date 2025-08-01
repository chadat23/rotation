# Foot Surgery Osteotomy Calculator

## Overview

This project provides an interactive Jupyter notebook-based tool for calculating osteotomy parameters for foot surgery tooling design. The system helps mechanical engineers and surgeons determine optimal cut locations, angles, and post-cut rotations for metatarsal osteotomies.

## Key Features

- **Interactive Parameter Input**: Real-time adjustment of metatarsal dimensions and angles
- **3D Visualization**: Visual representation of the metatarsal with cut location
- **Sensitivity Analysis**: Explore how different parameters affect results
- **Tooling Recommendations**: Automated suggestions for surgical tool design
- **Export Functionality**: Save results for documentation and sharing

## Input Parameters

- **Metatarsal Length**: Length of the first metatarsal bone (mm)
- **Proximal Diameter**: Diameter at the proximal end (mm)
- **Distal Diameter**: Diameter at the distal end (mm)
- **Current Rotation**: Current rotation about the long axis (degrees)
- **Angle to 2nd Metatarsal**: Angle between 1st and 2nd metatarsal (degrees)
- **Target Angle**: Desired angle between 1st and 2nd metatarsal (degrees)

## Output Parameters

- **Cut Distance from Proximal**: Distance from proximal end for cut placement (mm)
- **Cut Angle**: Optimal angle for the osteotomy cut (degrees)
- **Required Rotation**: Post-cut rotation needed (degrees)
- **Confidence Score**: Reliability indicator (0-1)

## Installation

1. **Activate Virtual Environment**:
   ```bash
   source venv/bin/activate  # On Linux/Mac
   # or
   venv\Scripts\activate     # On Windows
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch Jupyter Notebook**:
   ```bash
   jupyter notebook
   ```

4. **Open the Calculator**:
   - Navigate to `Foot_Surgery_Osteotomy_Calculator.ipynb`
   - Run all cells to start the interactive interface

## Usage Instructions

### Basic Usage

1. **Start the Notebook**: Open `Foot_Surgery_Osteotomy_Calculator.ipynb`
2. **Adjust Parameters**: Use the sliders to set your input parameters
3. **View Results**: Results update automatically as you change parameters
4. **Analyze Visualizations**: Examine the 3D metatarsal visualization
5. **Review Recommendations**: Check the tooling design recommendations
6. **Export Results**: Save your calculations for documentation

### Advanced Features

- **Sensitivity Analysis**: Explore parameter effects on results
- **3D Visualization**: Interactive 3D model of the metatarsal
- **Confidence Scoring**: Understand calculation reliability
- **Tooling Recommendations**: Get automated design suggestions

## Mathematical Model

The current model uses simplified biomechanical relationships:

### Cut Angle Calculation
```
cut_angle = (current_angle - target_angle) * 0.5
```

### Cut Distance Calculation
```
base_distance = metatarsal_length * 0.4
angle_factor = 1 + (|cut_angle| / 90°) * 0.1
cut_distance = base_distance * angle_factor
```

### Rotation Calculation
```
rotation_needed = (current_angle - target_angle) * 0.8
```

## Model Limitations

1. **Simplified Geometry**: Assumes cylindrical metatarsal shape
2. **Linear Relationships**: Uses simplified mathematical relationships
3. **No Soft Tissue Effects**: Doesn't account for ligament constraints
4. **Static Analysis**: Doesn't consider dynamic loading

## Future Improvements

1. **3D Bone Geometry**: Incorporate actual bone shape from CT scans
2. **Finite Element Analysis**: Add stress/strain calculations
3. **Soft Tissue Modeling**: Include ligament and tendon constraints
4. **Clinical Validation**: Compare with actual surgical outcomes
5. **Machine Learning**: Train on historical surgical data

## File Structure

```
rotation/
├── venv/                                    # Virtual environment
├── requirements.txt                         # Python dependencies
├── foot_surgery_calculator.py              # Core calculation module
├── Foot_Surgery_Osteotomy_Calculator.ipynb # Main interactive notebook
└── README.md                               # This file
```

## Contributing

To contribute to this project:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/new-feature`
3. **Make your changes**
4. **Test thoroughly**: Run the notebook and verify calculations
5. **Submit a pull request**

## Clinical Disclaimer

⚠️ **IMPORTANT**: This tool is for educational and research purposes only. All surgical decisions should be made by qualified medical professionals based on comprehensive clinical evaluation. The mathematical model is simplified and requires clinical validation.

## Support

For questions or issues:

1. Check the notebook documentation
2. Review the mathematical model in `foot_surgery_calculator.py`
3. Consult with biomechanical engineering experts
4. Validate results with clinical data

## License

This project is for research and educational purposes. Please ensure compliance with relevant medical device regulations if used in clinical applications.

---

**Developed for Mechanical Engineering and Surgical Planning Collaboration** 