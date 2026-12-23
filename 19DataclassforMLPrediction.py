# Requirements:
# 1. Import dataclass from dataclasses.
# 2. Create a PredictionResult dataclass.
# 3. Define the four attributes above.
# 4. Create two prediction objects.
# 5. Print each object.
# 6. Access individual attributes, such as result.confidence.

from dataclasses import dataclass



@dataclass
class PredictionResult():
    model_name :str ="RandomForest"
    prediction:int =	1
    confidence:float =0.95
    status: str= "Success"

obj1 = PredictionResult()
print(obj1)

obj2 = PredictionResult(
    model_name="XGBoost",
    prediction=0,
    confidence=0.87
)

print(obj2)