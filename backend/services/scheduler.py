# services/scheduler.py
from ortools.sat.python import cp_model

def generate_schedule(staff_list, shift_types, days):
    model = cp_model.CpModel()
    num_staff = len(staff_list)
    num_shifts = len(shift_types)

    # Binary variable: assigned[staff][day][shift] == 1 if assigned
    assigned = {}
    for s in range(num_staff):
        for d in range(days):
            for t in range(num_shifts):
                assigned[(s, d, t)] = model.NewBoolVar(f'assigned_s{s}_d{d}_t{t}')

    # Constraint: One shift per day per staff
    for s in range(num_staff):
        for d in range(days):
            model.Add(sum(assigned[(s, d, t)] for t in range(num_shifts)) <= 1)

    # Constraint: One staff per shift per day
    for d in range(days):
        for t in range(num_shifts):
            model.AddExactlyOne(assigned[(s, d, t)] for s in range(num_staff))

    # ❗ Constraint: No consecutive night shifts
    night_shift_index = shift_types.index("Night")
    for s in range(num_staff):
        for d in range(days - 1):
            model.AddBoolOr([
                assigned[(s, d, night_shift_index)].Not(),
                assigned[(s, d + 1, night_shift_index)].Not()
            ])

    # Solve model
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    result = []
    if status == cp_model.FEASIBLE or status == cp_model.OPTIMAL:
        for d in range(days):
            for t in range(num_shifts):
                for s in range(num_staff):
                    if solver.Value(assigned[(s, d, t)]) == 1:
                        result.append({
                            "day": d + 1,
                            "shift": shift_types[t],
                            "staff": staff_list[s]
                        })
    return result
