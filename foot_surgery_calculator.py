"""
Foot Surgery Calculator Module
=============================

This module provides mathematical functions for calculating osteotomy parameters
for foot surgery tooling design.

Key Functions:
- calculate_osteotomy_parameters: Main calculation function
- validate_inputs: Input validation
- calculate_cut_angle: Determine optimal cut angle
- calculate_rotation_after_cut: Calculate required post-cut rotation
"""

import numpy as np
import math
from typing import Tuple, Dict, Optional
from dataclasses import dataclass


@dataclass
class MetatarsalParameters:
    """Data class for metatarsal bone parameters."""
    length: float  # Length of the first metatarsal in mm
    proximal_diameter: float  # Diameter at proximal end in mm
    distal_diameter: float  # Diameter at distal end in mm
    current_rotation: float  # Current rotation about long axis in degrees
    angle_to_second: float  # Angle between 1st and 2nd metatarsal in degrees


@dataclass
class OsteotomyResults:
    """Data class for osteotomy calculation results."""
    cut_distance_from_proximal: float  # Distance from proximal end in mm
    cut_angle: float  # Cut angle in degrees
    required_rotation: float  # Required rotation after cut in degrees
    confidence_score: float  # Confidence in calculation (0-1)


def validate_inputs(metatarsal_params: MetatarsalParameters) -> bool:
    """
    Validate input parameters for physical feasibility.
    
    Args:
        metatarsal_params: MetatarsalParameters object
        
    Returns:
        bool: True if inputs are valid
    """
    if metatarsal_params.length <= 0:
        raise ValueError("Metatarsal length must be positive")
    
    if not (0 <= metatarsal_params.current_rotation <= 360):
        raise ValueError("Rotation must be between 0 and 360 degrees")
    
    if not (0 <= metatarsal_params.angle_to_second <= 180):
        raise ValueError("Angle to second metatarsal must be between 0 and 180 degrees")
    
    if metatarsal_params.proximal_diameter <= 0 or metatarsal_params.distal_diameter <= 0:
        raise ValueError("Metatarsal diameters must be positive")
    
    return True


def calculate_cut_angle(metatarsal_params: MetatarsalParameters, 
                       target_angle_to_second: float = 10.0) -> float:
    """
    Calculate the optimal cut angle for the osteotomy.
    
    Args:
        metatarsal_params: MetatarsalParameters object
        target_angle_to_second: Target angle between 1st and 2nd metatarsal (default 10°)
        
    Returns:
        float: Cut angle in degrees
    """
    # Convert to radians
    current_angle_rad = np.radians(metatarsal_params.angle_to_second)
    target_angle_rad = np.radians(target_angle_to_second)
    
    # Calculate the angle correction needed
    angle_correction = current_angle_rad - target_angle_rad
    
    # The cut angle is related to the angle correction
    # This is a simplified model - in practice, this would be more complex
    cut_angle = np.degrees(angle_correction) * 0.5  # Simplified relationship
    
    # Constrain to reasonable surgical limits
    cut_angle = np.clip(cut_angle, -45, 45)
    
    return cut_angle


def calculate_cut_distance(metatarsal_params: MetatarsalParameters, 
                          cut_angle: float) -> float:
    """
    Calculate the optimal distance from proximal end for the cut.
    
    Args:
        metatarsal_params: MetatarsalParameters object
        cut_angle: Calculated cut angle in degrees
        
    Returns:
        float: Distance from proximal end in mm
    """
    # Base distance is typically 1/3 to 1/2 of the metatarsal length
    base_distance = metatarsal_params.length * 0.4
    
    # Adjust based on cut angle (steeper cuts may need different positioning)
    angle_factor = 1 + (abs(cut_angle) / 90.0) * 0.1
    
    cut_distance = base_distance * angle_factor
    
    # Ensure cut is within reasonable bounds
    min_distance = metatarsal_params.length * 0.2
    max_distance = metatarsal_params.length * 0.7
    
    return np.clip(cut_distance, min_distance, max_distance)


