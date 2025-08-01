#!/usr/bin/env python3
"""
Test script to verify all dependencies are working correctly.
"""

def test_imports():
    """Test that all required packages can be imported."""
    try:
        import numpy as np
        print("✅ NumPy imported successfully")
        
        import matplotlib.pyplot as plt
        print("✅ Matplotlib imported successfully")
        
        import plotly.graph_objects as go
        import plotly.express as px
        print("✅ Plotly imported successfully")
        
        import pandas as pd
        print("✅ Pandas imported successfully")
        
        import ipywidgets as widgets
        print("✅ IPyWidgets imported successfully")
        
        import sympy
        print("✅ SymPy imported successfully")
        
        # Test our custom module
        from foot_surgery_calculator import (
            MetatarsalParameters, 
            OsteotomyResults, 
            calculate_osteotomy_parameters
        )
        print("✅ Custom foot surgery calculator module imported successfully")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_calculations():
    """Test that calculations work correctly."""
    try:
        from foot_surgery_calculator import (
            MetatarsalParameters, 
            calculate_osteotomy_parameters
        )
        
        # Test with sample data
        params = MetatarsalParameters(
            length=60.0,
            proximal_diameter=12.0,
            distal_diameter=8.0,
            current_rotation=15.0,
            angle_to_second=25.0
        )
        
        results = calculate_osteotomy_parameters(params, target_angle_to_second=10.0)
        
        # Verify results are reasonable
        assert 0 < results.cut_distance_from_proximal < params.length
        assert -45 <= results.cut_angle <= 45
        assert -30 <= results.required_rotation <= 30
        assert 0 <= results.confidence_score <= 1
        
        print("✅ Calculations working correctly")
        return True
        
    except Exception as e:
        print(f"❌ Calculation error: {e}")
        return False

def test_visualization():
    """Test that visualization libraries work."""
    try:
        import matplotlib.pyplot as plt
        import numpy as np
        
        # Create a simple plot
        x = np.linspace(0, 10, 100)
        y = np.sin(x)
        plt.figure(figsize=(6, 4))
        plt.plot(x, y)
        plt.title("Test Plot")
        plt.close()  # Close to avoid displaying
        
        print("✅ Matplotlib visualization working")
        return True
        
    except Exception as e:
        print(f"❌ Visualization error: {e}")
        return False

def main():
    """Run all tests."""
    print("Testing Foot Surgery Calculator Setup")
    print("=" * 40)
    
    tests = [
        ("Import Test", test_imports),
        ("Calculation Test", test_calculations),
        ("Visualization Test", test_visualization)
    ]
    
    all_passed = True
    for test_name, test_func in tests:
        print(f"\nRunning {test_name}...")
        if test_func():
            print(f"✅ {test_name} PASSED")
        else:
            print(f"❌ {test_name} FAILED")
            all_passed = False
    
    print("\n" + "=" * 40)
    if all_passed:
        print("🎉 ALL TESTS PASSED! System is ready to use.")
        print("\nNext steps:")
        print("1. Run: jupyter notebook")
        print("2. Open: Foot_Surgery_Osteotomy_Calculator.ipynb")
        print("3. Run all cells to start the interactive interface")
    else:
        print("❌ Some tests failed. Please check the error messages above.")
    
    return all_passed

if __name__ == "__main__":
    main() 