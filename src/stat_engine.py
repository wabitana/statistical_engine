import math
from typing import List, Union, Tuple, Any

class StatEngine:
    def __init__(self, raw_data: List[Any]):
        self.data = self._clean_data(raw_data)
        self.n = len(self.data)

    def _clean_data(self, data: List[Any]) -> List[float]:
        """Cleans data by dropping Nones, casting to float, and raising TypeErrors for invalid data."""
        cleaned = []
        if not data:
            raise ValueError("Data array is empty. Cannot perform statistical operations.")
            
        for item in data:
            if item is None:
                continue # Drop missing values
            try:
                cleaned.append(float(item))
            except (ValueError, TypeError):
                raise TypeError(f"Invalid data type encountered: '{item}' of type {type(item)}. Must be numeric.")
        
        if not cleaned:
            raise ValueError("Data array is empty after cleaning. Cannot perform statistical operations.")
            
        return cleaned

    def get_mean(self) -> float:
        return sum(self.data) / self.n

    def get_median(self) -> float:
        sorted_data = sorted(self.data)
        mid = self.n // 2
        
        # Even constraint
        if self.n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2.0
        # Odd constraint
        else:
            return sorted_data[mid]

    def get_mode(self) -> Union[List[float], str]:
        frequencies = {}
        for val in self.data:
            frequencies[val] = frequencies.get(val, 0) + 1
            
        max_freq = max(frequencies.values())
        
        if max_freq == 1:
            return "All values are unique"
            
        modes = [k for k, v in frequencies.items() if v == max_freq]
        return modes

    def get_variance(self, is_sample: bool = True) -> float:
        if is_sample and self.n < 2:
            raise ValueError("Sample variance requires at least 2 data points.")
            
        mean = self.get_mean()
        sq_deviations = [(x - mean) ** 2 for x in self.data]
        sum_sq_devs = sum(sq_deviations)
        
        # Bessel's correction for sample variance
        denominator = (self.n - 1) if is_sample else self.n
        return sum_sq_devs / denominator

    def get_standard_deviation(self, is_sample: bool = True) -> float:
        return math.sqrt(self.get_variance(is_sample))

    def get_outliers(self, threshold: float = 2.0) -> List[float]:
        mean = self.get_mean()
        std_dev = self.get_standard_deviation(is_sample=True) # Usually use sample for outliers
        
        outliers = [x for x in self.data if abs(x - mean) > (threshold * std_dev)]
        return outliers