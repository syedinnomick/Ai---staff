from ortools.sat.python import cp_model

last_generated_schedule = []  # Stores latest result

def generate_schedule(staff_list, shift_types, days):
    model = cp_model.CpModel()
    num_staff = len(staff_list)
    num_shifts = len(shift_types)

    assigned = {}
    for s in range(num_staff):
        for d in range(days):
            for t in range(num_shifts):
                assigned[(s, d, t)] = model.NewBoolVar(f'assigned_s{s}_d{d}_t{t}')

    for s in range(num_staff):
        for d in range(days):
            model.Add(sum(assigned[(s, d, t)] for t in range(num_shifts)) <= 1)

    for d in range(days):
        for t in range(num_shifts):
            model.AddExactlyOne(assigned[(s, d, t)] for s in range(num_staff))

    night_shift_index = shift_types.index("Night")
    for s in range(num_staff):
        for d in range(days - 1):
            model.AddBoolOr([
                assigned[(s, d, night_shift_index)].Not(),
                assigned[(s, d + 1, night_shift_index)].Not()
            ])

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    result = []
    if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        for d in range(days):
            for t in range(num_shifts):
                for s in range(num_staff):
                    if solver.Value(assigned[(s, d, t)]) == 1:
                        result.append({
                            "day": d + 1,
                            "shift": shift_types[t],
                            "staff": staff_list[s]
                        })

    # Save generated schedule
    last_generated_schedule.clear()
    last_generated_schedule.extend(result)

    return result
