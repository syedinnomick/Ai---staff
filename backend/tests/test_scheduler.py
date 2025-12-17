# backend/tests/test_scheduler.py
from backend.services.scheduler import generate_schedule


staff_list = ["Alice", "Bob", "Charlie"]
shift_types = ["Day", "Night"]
days = 5

result = generate_schedule(staff_list, shift_types, days)
print("Generated Schedule:")
print(result)
