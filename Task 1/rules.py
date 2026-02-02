def rule_based_program_selection(text):
    text = text.lower()

    if any(word in text for word in ["confused", "not sure", "communication", "confidence", "learning", "guidance"]):
        return "Leadership Essentials Program"

    if any(word in text for word in ["strategy", "board", "governance", "advisory"]):
        return "100 Board Members Program"

    if any(word in text for word in ["scale", "business growth", "decision making", "ownership", "lead"]):
        return "C-Suite League – Master of Business Warfare"

    return "Leadership Essentials Program"
