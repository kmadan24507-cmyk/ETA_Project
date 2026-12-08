def analyze_problem(problem_text):
    """Return a suggested category and possible actions from keywords."""
    text = problem_text.lower()

    if "garbage" in text or "waste" in text or "trash" in text:
        return "Garbage", [
            "Arrange regular garbage collection.",
            "Place waste bins in suitable public areas.",
            "Conduct a community cleanliness awareness drive.",
        ]

    if "water" in text or "leakage" in text or "shortage" in text:
        return "Water", [
            "Inform the local water department.",
            "Repair damaged pipelines and leaking taps.",
            "Encourage people to avoid water wastage.",
        ]

    if "road" in text or "pothole" in text or "street" in text:
        return "Road", [
            "Report the damaged road to the local authority.",
            "Place warning signs near dangerous areas.",
            "Request repair and regular road inspection.",
        ]

    if "light" in text or "electricity" in text or "power" in text:
        return "Electricity", [
            "Inform the electricity department.",
            "Repair or replace faulty streetlights.",
            "Request regular maintenance checks.",
        ]

    if "pollution" in text or "smoke" in text or "air" in text:
        return "Pollution", [
            "Report the source of pollution to the relevant authority.",
            "Encourage cleaner transport and waste practices.",
            "Organise an environmental awareness programme.",
        ]

    return "Other", [
        "Identify the main cause of the problem.",
        "Collect suggestions from community members.",
        "Contact the relevant local authority.",
    ]
