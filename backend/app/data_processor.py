import numpy as np
from datetime import datetime, timedelta
import random
from typing import Tuple, List

class DataProcessor:
    def __init__(self):
        self.seasonal_patterns = {
            "spring": {"base": 0.3, "amplitude": 0.4, "peak_day": 105},
            "summer": {"base": 0.4, "amplitude": 0.3, "peak_day": 195},
            "fall": {"base": 0.2, "amplitude": 0.2, "peak_day": 285},
            "winter": {"base": 0.1, "amplitude": 0.1, "peak_day": 15}
        }
    
    def generate_mock_ndvi_data(self, days: int = 365) -> Tuple[List[str], List[float]]:
        """
        Generate realistic mock NDVI data for demonstration
        """
        dates = []
        ndvi_data = []
        
        base_date = datetime.now() - timedelta(days=days)
        
        for i in range(days):
            current_date = base_date + timedelta(days=i)
            dates.append(current_date.strftime("%Y-%m-%d"))
            
            # Generate seasonal NDVI pattern with some noise
            day_of_year = current_date.timetuple().tm_yday
            ndvi = self._calculate_seasonal_ndvi(day_of_year)
            
            # Add some random noise
            ndvi += random.uniform(-0.05, 0.05)
            ndvi = max(0.0, min(1.0, ndvi))  # Clamp between 0 and 1
            
            ndvi_data.append(ndvi)
        
        return dates, ndvi_data
    
    def _calculate_seasonal_ndvi(self, day_of_year: int) -> float:
        """Calculate seasonal NDVI value"""
        # Simple sinusoidal model for seasonal variation
        base_ndvi = 0.3
        amplitude = 0.4
        phase_shift = 105  # Peak around April 15
        
        # Main seasonal pattern
        seasonal = base_ndvi + amplitude * np.sin(2 * np.pi * (day_of_year - phase_shift) / 365)
        
        # Add a spring bloom effect (approx. day-of-year 75-135 -> Mar to May)
        if 75 <= day_of_year <= 135:
            bloom_effect = 0.2 * np.exp(-((day_of_year - 105) / 20) ** 2)
            seasonal += bloom_effect
        
        return seasonal
    
    def simulate_real_time_data(self, base_ndvi: float = 0.5) -> float:
        """Simulate real-time NDVI data point"""
        # Add some realistic variation
        variation = random.uniform(-0.02, 0.02)
        return max(0.0, min(1.0, base_ndvi + variation))