from transformers import pipeline
from category_map import category_map

moderation_classifier = pipeline(
    "text-classification",
    model="unitary/toxic-bert",
    device=-1
)

category_classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli",
    device=-1
)

candidate_labels = list(category_map.keys()) + list(set(category_map.values()))

def classify_text(text):
    moderation = moderation_classifier(text)[0]
    # is_safe = moderation['label'] != 'toxic'

    print("Classifying text:", text)
    classification = category_classifier(text, candidate_labels)
    print(classification)
    print("scores")
    print(list(zip(classification["labels"], classification["scores"])))
    predicted_label = classification["labels"][0]
    category = category_map.get(predicted_label.lower(), predicted_label.capitalize())

    return {
        # "isSafe": is_safe,
        "label": moderation['label'],
        "score": round(moderation['score'], 4),
        "category": category
    }