def calculate_rotation_after_cut(metatarsal_params: MetatarsalParameters,
                                cut_angle: float,
                                target_angle_to_second: float = 10.0) -> float:
    """
    Calculate the required rotation after the cut is made.
    
    Args:
        metatarsal_params: MetatarsalParameters object
        cut_angle: Calculated cut angle in degrees
        target_angle_to_second: Target angle between 1st and 2nd metatarsal
        
    Returns:
        float: Required rotation in degrees
    """
    # Calculate the angular correction needed
    current_angle = metatarsal_params.angle_to_second
    angle_correction = current_angle - target_angle_to_second
    
    # The rotation needed is related to the angle correction and cut angle
    # This is a simplified model
    rotation_needed = angle_correction * 0.8  # Simplified relationship
    
    # Constrain to reasonable surgical limits
    rotation_needed = np.clip(rotation_needed, -30, 30)
    
    return rotation_needed


def calculate_confidence_score(metatarsal_params: MetatarsalParameters,
                             results: OsteotomyResults) -> float:
    """
    Calculate a confidence score for the calculation results.
    
    Args:
        metatarsal_params: MetatarsalParameters object
        results: OsteotomyResults object
        
    Returns:
        float: Confidence score between 0 and 1
    """
    confidence = 1.0
    
    # Penalize extreme values
    if abs(results.cut_angle) > 30:
        confidence *= 0.8
    
    if abs(results.required_rotation) > 20:
        confidence *= 0.8
    
    # Penalize cuts too close to ends
    cut_ratio = results.cut_distance_from_proximal / metatarsal_params.length
    if cut_ratio < 0.25 or cut_ratio > 0.6:
        confidence *= 0.9
    
    return max(0.0, min(1.0, confidence))


def calculate_osteotomy_parameters(metatarsal_params: MetatarsalParameters,
                                 target_angle_to_second: float = 10.0) -> OsteotomyResults:
    """
    Main function to calculate all osteotomy parameters.
    
    Args:
        metatarsal_params: MetatarsalParameters object
        target_angle_to_second: Target angle between 1st and 2nd metatarsal (default 10°)
        
    Returns:
        OsteotomyResults: Complete calculation results
    """
    # Validate inputs
    validate_inputs(metatarsal_params)
    
    # Calculate cut angle
    cut_angle = calculate_cut_angle(metatarsal_params, target_angle_to_second)
    
    # Calculate cut distance
    cut_distance = calculate_cut_distance(metatarsal_params, cut_angle)
    
    # Calculate required rotation
    required_rotation = calculate_rotation_after_cut(metatarsal_params, cut_angle, target_angle_to_second)
    
    # Create results object
    results = OsteotomyResults(
        cut_distance_from_proximal=cut_distance,
        cut_angle=cut_angle,
        required_rotation=required_rotation,
        confidence_score=0.0  # Will be calculated below
    )
    
    # Calculate confidence score
    results.confidence_score = calculate_confidence_score(metatarsal_params, results)
    
    return results


def print_results_summary(metatarsal_params: MetatarsalParameters, 
                         results: OsteotomyResults) -> None:
    """
    Print a formatted summary of the calculation results.
    
    Args:
        metatarsal_params: MetatarsalParameters object
        results: OsteotomyResults object
    """
    print("=" * 60)
    print("FOOT SURGERY OSTEOTOMY CALCULATOR RESULTS")
    print("=" * 60)
    print(f"Metatarsal Length: {metatarsal_params.length:.1f} mm")
    print(f"Current Rotation: {metatarsal_params.current_rotation:.1f}°")
    print(f"Angle to 2nd Metatarsal: {metatarsal_params.angle_to_second:.1f}°")
    print("-" * 60)
    print(f"Cut Distance from Proximal: {results.cut_distance_from_proximal:.1f} mm")
    print(f"Cut Angle: {results.cut_angle:.1f}°")
    print(f"Required Rotation After Cut: {results.required_rotation:.1f}°")
    print(f"Confidence Score: {results.confidence_score:.2f}")
    print("=" * 60)


# Example usage function
def run_example_calculation():
    """Run an example calculation with sample data."""
    # Sample metatarsal parameters (typical values)
    sample_params = MetatarsalParameters(
        length=60.0,  # 60mm typical first metatarsal length
        proximal_diameter=12.0,  # 12mm proximal diameter
        distal_diameter=8.0,  # 8mm distal diameter
        current_rotation=15.0,  # 15° current rotation
        angle_to_second=25.0  # 25° angle to second metatarsal
    )
    
    # Calculate osteotomy parameters
    results = calculate_osteotomy_parameters(sample_params, target_angle_to_second=10.0)
    
    # Print results
    print_results_summary(sample_params, results)
    
    return sample_params, results


if __name__ == "__main__":
    run_example_calculation() 