
def analyze_problem(problem):

    problem = problem.lower()

    category = "General"

    solutions = []

    if "garbage" in problem or "waste" in problem or "dustbin" in problem:

        category = "Garbage"

        solutions = [
            "Place dustbins in important public areas.",
            "Arrange regular garbage collection.",
            "Create awareness about keeping the area clean."
        ]

    elif "water" in problem or "leakage" in problem:

        category = "Water"

        solutions = [
            "Inform the local water department.",
            "Repair damaged water pipes.",
            "Avoid wasting clean water."
        ]

    elif "road" in problem or "pothole" in problem:

        category = "Road"

        solutions = [
            "Report damaged roads to local authorities.",
            "Repair potholes to prevent accidents.",
            "Place warning signs near damaged roads."
        ]

    elif "electricity" in problem or "street light" in problem:

        category = "Electricity"

        solutions = [
            "Inform the electricity department.",
            "Repair damaged street lights.",
            "Check electrical connections for safety."
        ]

    elif "pollution" in problem or "smoke" in problem:

        category = "Pollution"

        solutions = [
            "Reduce activities that create pollution.",
            "Plant more trees in the area.",
            "Create awareness about environmental protection."
        ]

    else:

        solutions = [
            "Inform the concerned local department.",
            "Discuss the problem with community members.",
            "Work together to find a suitable solution."
        ]

    return category, solutions
