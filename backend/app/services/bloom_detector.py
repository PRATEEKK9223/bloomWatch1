import numpy as np
from scipy import signal
from datetime import datetime, timedelta
from typing import Dict, List, Any

class BloomDetector:
    def __init__(self):
        self.bloom_threshold = 0.15  # NDVI increase threshold
        self.min_ndvi = 0.3  # Minimum NDVI for vegetation
        self.smoothing_window = 7  # Days for smoothing
        
    def detect_bloom(self, ndvi_data: List[float], dates: List[str]) -> Dict[str, Any]:
        """
        Detect bloom events from NDVI time series data
        """
        try:
            # Convert to numpy array
            ndvi_array = np.array(ndvi_data)
            
            # Smooth the data
            smoothed_ndvi = self._smooth_data(ndvi_array)
            
            # Calculate rate of change
            rate_of_change = np.gradient(smoothed_ndvi)
            
            # Find potential bloom events
            bloom_events = self._find_bloom_events(smoothed_ndvi, rate_of_change, dates)
            
            # Determine current status
            current_status = self._get_current_status(smoothed_ndvi, rate_of_change, bloom_events)
            
            return {
                "status": current_status["status"],
                "confidence": current_status["confidence"],
                "bloom_start": current_status.get("bloom_start"),
                "bloom_events": bloom_events,
                "smoothed_ndvi": smoothed_ndvi.tolist(),
                "rate_of_change": rate_of_change.tolist()
            }
            
        except Exception as e:
            return {
                "status": "unknown",
                "confidence": 0.0,
                "error": str(e)
            }
    
    def _smooth_data(self, data: np.ndarray) -> np.ndarray:
        """Apply smoothing to reduce noise"""
        window_size = min(self.smoothing_window, len(data))
        if window_size % 2 == 0:
            window_size -= 1
            
        if window_size > 1:
            return signal.savgol_filter(data, window_size, 2)
        return data
    
    def _find_bloom_events(self, smoothed_ndvi: np.ndarray, rate_of_change: np.ndarray, dates: List[str]) -> List[Dict]:
        """Find all bloom events in the time series"""
        events = []
        in_bloom = False
        bloom_start_idx = -1
        
        for i in range(1, len(smoothed_ndvi)):
            # Conditions for bloom start
            if (not in_bloom and 
                smoothed_ndvi[i] > self.min_ndvi and
                rate_of_change[i] > self.bloom_threshold and
                smoothed_ndvi[i] > smoothed_ndvi[i-1] + self.bloom_threshold):
                
                in_bloom = True
                bloom_start_idx = i
                
            # Conditions for bloom end
            elif (in_bloom and 
                  (rate_of_change[i] < 0 or smoothed_ndvi[i] < smoothed_ndvi[i-1])):
                
                in_bloom = False
                if bloom_start_idx != -1:
                    events.append({
                        "start_date": dates[bloom_start_idx],
                        "end_date": dates[i],
                        "peak_ndvi": float(np.max(smoothed_ndvi[bloom_start_idx:i])),
                        "duration_days": i - bloom_start_idx
                    })
        
        return events
    
    def _get_current_status(self, smoothed_ndvi: np.ndarray, rate_of_change: np.ndarray, bloom_events: List[Dict]) -> Dict:
        """Determine current bloom status"""
        current_ndvi = smoothed_ndvi[-1]
        current_roc = rate_of_change[-1]
        
        # Check if currently in a bloom event
        if bloom_events:
            latest_event = bloom_events[-1]
            # Simple check if we're within the latest bloom period
            if current_roc > 0 and current_ndvi > self.min_ndvi:
                return {
                    "status": "blooming",
                    "confidence": min(0.9, current_roc * 10),
                    "bloom_start": latest_event["start_date"]
                }
        
        # Classification based on current conditions
        if current_ndvi < self.min_ndvi:
            return {"status": "no_vegetation", "confidence": 0.9}
        elif current_roc > self.bloom_threshold:
            return {"status": "pre_bloom", "confidence": 0.7}
        elif current_roc < -self.bloom_threshold:
            return {"status": "senescence", "confidence": 0.8}
        else:
            return {"status": "stable", "confidence": 0.6}