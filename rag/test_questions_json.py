import json
test_data = [
    {
        "id": 1,
        "Question": "According to Tom Mitchell's 1997 definition, what three things must be specified for a program to be said to learn?",
        "Expected_answer": "The task (T), the performance measure (P) and the experience (E): a program learns if its performance at tasks in T, as measured by P, improves with experience E.",
        "Expected_page": [
            2
        ]
    },
    {
        "id": 2,
        "Question": "About what percentage of the distinct original examples appears in each bootstrap sample?",
        "Expected_answer": "About 63 percent appear in each bootstrap sample; the remaining 37 percent are left out.",
        "Expected_page": [
            10
        ]
    },
    {
        "id": 3,
        "Question": "my model gets 98% accuracy on the training data but only 70% on the validation set. whats going wrong and what can i do about it?",
        "Expected_answer": "The model is overfitting (large gap between low training error and higher validation error). Remedies: collect more training data, use a simpler model (fewer features or lower polynomial degree), use early stopping, or add regularisation (L2/ridge or L1/lasso).",
        "Expected_page": [
            8
        ]
    },
    {
        "id": 4,
        "Question": "Why do I need to scale features before using k-NN, and how do I actually do the scaling?",
        "Expected_answer": "k-NN relies on distances, so features on larger scales would dominate; scaling is essential. Scaling can be done with min-max normalisation, x' = (x - min) / (max - min), giving a 0 to 1 range, or standardisation (z-score), which subtracts the mean and divides by the standard deviation.",
        "Expected_page": [
            4,
            11
        ]
    },
    {
        "id": 5,
        "Question": "What does LSTM stand for and how many gates does it have?",
        "Expected_answer": "I cannot find this in the provided document!",
        "Expected_page": []
    }
]
with open ("test_questions.json","w") as f:
    json.dump(test_data,f,indent=4)
with open ("test_questions.json","w") as f:
    json.dump(test_data,f,indent=4)