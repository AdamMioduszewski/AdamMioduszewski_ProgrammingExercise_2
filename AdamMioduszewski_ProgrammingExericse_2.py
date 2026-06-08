def calculate_spam_score(email_message):
    """
    Calculates the spam score and identifies spam keywords found.
    """
    
    spam_keywords = [
        "free",
        "act now",
        "limited time",
        "guaranteed",
        "winner",
        "cash bonus",
        "no obligation",
        "risk free",
        "buy now",
        "click here",
        "congratulations",
        "exclusive offer",
        "earn extra cash",
        "make money",
        "double your income",
        "financial freedom",
        "cheap",
        "discount",
        "best price",
        "prize",
        "money back",
        "instant",
        "offer",
        "sale",
        "amazing",
        "apply now",
        "attention",
        "opportunity",
        "free trial",
        "no credit check"
    ]

    spam_score = 0
    found_keywords = []

    email_message = email_message.lower()

    for keyword in spam_keywords:
        occurrences = email_message.count(keyword)

        if occurrences > 0:
            spam_score += occurrences
            found_keywords.append(keyword)

    return spam_score, found_keywords


def determine_spam_likelihood(spam_score):
    """
    Determines the likelihood that a message is spam.
    """

    if spam_score == 0:
        return "Very Unlikely Spam"
    elif spam_score <= 3:
        return "Low Probability of Spam"
    elif spam_score <= 6:
        return "Moderate Probability of Spam"
    elif spam_score <= 10:
        return "High Probability of Spam"
    else:
        return "Very High Probability of Spam"


def main():
    print("Spam Detector")
    print("-" * 30)

    email_message = input("Enter an email message:\n")

    spam_score, found_keywords = calculate_spam_score(email_message)

    likelihood = determine_spam_likelihood(spam_score)

    print("\nSpam Analysis Results")
    print("-" * 30)
    print(f"Spam Score: {spam_score}")
    print(f"Likelihood: {likelihood}")

    if found_keywords:
        print("\nWords/Phrases Found:")
        for keyword in found_keywords:
            print(f"- {keyword}")
    else:
        print("\nNo spam keywords were detected.")


main()
